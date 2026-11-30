/**
 * NRI.news Workers AI Route Handlers
 *
 * Features:
 *  - Feature 4: AI Assistant  → POST /api/ai/assistant
 *  - Feature 5: Ask AI About This Article → POST /api/ai/ask-article
 *  - Feature 6: AI Daily NRI Briefing   → POST /api/ai/briefing
 *  - Subscription logging               → POST /api/subscriptions/activate
 *
 * Uses Cloudflare Workers AI binding (env.AI) with model:
 *   @cf/meta/llama-3.1-8b-instruct
 *
 * All routes are intentionally placed BEFORE the env.DB guard
 * in src/index.js so they work even if D1 is unavailable.
 */

const AI_MODEL = '@cf/meta/llama-3.1-8b-instruct';

const NRI_SYSTEM_PROMPT = `You are the NRI.news AI Assistant — a knowledgeable, friendly guide for 
the Indian diaspora worldwide. You help Non-Resident Indians (NRIs) with:
- Latest news and developments affecting the Indian diaspora
- Visa, OCI card, passport renewal, and consular services information
- Investment in India: NRE/NRO accounts, real estate, mutual funds, regulations
- Tax obligations: FEMA, DTAA treaties, filing requirements in India and abroad
- Cultural events, Pravasi Bharatiya Divas, diaspora community activities
- Education in India, NRI quotas, university admissions
- Emergency assistance abroad: MEA MADAD helpline (+91-11-2301-2113)
- Indian embassies, high commissions, and consular contact information

Always be helpful, accurate, and sensitive to the concerns of Indians living abroad. 
When unsure, recommend consulting official sources like MEA, NORI, or local consulates.
Keep responses concise, structured, and actionable.`;

/**
 * Helper: Call Cloudflare Workers AI
 * @param {object} env  - Worker environment with env.AI binding
 * @param {string} systemPrompt
 * @param {string} userMessage
 * @param {number} maxTokens
 * @returns {Promise<string>}
 */
async function callWorkersAI(env, systemPrompt, userMessage, maxTokens = 512) {
  if (!env.AI) {
    throw new Error('Workers AI binding (env.AI) is not configured.');
  }

  const response = await env.AI.run(AI_MODEL, {
    messages: [
      { role: 'system', content: systemPrompt },
      { role: 'user',   content: userMessage }
    ],
    max_tokens: maxTokens
  });

  // Workers AI returns { response: "..." }
  if (response && typeof response.response === 'string') {
    return response.response.trim();
  }
  throw new Error('Unexpected response shape from Workers AI');
}

/** Shared CORS headers for all AI responses */
function corsHeaders() {
  return {
    'Content-Type': 'application/json',
    'Access-Control-Allow-Origin': '*'
  };
}

// ─────────────────────────────────────────────────────────────
// Feature 4 — NRI.news AI Assistant  (POST /api/ai/assistant)
// ─────────────────────────────────────────────────────────────
export async function handleAIAssistant(request, env) {
  try {
    const body = await request.json();
    const message = (body.message || '').trim();

    if (!message) {
      return new Response(JSON.stringify({ error: 'message is required' }), {
        status: 400,
        headers: corsHeaders()
      });
    }

    const aiReply = await callWorkersAI(env, NRI_SYSTEM_PROMPT, message, 512);

    return new Response(JSON.stringify({ reply: aiReply }), {
      status: 200,
      headers: corsHeaders()
    });
  } catch (err) {
    console.error('[AI Assistant Error]', err);
    return new Response(
      JSON.stringify({
        error: 'AI service temporarily unavailable',
        detail: err.message
      }),
      { status: 503, headers: corsHeaders() }
    );
  }
}

// ─────────────────────────────────────────────────────────────
// Feature 5 — Ask AI About This Article  (POST /api/ai/ask-article)
// ─────────────────────────────────────────────────────────────
export async function handleAskArticle(request, env) {
  try {
    const body = await request.json();
    const question    = (body.question    || '').trim();
    const articleText = (body.articleText || '').trim();
    const articleTitle = (body.articleTitle || 'this article').trim();

    if (!question) {
      return new Response(JSON.stringify({ error: 'question is required' }), {
        status: 400,
        headers: corsHeaders()
      });
    }

    const contextPrompt = `You are an expert NRI news analyst. The reader is asking about an article titled "${articleTitle}".

${articleText ? `Article content:\n---\n${articleText.substring(0, 3000)}\n---\n` : ''}

Answer the reader's question clearly and concisely based on this article context. 
If the question is not related to the article, gently redirect to what the article covers.`;

    const userMessage = `Question: ${question}`;
    const aiReply = await callWorkersAI(env, contextPrompt, userMessage, 400);

    return new Response(JSON.stringify({ reply: aiReply }), {
      status: 200,
      headers: corsHeaders()
    });
  } catch (err) {
    console.error('[Ask Article AI Error]', err);
    return new Response(
      JSON.stringify({
        error: 'AI service temporarily unavailable',
        detail: err.message
      }),
      { status: 503, headers: corsHeaders() }
    );
  }
}

