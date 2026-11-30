/**
 * News Articles Edge API Handler for NRI.news
 * Handles:
 *  - GET    /api/news (public list with filters & pagination)
 *  - GET    /api/news/:id (single article details with view counter)
 *  - POST   /api/news (publish new story - requires approved editor)
 *  - PUT    /api/news/:id (update story - requires approved editor)
 *  - DELETE /api/news/:id (delete story - requires approved editor)
 *  - POST   /api/news/:id/toggle-breaking (toggle breaking news flag)
 */

import { jsonResponse, errorResponse } from '../utils/response.js';
import { authenticateRequest } from '../utils/auth.js';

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

    const countSql = `SELECT COUNT(*) as total FROM news ${whereClause};`;
    const countResult = await env.DB.prepare(countSql).bind(...params).first();
    const total = countResult ? countResult.total : 0;

    const dataSql = `
      SELECT id, title, category, country, city, author, date, is_breaking, status, views, read_time, summary, content, created_at, updated_at
      FROM news
      ${whereClause}
      ORDER BY is_breaking DESC, created_at DESC
      LIMIT ? OFFSET ?;
    `;
    const dataParams = [...params, limit, offset];
    const { results } = await env.DB.prepare(dataSql).bind(...dataParams).all();

    const formatted = (results || []).map(row => ({
      ...row,
      is_breaking: Boolean(row.is_breaking)
    }));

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

    try {
      await env.DB.prepare('UPDATE news SET views = views + 1 WHERE id = ?').bind(id).run();
      article.views = (article.views || 0) + 1;
    } catch (_) {}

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

// ==============================================================================
// WRITE OPERATIONS (AUTHENTICATED & PERMISSION CHECKED)
// ==============================================================================

function isAuthorizedEditor(user) {
  if (!user) return false;
  return user.role === 'superadmin' || user.status === 'approved';
}

export async function handleCreateNews(request, env) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return errorResponse('Authentication required to publish stories', 401);
    }
    if (!isAuthorizedEditor(user)) {
      return errorResponse('Unauthorized: Your editor account is pending administrator approval before you can publish stories.', 403);
    }

    let body;
    try {
      body = await request.json();
    } catch (_) {
      return errorResponse('Invalid JSON body', 400);
    }

    const { title, category, country, city, author, summary, content, is_breaking } = body;
    if (!title || !category || !country || !summary || !content) {
      return errorResponse('Missing required fields: title, category, country, summary, content are mandatory', 400);
    }

    // Generate consecutive ID
    const countRow = await env.DB.prepare('SELECT COUNT(*) as total FROM news;').first();
    const count = (countRow ? countRow.total : 0) + 1;
    const newId = `news-${String(count).padStart(3, '0')}`;

    const months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
    const now = new Date();
    const dateStr = `${months[now.getMonth()]} ${now.getDate()}, ${now.getFullYear()}`;
    const authorStr = author ? author.trim() : `${user.name} (Correspondent)`;
    const isBreakingInt = is_breaking ? 1 : 0;

    await env.DB.prepare(`
      INSERT INTO news (id, title, category, country, city, author, date, is_breaking, status, views, read_time, summary, content, created_by)
      VALUES (?, ?, ?, ?, ?, ?, ?, ?, 'published', 1, '3 mins', ?, ?, ?);
    `).bind(newId, title.trim(), category.trim(), country.trim(), (city || '').trim(), authorStr, dateStr, isBreakingInt, summary.trim(), content.trim(), user.id).run();

    return jsonResponse({
      success: true,
      message: 'Story published successfully',
      data: {
        id: newId,
        title: title.trim(),
        category: category.trim(),
        country: country.trim(),
        city: (city || '').trim(),
        author: authorStr,
        date: dateStr,
        is_breaking: Boolean(isBreakingInt),
        summary: summary.trim()
      }
    }, 201);

  } catch (err) {
    return errorResponse('Failed to create news story', 500, err.message);
  }
}

export async function handleUpdateNews(request, env, id) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return errorResponse('Authentication required to edit stories', 401);
    }
    if (!isAuthorizedEditor(user)) {
      return errorResponse('Unauthorized: Your editor account is pending administrator approval.', 403);
    }

    let body;
    try {
      body = await request.json();
    } catch (_) {
      return errorResponse('Invalid JSON body', 400);
    }

    const existing = await env.DB.prepare('SELECT id FROM news WHERE id = ?;').bind(id).first();
    if (!existing) {
      return errorResponse(`Story '${id}' not found`, 404);
    }

    const { title, category, country, city, author, summary, content, is_breaking } = body;
    const isBreakingInt = is_breaking ? 1 : 0;

    await env.DB.prepare(`
      UPDATE news
      SET title = COALESCE(?, title),
          category = COALESCE(?, category),
          country = COALESCE(?, country),
          city = COALESCE(?, city),
          author = COALESCE(?, author),
          summary = COALESCE(?, summary),
          content = COALESCE(?, content),
          is_breaking = COALESCE(?, is_breaking),
          updated_by = ?,
          updated_at = datetime('now')
      WHERE id = ?;
    `).bind(title, category, country, city, author, summary, content, isBreakingInt, user.id, id).run();

    return jsonResponse({
      success: true,
      message: `Story '${id}' updated successfully.`
    }, 200);

  } catch (err) {
    return errorResponse('Failed to update story', 500, err.message);
  }
}

export async function handleDeleteNews(request, env, id) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return errorResponse('Authentication required to delete stories', 401);
    }
    if (!isAuthorizedEditor(user)) {
      return errorResponse('Unauthorized: Your editor account is pending administrator approval.', 403);
    }

    const existing = await env.DB.prepare('SELECT id, title FROM news WHERE id = ?;').bind(id).first();
    if (!existing) {
      return errorResponse(`Story '${id}' not found`, 404);
    }

    await env.DB.prepare('DELETE FROM news WHERE id = ?;').bind(id).run();

    return jsonResponse({
      success: true,
      message: `Story '${id}' deleted successfully.`
    }, 200);

  } catch (err) {
    return errorResponse('Failed to delete story', 500, err.message);
  }
}

export async function handleToggleBreaking(request, env, id) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return errorResponse('Authentication required', 401);
    }
    if (!isAuthorizedEditor(user)) {
      return errorResponse('Unauthorized: Your editor account is pending administrator approval.', 403);
    }

    const existing = await env.DB.prepare('SELECT id, is_breaking FROM news WHERE id = ?;').bind(id).first();
    if (!existing) {
      return errorResponse(`Story '${id}' not found`, 404);
    }

    const newBreaking = existing.is_breaking === 1 ? 0 : 1;
    await env.DB.prepare('UPDATE news SET is_breaking = ?, updated_at = datetime(\'now\') WHERE id = ?;').bind(newBreaking, id).run();

    return jsonResponse({
      success: true,
      id,
      is_breaking: Boolean(newBreaking),
      message: newBreaking === 1 ? 'Added to Breaking News ticker' : 'Removed from Breaking News ticker'
    }, 200);

  } catch (err) {
    return errorResponse('Failed to toggle breaking status', 500, err.message);
  }
}
