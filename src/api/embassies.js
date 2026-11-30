/**
 * Indian Embassies & Diplomatic Missions Edge API Handler for NRI.news
 * Handles:
 *  - GET /api/embassies (list with country, region, mission_type, honorary filters and keyword search)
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

export async function handleGetEmbassies(request, env) {
  try {
    const url = new URL(request.url);
    const country = url.searchParams.get('country');
    const region = url.searchParams.get('region');
    const missionType = url.searchParams.get('type') || url.searchParams.get('mission_type');
    const honorary = url.searchParams.get('honorary');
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

    if (missionType && missionType !== 'all') {
      conditions.push('mission_type = ?');
      params.push(missionType);
    }

    if (honorary === 'true' || honorary === '1') {
      conditions.push('is_honorary = 1');
    } else if (honorary === 'false' || honorary === '0') {
      conditions.push('is_honorary = 0');
    }

    if (search && search.trim()) {
      const term = `%${search.trim().toLowerCase()}%`;
      conditions.push('(LOWER(mission_name) LIKE ? OR LOWER(country) LIKE ? OR LOWER(city) LIKE ? OR LOWER(head_of_mission) LIKE ?)');
      params.push(term, term, term, term);
    }

    const whereClause = conditions.length > 0 ? `WHERE ${conditions.join(' AND ')}` : '';

    const sql = `
      SELECT id, country, flag, region, mission_name, mission_type, is_honorary, city, head_of_mission, address, emergency_helpline, phone_numbers, email, website, working_hours, services
      FROM embassies
      ${whereClause}
      ORDER BY is_honorary ASC, country ASC, mission_name ASC;
    `;

    const { results } = await env.DB.prepare(sql).bind(...params).all();

    const formatted = (results || []).map(item => ({
      ...item,
      is_honorary: Boolean(item.is_honorary),
      phone_numbers: safeParseJSON(item.phone_numbers, []),
      services: safeParseJSON(item.services, [])
    }));

    // Cache directory for 2 minutes on edge
    return jsonResponse({
      success: true,
      total: formatted.length,
      data: formatted
    }, 200, 120);

  } catch (err) {
    return errorResponse('Failed to fetch embassies directory', 500, err.message);
  }
}