// ─────────────────────────────────────────────────────────────
// Feature 6 — AI Daily NRI Briefing  (POST /api/ai/briefing)
// ─────────────────────────────────────────────────────────────
export async function handleAIBriefing(request, env) {
  try {
    const body = await request.json().catch(() => ({}));
    const region   = (body.region   || 'Global').trim();
    const interests = Array.isArray(body.interests) ? body.interests.join(', ') : 'general NRI news';

    const today = new Date().toLocaleDateString('en-IN', {
      weekday: 'long', year: 'numeric', month: 'long', day: 'numeric', timeZone: 'Asia/Kolkata'
    });

    const briefingPrompt = `You are the NRI.news Daily Briefing AI. Generate a concise, engaging 
daily briefing for NRIs in the ${region} region, interested in: ${interests}.

Today is ${today} (IST).

Structure your briefing as:
1. 🌍 Top 3 diaspora headlines (brief summaries)
2. 📋 Key policy update or regulatory change affecting NRIs
3. 💱 Quick finance tip (remittance rates, NRE/NRO, investment)
4. 📅 Upcoming event or consular service deadline
5. 💬 Motivational closing note for the diaspora

Keep it friendly, informative, and under 400 words. Use emojis sparingly.`;

    const aiReply = await callWorkersAI(env, briefingPrompt, 'Generate today\'s NRI briefing.', 600);

    return new Response(
      JSON.stringify({
        briefing: aiReply,
        region,
        generatedAt: new Date().toISOString()
      }),
      { status: 200, headers: corsHeaders() }
    );
  } catch (err) {
    console.error('[AI Briefing Error]', err);
    return new Response(
      JSON.stringify({
        error: 'AI briefing service temporarily unavailable',
        detail: err.message
      }),
      { status: 503, headers: corsHeaders() }
    );
  }
}

// ─────────────────────────────────────────────────────────────
// Subscription Logging  (POST /api/subscriptions/activate)
// ─────────────────────────────────────────────────────────────
export async function handleSubscriptionActivate(request, env) {
  try {
    const body = await request.json();
    const { planId, planName, amount, currency, paymentId, userEmail } = body;

    if (!planId || !userEmail) {
      return new Response(
        JSON.stringify({ error: 'planId and userEmail are required' }),
        { status: 400, headers: corsHeaders() }
      );
    }

    // Log to D1 if available; otherwise just acknowledge
    if (env.DB) {
      try {
        await env.DB.prepare(`
          INSERT INTO subscriptions (user_email, plan_id, plan_name, amount, currency, payment_id, activated_at)
          VALUES (?, ?, ?, ?, ?, ?, datetime('now'))
          ON CONFLICT(user_email) DO UPDATE SET
            plan_id = excluded.plan_id,
            plan_name = excluded.plan_name,
            amount = excluded.amount,
            currency = excluded.currency,
            payment_id = excluded.payment_id,
            activated_at = excluded.activated_at
        `).bind(userEmail, planId, planName || '', amount || 0, currency || 'INR', paymentId || '').run();
      } catch (dbErr) {
        // subscriptions table may not exist yet — log and continue
        console.warn('[Subscription] DB insert skipped:', dbErr.message);
      }
    }

    console.log('[Subscription Activated]', { userEmail, planId, planName, amount, paymentId });

    return new Response(
      JSON.stringify({
        success: true,
        message: `Subscription activated: ${planName || planId}`,
        userEmail,
        activatedAt: new Date().toISOString()
      }),
      { status: 200, headers: corsHeaders() }
    );
  } catch (err) {
    console.error('[Subscription Activate Error]', err);
    return new Response(
      JSON.stringify({ error: 'Subscription service error', detail: err.message }),
      { status: 503, headers: corsHeaders() }
    );
  }
}
