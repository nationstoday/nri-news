/**
 * Standard API Response & CORS Utilities for NRI.news Cloudflare Edge Worker
 */

export const corsHeaders = {
  'Access-Control-Allow-Origin': '*',
  'Access-Control-Allow-Methods': 'GET, POST, PUT, DELETE, OPTIONS',
  'Access-Control-Allow-Headers': 'Content-Type, Authorization, Cookie',
  'Access-Control-Allow-Credentials': 'true',
};

export function handleOptions() {
  return new Response(null, {
    status: 204,
    headers: corsHeaders,
  });
}

export function jsonResponse(data, status = 200, cacheSeconds = 0) {
  const headers = {
    ...corsHeaders,
    'Content-Type': 'application/json; charset=utf-8',
  };

  if (cacheSeconds > 0) {
    headers['Cache-Control'] = `public, max-age=${cacheSeconds}, s-maxage=${cacheSeconds}`;
  } else {
    headers['Cache-Control'] = 'no-store, no-cache, must-revalidate';
  }

  return new Response(JSON.stringify(data), {
    status,
    headers,
  });
}

export function errorResponse(message, status = 400, details = null) {
  const payload = {
    success: false,
    error: message,
  };
  if (details) {
    payload.details = details;
  }
  return jsonResponse(payload, status, 0);
}
