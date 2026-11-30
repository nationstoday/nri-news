/**
 * User & Editor Approval Management API Handlers for NRI.news
 * Protected: Requires Super Admin privileges
 * Handles:
 *  - GET    /api/users (list all editors & their statuses)
 *  - POST   /api/users/:id/approve (approve pending editor)
 *  - POST   /api/users/:id/suspend (suspend editor & invalidate sessions)
 *  - DELETE /api/users/:id (delete editor)
 */

import { jsonResponse, errorResponse } from '../utils/response.js';
import { authenticateRequest } from '../utils/auth.js';

export async function handleGetUsers(request, env) {
  try {
    const user = await authenticateRequest(request, env);
    if (!user) {
      return errorResponse('Authentication required', 401);
    }
    if (user.role !== 'superadmin') {
      return errorResponse('Access denied. Administrator privileges required.', 403);
    }

    const sql = `
      SELECT id, email, name, role, status, provider, avatar_url, approved_by, approved_at, created_at
      FROM users
      ORDER BY created_at DESC;
    `;
    const { results } = await env.DB.prepare(sql).all();

    return jsonResponse({
      success: true,
      data: results || []
    }, 200);

  } catch (err) {
    return errorResponse('Failed to fetch users', 500, err.message);
  }
}

export async function handleApproveUser(request, env, userId) {
  try {
    const admin = await authenticateRequest(request, env);
    if (!admin) {
      return errorResponse('Authentication required', 401);
    }
    if (admin.role !== 'superadmin') {
      return errorResponse('Access denied. Administrator privileges required.', 403);
    }

    const targetUser = await env.DB.prepare('SELECT id, name, email FROM users WHERE id = ?;').bind(userId).first();
    if (!targetUser) {
      return errorResponse(`User '${userId}' not found`, 404);
    }

    await env.DB.prepare(`
      UPDATE users
      SET status = 'approved', approved_by = ?, approved_at = datetime('now'), updated_at = datetime('now')
      WHERE id = ?;
    `).bind(admin.id, userId).run();

    return jsonResponse({
      success: true,
      message: `Editor '${targetUser.name}' (${targetUser.email}) approved successfully.`
    }, 200);

  } catch (err) {
    return errorResponse('Failed to approve user', 500, err.message);
  }
}

export async function handleSuspendUser(request, env, userId) {
  try {
    const admin = await authenticateRequest(request, env);
    if (!admin) {
      return errorResponse('Authentication required', 401);
    }
    if (admin.role !== 'superadmin') {
      return errorResponse('Access denied. Administrator privileges required.', 403);
    }

    if (admin.id === userId) {
      return errorResponse('Cannot suspend your own administrator account', 400);
    }

    const targetUser = await env.DB.prepare('SELECT id, name, role FROM users WHERE id = ?;').bind(userId).first();
    if (!targetUser) {
      return errorResponse(`User '${userId}' not found`, 404);
    }

    await env.DB.prepare(`
      UPDATE users
      SET status = 'suspended', updated_at = datetime('now')
      WHERE id = ?;
    `).bind(userId).run();

    // Invalidate active sessions immediately
    await env.DB.prepare('DELETE FROM sessions WHERE user_id = ?;').bind(userId).run();

    return jsonResponse({
      success: true,
      message: `User '${targetUser.name}' has been suspended and sessions invalidated.`
    }, 200);

  } catch (err) {
    return errorResponse('Failed to suspend user', 500, err.message);
  }
}

export async function handleDeleteUser(request, env, userId) {
  try {
    const admin = await authenticateRequest(request, env);
    if (!admin) {
      return errorResponse('Authentication required', 401);
    }
    if (admin.role !== 'superadmin') {
      return errorResponse('Access denied. Administrator privileges required.', 403);
    }

    if (admin.id === userId) {
      return errorResponse('Cannot delete your own administrator account', 400);
    }

    await env.DB.prepare('DELETE FROM users WHERE id = ?;').bind(userId).run();

    return jsonResponse({
      success: true,
      message: 'User removed successfully.'
    }, 200);

  } catch (err) {
    return errorResponse('Failed to delete user', 500, err.message);
  }
}
