/**
 * Automated Test Suite for NRI.news Edge Worker & D1 Database
 * Tests all read endpoints against the local Cloudflare D1 database.
 */

const { unstable_dev } = require('wrangler');

async function runTests() {
  console.log('=' .repeat(70));
  console.log('NRI.news Edge API Automated Verification Suite');
  console.log('='.repeat(70));

  let worker;
  try {
    console.log('⏳ Starting Cloudflare Worker edge emulator...');
    worker = await unstable_dev('src/index.js', {
      config: 'wrangler.jsonc',
      logLevel: 'error',
    });

    console.log('✓ Worker started successfully.');

    const tests = [
      {
        name: 'Healthcheck Endpoint',
        path: '/api/health',
        validate: (json) => json.status === 'healthy' && json.database === 'connected',
      },
      {
        name: 'List News Articles',
        path: '/api/news',
        validate: (json) => json.success === true && json.pagination.total === 68 && json.data.length > 0,
      },
      {
        name: 'Filter News by Breaking',
        path: '/api/news?breaking=true',
        validate: (json) => json.success === true && json.data.every((n) => n.is_breaking === true),
      },
      {
        name: 'Filter News by Category',
        path: '/api/news?category=Diplomacy%20%26%20Governance',
        validate: (json) => json.success === true && json.data.every((n) => n.category === 'Diplomacy & Governance'),
      },
      {
        name: 'Single Article by ID (news-001)',
        path: '/api/news/news-001',
        validate: (json) => json.success === true && json.data.id === 'news-001' && json.data.title.length > 10,
      },
      {
        name: 'List Overseas Associations',
        path: '/api/associations',
        validate: (json) => json.success === true && json.total === 137 && Array.isArray(json.data[0].phones),
      },
      {
        name: 'Filter Associations by Country',
        path: '/api/associations?country=Maldives',
        validate: (json) => json.success === true && json.data.every((a) => a.country === 'Maldives'),
      },
      {
        name: 'List Embassies & Missions',
        path: '/api/embassies',
        validate: (json) => json.success === true && json.total === 180 && Array.isArray(json.data[0].services),
      },
      {
        name: 'Filter Embassies by Honorary Consuls',
        path: '/api/embassies?honorary=true',
        validate: (json) => json.success === true && json.data.every((e) => e.is_honorary === true),
      },
      {
        name: '404 on Undefined Route',
        path: '/api/undefined-endpoint',
        validate: (json, status) => status === 404 && json.success === false,
      },
    ];

    let passed = 0;
    for (const test of tests) {
      const res = await worker.fetch(test.path);
      const json = await res.json();
      const isValid = test.validate(json, res.status);

      if (isValid) {
        console.log(`✅ [PASS] ${test.name} (${test.path})`);
        passed++;
      } else {
        console.error(`❌ [FAIL] ${test.name} (${test.path}): Response:`, json);
      }
    }

    console.log('='.repeat(70));
    if (passed === tests.length) {
      console.log(`🎉 ALL ${passed}/${tests.length} EDGE API TESTS PASSED!`);
      process.exitCode = 0;
    } else {
      console.error(`⚠️ ${passed}/${tests.length} tests passed. Some tests failed.`);
      process.exitCode = 1;
    }
  } catch (err) {
    console.error('❌ Test execution error:', err);
    process.exitCode = 1;
  } finally {
    if (worker) {
      await worker.stop();
      console.log('✓ Worker shut down cleanly.');
    }
    process.exit(process.exitCode || 0);
  }
}

runTests();
