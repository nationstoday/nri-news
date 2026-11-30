/**
 * News Articles Edge API Handler for NRI.news
 * Handles:
 *  - GET /api/news (list with search, category, country, breaking filters, and pagination)
 *  - GET /api/news/:id (single article details with atomic view count increment)
 */

import { jsonResponse, errorResponse } from '../utils/response.js';

export async function handleGetNews(request, env) {
  try {
    const url = new URL(request.url);
    const category = url.searchParams.get('category');
    const country = url.searchParams.get('country');
    const breaking = url.searchParams.get('breaking');
    const search = url.searchParams.get('q') || url.searchParams.get('search');
    const status = url.searchParams.get('status') || 'published';
    
    let limit = parseInt(url.searchParams.get('limit') || '16', 10);
    if (isNaN(limit) || limit < 1) limit = 16;
    if (limit > 100) limit = 100;

    let offset = parseInt(url.searchParams.get('offset') || '0', 10);
    if (isNaN(offset) || offset < 0) offset = 0;

    const conditions = ['status = ?'];
    const params = [status];

    if (category && category !== 'all') {
      conditions.push('category = ?');
      params.push(category);
    }

    if (country && country !== 'all') {
      conditions.push('country = ?');
      params.push(country);
    }

    if (breaking === 'true' || breaking === '1') {
      conditions.push('is_breaking = 1');
    }

    if (search && search.trim()) {
      const term = `%${search.trim().toLowerCase()}%`;
      conditions.push('(LOWER(title) LIKE ? OR LOWER(summary) LIKE ? OR LOWER(country) LIKE ? OR LOWER(city) LIKE ?)');
      params.push(term, term, term, term);
    }

    const whereClause = conditions.length > 0 ? `WHERE ${conditions.join(' AND ')}` : '';

    // 1. Get total count
    const countSql = `SELECT COUNT(*) as total FROM news ${whereClause};`;
    const countResult = await env.DB.prepare(countSql).bind(...params).first();
    const total = countResult ? countResult.total : 0;

    // 2. Fetch paginated articles (content included for reading or summary for cards)
    const dataSql = `
      SELECT id, title, category, country, city, author, date, is_breaking, status, views, read_time, summary, content, created_at, updated_at
      FROM news
      ${whereClause}
      ORDER BY is_breaking DESC, created_at DESC
      LIMIT ? OFFSET ?;
    `;
    const dataParams = [...params, limit, offset];
    const { results } = await env.DB.prepare(dataSql).bind(...dataParams).all();

    // Map boolean flags cleanly
    const formatted = (results || []).map(row => ({
      ...row,
      is_breaking: Boolean(row.is_breaking)
    }));

    // Cache list for 60 seconds on Cloudflare edge
    return jsonResponse({
      success: true,
      data: formatted,
      pagination: {
        total,
        limit,
        offset,
        has_more: offset + limit < total
      }
    }, 200, 60);

  } catch (err) {
    return errorResponse('Failed to fetch news articles', 500, err.message);
  }
}

export async function handleGetNewsById(request, env, id) {
  try {
    if (!id || typeof id !== 'string') {
      return errorResponse('Valid news ID is required', 400);
    }

    const sql = `SELECT * FROM news WHERE id = ? LIMIT 1;`;
    const article = await env.DB.prepare(sql).bind(id).first();

    if (!article) {
      return errorResponse(`Article '${id}' not found`, 404);
    }

    // Increment view count in background
    try {
      await env.DB.prepare('UPDATE news SET views = views + 1 WHERE id = ?').bind(id).run();
      article.views = (article.views || 0) + 1;
    } catch (_) {
      // Non-blocking view update failure
    }

    const formatted = {
      ...article,
      is_breaking: Boolean(article.is_breaking)
    };

    return jsonResponse({
      success: true,
      data: formatted
    }, 200, 30);

  } catch (err) {
    return errorResponse(`Failed to fetch article '${id}'`, 500, err.message);
  }
}
