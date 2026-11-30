/**
 * Authentication API Handlers for NRI.news
 * Handles:
 *  - POST /api/auth/login (verify PBKDF2 password, create session in D1, set HttpOnly cookie)
 *  - POST /api/auth/logout (invalidate session in D1, clear cookie)
 *  - GET  /api/auth/me (return current authenticated user profile)
 *  - POST /api/auth/register (register correspondent, status defaults to 'pending')
 */

import { jsonResponse, errorResponse, corsHeaders } from '../utils/response.js';
import {
  hashPassword,
  verifyPassword,
  generateSessionToken,
  hashSessionToken,
  createSessionCookie,
  clearSessionCookie,
  authenticateRequest
} from '../utils/auth.js';

export async function handleLogin(request, env) {
  try {
    let body;
    try {
      body = await request.json();
    } catch (_) {
      return errorResponse('Invalid JSON payload', 400);
    }

    const { email, password } = body;
    if (!email || !password) {
      return errorResponse('Email and password are required', 400);
    }

    const user = await env.DB.prepare(
      'SELECT id, email, name, password_hash, role, status, provider, avatar_url FROM users WHERE email = ? COLLATE NOCASE LIMIT 1;'
    ).bind(email.trim()).first();

    if (!user || !user.password_hash) {
      return errorResponse('Invalid email or password', 401);
    }

    const isValid = await verifyPassword(password, user.password_hash);
    if (!isValid) {
      return errorResponse('Invalid email or password', 401);
    }

    if (user.status === 'suspended') {
      return errorResponse('Account has been suspended. Please contact the administrator.', 403);
    }

    // Generate cryptographic session
    const rawToken = generateSessionToken();
    const tokenHash = await hashSessionToken(rawToken);
    const userAgent = request.headers.get('User-Agent') || 'Unknown';
    const clientIp = request.headers.get('CF-Connecting-IP') || '127.0.0.1';

    await env.DB.prepare(`
      INSERT INTO sessions (id, user_id, expires_at, user_agent, ip_address)
      VALUES (?, ?, datetime('now', '+7 days'), ?, ?);
    `).bind(tokenHash, user.id, userAgent, clientIp).run();

    const userProfile = {
      id: user.id,
      email: user.email,
      name: user.name,
      role: user.role,
      status: user.status,
      provider: user.provider,
      avatar_url: user.avatar_url
    };

    const cookieHeader = createSessionCookie(rawToken);
    const responseHeaders = {
      ...corsHeaders,
      'Content-Type': 'application/json; charset=utf-8',
      'Set-Cookie': cookieHeader
    };

    return new Response(JSON.stringify({
      success: true,
      message: 'Logged in successfully',
      user: userProfile,
      token: rawToken // For API/mobile clients that use Bearer token
    }), {
      status: 200,
      headers: responseHeaders
    });

  } catch (err) {
    return errorResponse('Login failed', 500, err.message);
  }
}

export async function handleLogout(request, env) {
  try {
    const user = await authenticateRequest(request, env);
    if (user && user.session_id) {
      await env.DB.prepare('DELETE FROM sessions WHERE id = ?;').bind(user.session_id).run();
    }

    const headers = {
      ...corsHeaders,
      'Content-Type': 'application/json; charset=utf-8',
      'Set-Cookie': clearSessionCookie()
    };

    return new Response(JSON.stringify({
      success: true,
      message: 'Logged out successfully'
    }), {
      status: 200,
      headers
    });

  } catch (err) {
    return errorResponse('Logout failed', 500, err.message);
  }
}

export async function handleGetMe(request, env) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return jsonResponse({
        success: false,
        user: null
      }, 200);
    }

    return jsonResponse({
      success: true,
      user: {
        id: user.id,
        email: user.email,
        name: user.name,
        role: user.role,
        status: user.status,
        avatar_url: user.avatar_url
      }
    }, 200);

  } catch (err) {
    return errorResponse('Session check failed', 500, err.message);
  }
}

export async function handleRegister(request, env) {
  try {
    let body;
    try {
      body = await request.json();
    } catch (_) {
      return errorResponse('Invalid JSON payload', 400);
    }

    const { email, name, password } = body;
    if (!email || !name || !password) {
      return errorResponse('Email, name, and password are required', 400);
    }

    const cleanEmail = email.trim().toLowerCase();
    if (!cleanEmail.includes('@') || cleanEmail.length < 5) {
      return errorResponse('Valid email address is required', 400);
    }

    if (password.length < 8) {
      return errorResponse('Password must be at least 8 characters long', 400);
    }

    const existing = await env.DB.prepare(
      'SELECT id FROM users WHERE email = ? COLLATE NOCASE LIMIT 1;'
    ).bind(cleanEmail).first();

    if (existing) {
      return errorResponse('An account with this email already exists', 409);
    }

    const passwordHash = await hashPassword(password);
    const userId = `usr_editor_${Date.now()}`;
    const defaultAvatar = 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=100&auto=format&fit=crop&q=80';

    await env.DB.prepare(`
      INSERT INTO users (id, email, name, password_hash, role, status, provider, avatar_url)
      VALUES (?, ?, ?, ?, 'editor', 'pending', 'email', ?);
    `).bind(userId, cleanEmail, name.trim(), passwordHash, defaultAvatar).run();

    return jsonResponse({
      success: true,
      message: 'Account registered successfully. Your account is pending administrator approval before you can publish stories.',
      userId
    }, 201);

  } catch (err) {
    return errorResponse('Registration failed', 500, err.message);
  }
}
