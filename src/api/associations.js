/**
 * Overseas Indian Associations Edge API Handler for NRI.news
 * Handles:
 *  - GET /api/associations (list with country, region, category filters and keyword search)
 */

import { jsonResponse, errorResponse } from '../utils/response.js';

function safeParseJSON(str, fallback = []) {
  if (!str) return fallback;
  try {
    return JSON.parse(str);
  } catch (_) {
    return fallback;
  }
}

export async function handleGetAssociations(request, env) {
  try {
    const url = new URL(request.url);
    const country = url.searchParams.get('country');
    const region = url.searchParams.get('region');
    const category = url.searchParams.get('category');
    const search = url.searchParams.get('q') || url.searchParams.get('search');

    const conditions = [];
    const params = [];

    if (country && country !== 'all') {
      conditions.push('country = ?');
      params.push(country);
    }

    if (region && region !== 'all') {
      conditions.push('region = ?');
      params.push(region);
    }

    if (category && category !== 'all') {
      conditions.push('category = ?');
      params.push(category);
    }

    if (search && search.trim()) {
      const term = `%${search.trim().toLowerCase()}%`;
      conditions.push('(LOWER(name) LIKE ? OR LOWER(city) LIKE ? OR LOWER(country) LIKE ? OR LOWER(category) LIKE ?)');
      params.push(term, term, term, term);
    }

    const whereClause = conditions.length > 0 ? `WHERE ${conditions.join(' AND ')}` : '';

    const sql = `
      SELECT id, country, region, flag, city, name, category, address, phones, emails, website, office_bearers, status, verified_date, source
      FROM associations
      ${whereClause}
      ORDER BY country ASC, name ASC;
    `;

    const { results } = await env.DB.prepare(sql).bind(...params).all();

    const formatted = (results || []).map(item => ({
      ...item,
      phones: safeParseJSON(item.phones, []),
      emails: safeParseJSON(item.emails, []),
      office_bearers: safeParseJSON(item.office_bearers, [])
    }));

    // Cache directory for 2 minutes on edge
    return jsonResponse({
      success: true,
      total: formatted.length,
      data: formatted
    }, 200, 120);

  } catch (err) {
    return errorResponse('Failed to fetch associations directory', 500, err.message);
  }
}
