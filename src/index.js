/**
 * NRI.news Cloudflare Worker & Edge Gateway
 *
 * Serves:
 *  - Edge REST APIs:
 *    • Public Read: /api/news, /api/associations, /api/embassies, /api/health
 *    • Authentication: /api/auth/login, /api/auth/logout, /api/auth/me, /api/auth/register
 *    • News Editorial CRUD: POST /api/news, PUT /api/news/:id, DELETE /api/news/:id
 *    • User & Approvals: /api/users, /api/users/:id/approve, /api/users/:id/suspend
 *    • Workers AI (Feature 4-6): /api/ai/assistant, /api/ai/ask-article, /api/ai/briefing
 *    • Subscriptions: POST /api/subscriptions/activate
 *  - Cloudflare Static Assets: index.html, article.html, admin.html, reader.html, assets/
 */

import { handleOptions, jsonResponse, errorResponse } from './utils/response.js';
import {
  handleGetNews,
  handleGetNewsById,
  handleCreateNews,
  handleUpdateNews,
  handleDeleteNews,
  handleToggleBreaking
} from './api/news.js';
import { handleGetAssociations } from './api/associations.js';
import { handleGetEmbassies } from './api/embassies.js';
import { handleLogin, handleLogout, handleGetMe, handleRegister } from './api/auth.js';
import { handleGetUsers, handleApproveUser, handleSuspendUser, handleDeleteUser } from './api/users.js';
import { handleAIAssistant, handleAskArticle, handleAIBriefing, handleSubscriptionActivate } from './api/ai.js';

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);

    // 1. CORS Preflight
    if (request.method === 'OPTIONS') {
      return handleOptions();
    }

    // 2. Edge REST APIs
    if (url.pathname.startsWith('/api/')) {
      // Healthcheck
      if (url.pathname === '/api/health') {
        let dbOk = false;
        try {
          if (env.DB) {
            const row = await env.DB.prepare('SELECT 1 as ok').first();
            dbOk = Boolean(row && row.ok === 1);
          }
        } catch (_) {}

        return jsonResponse({
          status: 'healthy',
          app: 'NRI.news Global Edge Platform',
          version: '1.0.0',
          database: dbOk ? 'connected' : 'unavailable',
          edge_time: new Date().toISOString()
        });
      }

      // ── WORKERS AI ROUTES (Feature 4, 5, 6) ─────────────────────────────────
      // These do NOT require env.DB — placed before the DB guard intentionally.
      if (url.pathname === '/api/ai/assistant' && request.method === 'POST') {
        return handleAIAssistant(request, env);
      }
      if (url.pathname === '/api/ai/ask-article' && request.method === 'POST') {
        return handleAskArticle(request, env);
      }
      if (url.pathname === '/api/ai/briefing' && request.method === 'POST') {
        return handleAIBriefing(request, env);
      }
      if (url.pathname === '/api/subscriptions/activate' && request.method === 'POST') {
        return handleSubscriptionActivate(request, env);
      }
      // ─────────────────────────────────────────────────────────────────────────

      // Ensure database is available for all dynamic /api/ routes
      if (!env.DB) {
        return errorResponse('Database binding env.DB is not configured', 503);
      }

      // --- AUTHENTICATION ROUTES ---
      if (url.pathname === '/api/auth/login' && request.method === 'POST') {
        return handleLogin(request, env);
      }
      if (url.pathname === '/api/auth/logout' && request.method === 'POST') {
        return handleLogout(request, env);
      }
      if (url.pathname === '/api/auth/me' && request.method === 'GET') {
        return handleGetMe(request, env);
      }
      if (url.pathname === '/api/auth/register' && request.method === 'POST') {
        return handleRegister(request, env);
      }

      // --- USER & APPROVAL MANAGEMENT ROUTES ---
      if (url.pathname === '/api/users' && request.method === 'GET') {
        return handleGetUsers(request, env);
      }
      if (url.pathname.startsWith('/api/users/') && url.pathname.endsWith('/approve') && request.method === 'POST') {
        const id = url.pathname.slice('/api/users/'.length, -'/approve'.length).trim();
        return handleApproveUser(request, env, id);
      }
      if (url.pathname.startsWith('/api/users/') && url.pathname.endsWith('/suspend') && request.method === 'POST') {
        const id = url.pathname.slice('/api/users/'.length, -'/suspend'.length).trim();
        return handleSuspendUser(request, env, id);
      }
      if (url.pathname.startsWith('/api/users/') && request.method === 'DELETE') {
        const id = url.pathname.slice('/api/users/'.length).trim();
        return handleDeleteUser(request, env, id);
      }

      // --- NEWS ROUTES ---
      if (url.pathname === '/api/news') {
        if (request.method === 'GET') return handleGetNews(request, env);
        if (request.method === 'POST') return handleCreateNews(request, env);
      }

      if (url.pathname.startsWith('/api/news/')) {
        // Toggle breaking flag
        if (url.pathname.endsWith('/toggle-breaking') && request.method === 'POST') {
          const id = url.pathname.slice('/api/news/'.length, -'/toggle-breaking'.length).trim();
          return handleToggleBreaking(request, env, id);
        }

        const id = url.pathname.slice('/api/news/'.length).trim();
        if (request.method === 'GET') return handleGetNewsById(request, env, id);
        if (request.method === 'PUT') return handleUpdateNews(request, env, id);
        if (request.method === 'DELETE') return handleDeleteNews(request, env, id);
      }

      // --- ASSOCIATIONS DIRECTORY ROUTES ---
      if (url.pathname === '/api/associations' && request.method === 'GET') {
        return handleGetAssociations(request, env);
      }

      // --- EMBASSIES DIRECTORY ROUTES ---
      if (url.pathname === '/api/embassies' && request.method === 'GET') {
        return handleGetEmbassies(request, env);
      }

      // Undefined API route
      return errorResponse(`Endpoint not found: ${request.method} ${url.pathname}`, 404);
    }

    // 3. Static Assets Pass-Through (serves index.html, article.html, admin.html, assets/*)
    return env.ASSETS.fetch(request);
  }
};
