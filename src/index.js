/**
 * NRI.news Cloudflare Worker & Edge Gateway
 * 
 * Serves:
 *  - Edge REST APIs: /api/news, /api/associations, /api/embassies, /api/health
 *  - Cloudflare Static Assets: index.html, article.html, admin.html, assets/
 */

import { handleOptions, jsonResponse, errorResponse } from './utils/response.js';
import { handleGetNews, handleGetNewsById } from './api/news.js';
import { handleGetAssociations } from './api/associations.js';
import { handleGetEmbassies } from './api/embassies.js';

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

      // Ensure database is available for all /api/ routes
      if (!env.DB) {
        return errorResponse('Database binding env.DB is not configured', 503);
      }

      // News APIs
      if (url.pathname === '/api/news' && request.method === 'GET') {
        return handleGetNews(request, env);
      }

      if (url.pathname.startsWith('/api/news/') && request.method === 'GET') {
        const id = url.pathname.slice('/api/news/'.length).trim();
        return handleGetNewsById(request, env, id);
      }

      // Associations API
      if (url.pathname === '/api/associations' && request.method === 'GET') {
        return handleGetAssociations(request, env);
      }

      // Embassies API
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
