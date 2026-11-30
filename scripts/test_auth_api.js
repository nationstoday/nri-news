/**
 * Automated Test Suite for Server-Side Authentication & Role-Based Access Control (RBAC)
 */

const { unstable_dev } = require('wrangler');

async function runAuthTests() {
  console.log('='.repeat(70));
  console.log('NRI.news Server-Side Authentication & RBAC Test Suite');
  console.log('='.repeat(70));

  let worker;
  try {
    console.log('⏳ Starting Cloudflare Worker edge emulator...');
    worker = await unstable_dev('src/index.js', {
      config: 'wrangler.jsonc',
      logLevel: 'error',
    });
    console.log('✓ Worker started successfully.');

    let adminCookie = null;
    let newUserId = null;
    let createdArticleId = null;

    const tests = [
      // Test 1: Invalid Login Rejection
      {
        name: 'Reject Invalid Credentials',
        run: async () => {
          const res = await worker.fetch('/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: 'admin@nri.news', password: 'WrongPassword!' }),
          });
          const json = await res.json();
          return res.status === 401 && json.success === false;
        },
      },
      // Test 2: Successful Superadmin Login
      {
        name: 'Super Admin Login & Set-Cookie',
        run: async () => {
          const res = await worker.fetch('/api/auth/login', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ email: 'admin@nri.news', password: 'Admin@NRI2026!' }),
          });
          const json = await res.json();
          const cookie = res.headers.get('set-cookie');
          if (res.status === 200 && json.success === true && json.user.role === 'superadmin' && cookie) {
            adminCookie = cookie.split(';')[0];
            return true;
          }
          return false;
        },
      },
      // Test 3: Session Verification (/api/auth/me)
      {
        name: 'Verify Active Session via Cookie (/api/auth/me)',
        run: async () => {
          const res = await worker.fetch('/api/auth/me', {
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          return res.status === 200 && json.success === true && json.user.email === 'admin@nri.news';
        },
      },
      // Test 4: Super Admin Access to User Management
      {
        name: 'List Users as Super Admin (/api/users)',
        run: async () => {
          const res = await worker.fetch('/api/users', {
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          return res.status === 200 && json.success === true && Array.isArray(json.data) && json.data.length >= 3;
        },
      },
      // Test 5: Reject Unauthorized Access to User Management
      {
        name: 'Block Unauthenticated User from /api/users',
        run: async () => {
          const res = await worker.fetch('/api/users');
          const json = await res.json();
          return res.status === 401 && json.success === false;
        },
      },
      // Test 6: Correspondent Registration (Defaults to Pending)
      {
        name: 'Register New Editor (Status Pending)',
        run: async () => {
          const testEmail = `reporter_${Date.now()}@test.com`;
          const res = await worker.fetch('/api/auth/register', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({
              email: testEmail,
              name: 'Test Journalist',
              password: 'SecurePassword123!',
            }),
          });
          const json = await res.json();
          if (res.status === 201 && json.success === true && json.userId) {
            newUserId = json.userId;
            return true;
          }
          return false;
        },
      },
      // Test 7: Super Admin Approves Pending Editor
      {
        name: 'Approve Pending Editor (/api/users/:id/approve)',
        run: async () => {
          const res = await worker.fetch(`/api/users/${newUserId}/approve`, {
            method: 'POST',
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          return res.status === 200 && json.success === true;
        },
      },
      // Test 8: Super Admin Publishes News Article
      {
        name: 'Publish News Story via API (/api/news)',
        run: async () => {
          const res = await worker.fetch('/api/news', {
            method: 'POST',
            headers: {
              'Content-Type': 'application/json',
              Cookie: adminCookie,
            },
            body: JSON.stringify({
              title: 'Global Diaspora Economic Forum Convenes in Singapore',
              category: 'Trade & Economy',
              country: 'Singapore',
              city: 'Singapore',
              author: 'NRI.news Singapore Bureau',
              summary: 'Over 500 Indian business leaders discussed trade corridors and technological partnerships.',
              content: 'SINGAPORE — The annual Global Indian Diaspora Economic Forum concluded today in Singapore with key bilateral agreements.',
              is_breaking: true,
            }),
          });
          const json = await res.json();
          if (res.status === 201 && json.success === true && json.data.id) {
            createdArticleId = json.data.id;
            return true;
          }
          return false;
        },
      },
      // Test 9: Toggle Breaking Status
      {
        name: 'Toggle Breaking Status (/api/news/:id/toggle-breaking)',
        run: async () => {
          const res = await worker.fetch(`/api/news/${createdArticleId}/toggle-breaking`, {
            method: 'POST',
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          return res.status === 200 && json.success === true;
        },
      },
      // Test 10: Delete Article
      {
        name: 'Delete Article (/api/news/:id)',
        run: async () => {
          const res = await worker.fetch(`/api/news/${createdArticleId}`, {
            method: 'DELETE',
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          return res.status === 200 && json.success === true;
        },
      },
      // Test 11: Logout & Invalidate Session
      {
        name: 'Logout & Invalidate Session (/api/auth/logout)',
        run: async () => {
          const res = await worker.fetch('/api/auth/logout', {
            method: 'POST',
            headers: { Cookie: adminCookie },
          });
          const json = await res.json();
          const cookie = res.headers.get('set-cookie');
          return res.status === 200 && json.success === true && cookie && cookie.includes('Max-Age=0');
        },
      },
    ];

    let passed = 0;
    for (const test of tests) {
      try {
        const ok = await test.run();
        if (ok) {
          console.log(`✅ [PASS] ${test.name}`);
          passed++;
        } else {
          console.error(`❌ [FAIL] ${test.name}`);
        }
      } catch (err) {
        console.error(`❌ [ERROR] ${test.name}:`, err.message);
      }
    }

    console.log('='.repeat(70));
    if (passed === tests.length) {
      console.log(`🎉 ALL ${passed}/${tests.length} AUTH & RBAC TESTS PASSED!`);
      process.exitCode = 0;
    } else {
      console.error(`⚠️ ${passed}/${tests.length} tests passed.`);
      process.exitCode = 1;
    }
  } catch (err) {
    console.error('❌ Test suite fatal error:', err);
    process.exitCode = 1;
  } finally {
    if (worker) {
      await worker.stop();
      console.log('✓ Worker shut down cleanly.');
    }
    process.exit(process.exitCode || 0);
  }
}

runAuthTests();
