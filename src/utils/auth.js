/**
 * Cryptography & Session Management Utilities for NRI.news
 * Uses Web Crypto API (supported natively in Cloudflare Workers and Node.js)
 */

const PBKDF2_ITERATIONS = 100000;
const SESSION_EXPIRY_SECONDS = 7 * 24 * 60 * 60; // 7 days

// Helper to convert ArrayBuffer to Hex string
function bufToHex(buffer) {
  return Array.from(new Uint8Array(buffer))
    .map(b => b.toString(16).padStart(2, '0'))
    .join('');
}

// Helper to convert Hex string to Uint8Array
function hexToBuf(hexString) {
  const bytes = new Uint8Array(hexString.length / 2);
  for (let i = 0; i < bytes.length; i++) {
    bytes[i] = parseInt(hexString.substr(i * 2, 2), 16);
  }
  return bytes;
}

/**
 * Hash a password using PBKDF2 with SHA-256 and 100,000 iterations
 */
export async function hashPassword(password, saltHex = null) {
  const enc = new TextEncoder();
  let saltBytes;

  if (saltHex) {
    saltBytes = hexToBuf(saltHex);
  } else {
    saltBytes = new Uint8Array(16);
    crypto.getRandomValues(saltBytes);
  }

  const keyMaterial = await crypto.subtle.importKey(
    'raw',
    enc.encode(password),
    { name: 'PBKDF2' },
    false,
    ['deriveBits']
  );

  const derivedBits = await crypto.subtle.deriveBits(
    {
      name: 'PBKDF2',
      salt: saltBytes,
      iterations: PBKDF2_ITERATIONS,
      hash: 'SHA-256'
    },
    keyMaterial,
    256 // 32 bytes
  );

  const finalSaltHex = saltHex || bufToHex(saltBytes);
  const hashHex = bufToHex(derivedBits);
  return `${finalSaltHex}:${hashHex}`;
}

/**
 * Verify a plaintext password against a stored PBKDF2 hash (salt:hash)
 */
export async function verifyPassword(password, storedHash) {
  if (!storedHash || !storedHash.includes(':')) {
    return false;
  }
  const [saltHex, expectedHashHex] = storedHash.split(':');
  const computed = await hashPassword(password, saltHex);
  const [, computedHashHex] = computed.split(':');

  // Constant-time comparison
  if (expectedHashHex.length !== computedHashHex.length) return false;
  let diff = 0;
  for (let i = 0; i < expectedHashHex.length; i++) {
    diff |= expectedHashHex.charCodeAt(i) ^ computedHashHex.charCodeAt(i);
  }
  return diff === 0;
}

/**
 * Generate a cryptographically secure random session token
 */
export function generateSessionToken() {
  const bytes = new Uint8Array(32);
  crypto.getRandomValues(bytes);
  return bufToHex(bytes);
}

/**
 * Hash a session token before storing in D1 to prevent token exposure in database dumps
 */
export async function hashSessionToken(token) {
  const enc = new TextEncoder();
  const hashBuffer = await crypto.subtle.digest('SHA-256', enc.encode(token));
  return bufToHex(hashBuffer);
}

/**
 * Extract cookies from HTTP Request
 */
export function parseCookies(request) {
  const cookieHeader = request.headers.get('Cookie') || '';
  const cookies = {};
  cookieHeader.split(';').forEach(cookie => {
    const parts = cookie.split('=');
    if (parts.length >= 2) {
      const name = parts[0].trim();
      const value = parts.slice(1).join('=').trim();
      cookies[name] = decodeURIComponent(value);
    }
  });
  return cookies;
}

/**
 * Format a secure Set-Cookie header for session token
 */
export function createSessionCookie(token, maxAge = SESSION_EXPIRY_SECONDS) {
  return `nri_session=${encodeURIComponent(token)}; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=${maxAge}`;
}

/**
 * Format a Set-Cookie header to clear session
 */
export function clearSessionCookie() {
  return `nri_session=; Path=/; HttpOnly; Secure; SameSite=Lax; Max-Age=0; Expires=Thu, 01 Jan 1970 00:00:00 GMT`;
}

/**
 * Authenticate incoming HTTP request via cookie or Authorization header
 * Returns authenticated user object or null
 */
export async function authenticateRequest(request, env) {
  if (!env || !env.DB) return null;

  let rawToken = null;

  // 1. Check Cookie
  const cookies = parseCookies(request);
  if (cookies.nri_session) {
    rawToken = cookies.nri_session;
  }

  // 2. Check Authorization Header (Bearer token fallback for API clients)
  if (!rawToken) {
    const authHeader = request.headers.get('Authorization') || '';
    if (authHeader.startsWith('Bearer ')) {
      rawToken = authHeader.slice(7).trim();
    }
  }

  if (!rawToken) return null;

  try {
    const tokenHash = await hashSessionToken(rawToken);
    const sql = `
      SELECT s.id as session_id, s.expires_at, u.id, u.email, u.name, u.role, u.status, u.avatar_url
      FROM sessions s
      JOIN users u ON s.user_id = u.id
      WHERE s.id = ? AND s.expires_at > datetime('now')
      LIMIT 1;
    `;
    const user = await env.DB.prepare(sql).bind(tokenHash).first();
    return user || null;
  } catch (err) {
    console.error('Authentication query error:', err);
    return null;
  }
}
