/**
 * NRI.news — Shared Reader Auth & State Library
 * Handles: Authentication, Subscription, Paywall counters, AI quota
 * Storage: localStorage (frontend-only, with backend API stubs)
 * 
 * Key: NRI_READER  → { email, name, country, interests[], joinedAt }
 * Key: NRI_SUB     → { plan, price, startDate, endDate, status }
 * Key: NRI_USAGE   → { articlesRead, aiQuestions, askAiUses, briefingDate, month }
 */

const NRI_AUTH = (() => {
  const KEYS = {
    READER:  'NRI_READER',
    SUB:     'NRI_SUB',
    USAGE:   'NRI_USAGE',
    BOOKMARKS: 'NRI_BOOKMARKS'
  };

  const PLANS = {
    free:        { label: 'Free',        price: 0,    duration: 0,  articles: 5,   aiQ: 5,   askAi: 3,  briefing: false },
    monthly:     { label: 'Monthly',     price: 149,  duration: 30, articles: 999, aiQ: 100, askAi: 999, briefing: true },
    quarterly:   { label: 'Quarterly',   price: 399,  duration: 90, articles: 999, aiQ: 100, askAi: 999, briefing: true },
    halfyearly:  { label: 'Half-Yearly', price: 699,  duration: 180,articles: 999, aiQ: 100, askAi: 999, briefing: true },
    yearly:      { label: 'Yearly',      price: 1199, duration: 365,articles: 999, aiQ: 100, askAi: 999, briefing: true }
  };

  /* ── Helpers ── */
  function _get(key) { try { return JSON.parse(localStorage.getItem(key)); } catch { return null; } }
  function _set(key, val) { localStorage.setItem(key, JSON.stringify(val)); }

  function _resetMonthUsage() {
    const now = new Date();
    const month = `${now.getFullYear()}-${now.getMonth()}`;
    const usage = _get(KEYS.USAGE) || {};
    if (usage.month !== month) {
      _set(KEYS.USAGE, { articlesRead: 0, aiQuestions: 0, askAiUses: 0, briefingDate: null, month });
      return _get(KEYS.USAGE);
    }
    return usage;
  }

  /* ── Auth ── */
  function isLoggedIn()  { return !!_get(KEYS.READER); }
  function getReader()   { return _get(KEYS.READER); }

  function register(email, password, name, country, interests) {
    // Store hashed-ish password (NOTE: real hashing is on the backend; this is frontend demo)
    const reader = { email, name, country, interests: interests || [], joinedAt: new Date().toISOString(), passwordHash: btoa(password) };
    _set(KEYS.READER, reader);
    // Default free plan
    activatePlan('free');
    return reader;
  }

  function login(email, password) {
    const reader = _get(KEYS.READER);
    if (!reader) return { ok: false, error: 'No account found. Please register first.' };
    if (reader.email !== email) return { ok: false, error: 'Email not found.' };
    if (reader.passwordHash !== btoa(password)) return { ok: false, error: 'Incorrect password.' };
    return { ok: true, reader };
  }

  function logout() {
    // Keep subscription + usage data, just clear session
    localStorage.removeItem(KEYS.READER);
  }

  function updateProfile(updates) {
    const reader = _get(KEYS.READER);
    if (!reader) return false;
    _set(KEYS.READER, { ...reader, ...updates });
    return true;
  }

  /* ── Subscription ── */
  function getSub() {
    const sub = _get(KEYS.SUB);
    if (!sub) return null;
    // Check if expired
    if (sub.plan !== 'free' && sub.endDate && new Date() > new Date(sub.endDate)) {
      // Downgrade to free on expiry
      activatePlan('free');
      return _get(KEYS.SUB);
    }
    return sub;
  }

  function isPremium() {
    const sub = getSub();
    return sub && sub.plan !== 'free' && sub.status === 'active';
  }

  function activatePlan(planKey, paymentId) {
    const plan = PLANS[planKey];
    if (!plan) return false;
    const now = new Date();
    const endDate = plan.duration > 0 ? new Date(now.getTime() + plan.duration * 86400000).toISOString() : null;
    _set(KEYS.SUB, {
      plan: planKey,
      label: plan.label,
      price: plan.price,
      startDate: now.toISOString(),
      endDate,
      status: 'active',
      paymentId: paymentId || null
    });
    return true;
  }

  /* ── Usage / Quota ── */
  function getUsage() { return _resetMonthUsage(); }

  function canReadArticle() {
    if (isPremium()) return { ok: true };
    const usage = getUsage();
    const limit = PLANS.free.articles;
    if (usage.articlesRead >= limit) return { ok: false, reason: 'paywall', used: usage.articlesRead, limit };
    return { ok: true, used: usage.articlesRead, limit };
  }

  function markArticleRead() {
    if (isPremium()) return;
    const usage = getUsage();
    usage.articlesRead = (usage.articlesRead || 0) + 1;
    _set(KEYS.USAGE, usage);
  }

  function canAskAI() {
    if (!isLoggedIn()) return { ok: false, reason: 'login' };
    const usage = getUsage();
    const limit = isPremium() ? PLANS.monthly.aiQ : PLANS.free.aiQ;
    if (usage.aiQuestions >= limit) return { ok: false, reason: 'quota', used: usage.aiQuestions, limit };
    return { ok: true, used: usage.aiQuestions, limit };
  }

  function markAIQuestion() {
    const usage = getUsage();
    usage.aiQuestions = (usage.aiQuestions || 0) + 1;
    _set(KEYS.USAGE, usage);
  }

  function canAskAIArticle() {
    if (!isLoggedIn()) return { ok: false, reason: 'login' };
    const usage = getUsage();
    const limit = isPremium() ? 999 : PLANS.free.askAi;
    if (usage.askAiUses >= limit) return { ok: false, reason: 'quota', used: usage.askAiUses, limit };
    return { ok: true, used: usage.askAiUses, limit };
  }

  function markAskAIArticle() {
    const usage = getUsage();
    if (!isPremium()) {
      usage.askAiUses = (usage.askAiUses || 0) + 1;
    } else {
      // Premium: counts toward general AI quota
      usage.aiQuestions = (usage.aiQuestions || 0) + 1;
    }
    _set(KEYS.USAGE, usage);
  }

  function canGetBriefing() {
    if (!isLoggedIn()) return { ok: false, reason: 'login' };
    const usage = getUsage();
    const today = new Date().toDateString();
    if (!isPremium()) {
      // Free: one sample ever (tracked by briefingDate being set to 'used')
      if (usage.briefingDate === 'used') return { ok: false, reason: 'free_used' };
      return { ok: true, isSample: true };
    }
    // Premium: once per day
    if (usage.briefingDate === today) return { ok: false, reason: 'already_today' };
    return { ok: true };
  }

  function markBriefingUsed() {
    const usage = getUsage();
    usage.briefingDate = isPremium() ? new Date().toDateString() : 'used';
    _set(KEYS.USAGE, usage);
  }

  /* ── Bookmarks ── */
  function getBookmarks() { return _get(KEYS.BOOKMARKS) || []; }

  function toggleBookmark(articleId) {
    if (!isLoggedIn()) return { ok: false, reason: 'login' };
    let bm = getBookmarks();
    const limit = isPremium() ? 9999 : 10;
    if (bm.includes(articleId)) {
      bm = bm.filter(id => id !== articleId);
      _set(KEYS.BOOKMARKS, bm);
      return { ok: true, action: 'removed' };
    }
    if (bm.length >= limit) return { ok: false, reason: 'limit', limit };
    bm.push(articleId);
    _set(KEYS.BOOKMARKS, bm);
    return { ok: true, action: 'added' };
  }

  function isBookmarked(articleId) { return getBookmarks().includes(articleId); }

  /* ── UI Helpers ── */
  function getPlanInfo(planKey) { return PLANS[planKey] || PLANS.free; }
  function getAllPlans() { return PLANS; }

  function formatDate(iso) {
    if (!iso) return 'N/A';
    return new Date(iso).toLocaleDateString('en-IN', { day: 'numeric', month: 'short', year: 'numeric' });
  }

  /* ── Render nav user pill (call on every page) ── */
  function renderNavUserPill(containerId) {
    const el = document.getElementById(containerId);
    if (!el) return;
    if (isLoggedIn()) {
      const r = getReader();
      const sub = getSub();
      const badge = isPremium()
        ? '<span style="background:#FF671F;color:#fff;font-size:0.65rem;padding:2px 6px;border-radius:9999px;font-weight:800;margin-left:6px;">PRO</span>'
        : '<span style="background:#e2e8f0;color:#64748b;font-size:0.65rem;padding:2px 6px;border-radius:9999px;font-weight:700;margin-left:6px;">FREE</span>';
      el.innerHTML = `
        <a href="reader.html" style="display:inline-flex;align-items:center;gap:8px;padding:7px 14px;background:#f1f5f9;border:1px solid #cbd5e1;border-radius:8px;text-decoration:none;color:#07152B;font-weight:700;font-size:0.86rem;transition:all 0.2s;">
          <span style="width:28px;height:28px;border-radius:50%;background:linear-gradient(135deg,#FF671F,#07152B);display:inline-flex;align-items:center;justify-content:center;color:#fff;font-size:0.75rem;font-weight:800;">${(r.name||r.email).charAt(0).toUpperCase()}</span>
          ${(r.name || r.email.split('@')[0])}${badge}
        </a>`;
    } else {
      el.innerHTML = `
        <button onclick="NRI_AUTH.openLoginModal()" style="display:inline-flex;align-items:center;gap:6px;padding:7px 14px;background:#f1f5f9;border:1.5px solid #cbd5e1;border-radius:8px;cursor:pointer;color:#07152B;font-weight:700;font-size:0.86rem;font-family:inherit;transition:all 0.2s;" onmouseover="this.style.background='#e2e8f0'" onmouseout="this.style.background='#f1f5f9'">
          👤 Sign In
        </button>
        <a href="reader.html?tab=register" style="display:inline-flex;align-items:center;gap:6px;padding:7px 14px;background:#FF671F;border:none;border-radius:8px;text-decoration:none;color:#fff;font-weight:700;font-size:0.86rem;transition:all 0.2s;" onmouseover="this.style.background='#e0530e'" onmouseout="this.style.background='#FF671F'">
          ✨ Join Free
        </a>`;
    }
  }

  /* ── Login Modal (injected into page) ── */
  function injectLoginModal() {
    if (document.getElementById('nriLoginModal')) return;
    const modal = document.createElement('div');
    modal.id = 'nriLoginModal';
    modal.innerHTML = `
      <div style="position:fixed;inset:0;background:rgba(0,0,0,0.6);z-index:10000;display:flex;align-items:center;justify-content:center;backdrop-filter:blur(4px);" id="nriLoginOverlay" onclick="if(event.target===this)NRI_AUTH.closeLoginModal()">
        <div style="background:#fff;border-radius:16px;padding:36px 32px;width:100%;max-width:420px;box-shadow:0 20px 60px rgba(0,0,0,0.3);position:relative;">
          <button onclick="NRI_AUTH.closeLoginModal()" style="position:absolute;top:16px;right:16px;background:none;border:none;font-size:1.3rem;cursor:pointer;color:#64748b;">✕</button>
          <div style="text-align:center;margin-bottom:24px;">
            <div style="font-size:2rem;margin-bottom:8px;">🇮🇳</div>
            <div style="font-family:'Cinzel',serif;font-size:1.4rem;font-weight:900;color:#07152B;">NRI<span style="color:#FF671F;">.news</span></div>
            <div id="nriModalSubtitle" style="font-size:0.85rem;color:#64748b;margin-top:4px;">Sign in to your account</div>
          </div>
          
          <!-- Tab switcher -->
          <div style="display:flex;border:1.5px solid #e2e8f0;border-radius:8px;overflow:hidden;margin-bottom:20px;">
            <button id="tabLoginBtn" onclick="NRI_AUTH._switchTab('login')" style="flex:1;padding:9px;font-weight:700;font-size:0.88rem;border:none;cursor:pointer;background:#07152B;color:#fff;font-family:inherit;transition:all 0.2s;">Sign In</button>
            <button id="tabRegBtn" onclick="NRI_AUTH._switchTab('register')" style="flex:1;padding:9px;font-weight:700;font-size:0.88rem;border:none;cursor:pointer;background:#fff;color:#64748b;font-family:inherit;transition:all 0.2s;">Register</button>
          </div>

          <!-- Login form -->
          <form id="nriLoginForm" onsubmit="NRI_AUTH._doLogin(event)">
            <div style="margin-bottom:14px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Email Address</label>
              <input id="loginEmail" type="email" required placeholder="you@example.com" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;transition:border 0.2s;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
            </div>
            <div style="margin-bottom:20px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Password</label>
              <input id="loginPassword" type="password" required placeholder="••••••••" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;transition:border 0.2s;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
            </div>
            <div id="loginError" style="color:#dc2626;font-size:0.83rem;margin-bottom:12px;display:none;padding:8px 12px;background:#fef2f2;border-radius:6px;"></div>
            <button type="submit" style="width:100%;padding:12px;background:#FF671F;color:#fff;border:none;border-radius:8px;font-weight:800;font-size:0.95rem;cursor:pointer;font-family:inherit;transition:all 0.2s;" onmouseover="this.style.background='#e0530e'" onmouseout="this.style.background='#FF671F'">Sign In →</button>
          </form>

          <!-- Register form -->
          <form id="nriRegForm" onsubmit="NRI_AUTH._doRegister(event)" style="display:none;">
            <div style="margin-bottom:12px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Full Name</label>
              <input id="regName" type="text" required placeholder="Rahul Sharma" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
            </div>
            <div style="margin-bottom:12px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Email Address</label>
              <input id="regEmail" type="email" required placeholder="you@example.com" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
            </div>
            <div style="margin-bottom:12px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Password</label>
              <input id="regPassword" type="password" required placeholder="Min 8 characters" minlength="8" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
            </div>
            <div style="margin-bottom:16px;">
              <label style="font-size:0.83rem;font-weight:700;color:#0f172a;display:block;margin-bottom:5px;">Your Country / Region</label>
              <select id="regCountry" style="width:100%;padding:10px 14px;border:1.5px solid #e2e8f0;border-radius:8px;font-size:0.9rem;font-family:inherit;outline:none;" onfocus="this.style.borderColor='#FF671F'" onblur="this.style.borderColor='#e2e8f0'">
                <option value="">Select your country...</option>
                <option>United States of America</option><option>United Arab Emirates</option><option>United Kingdom</option>
                <option>Canada</option><option>Australia</option><option>Singapore</option><option>Saudi Arabia</option>
                <option>Qatar</option><option>Kuwait</option><option>Bahrain</option><option>Oman</option>
                <option>Germany</option><option>Netherlands</option><option>France</option><option>New Zealand</option>
                <option>South Africa</option><option>Malaysia</option><option>Fiji</option><option>Mauritius</option>
                <option>Other</option>
              </select>
            </div>
            <div id="regError" style="color:#dc2626;font-size:0.83rem;margin-bottom:12px;display:none;padding:8px 12px;background:#fef2f2;border-radius:6px;"></div>
            <button type="submit" style="width:100%;padding:12px;background:#FF671F;color:#fff;border:none;border-radius:8px;font-weight:800;font-size:0.95rem;cursor:pointer;font-family:inherit;" onmouseover="this.style.background='#e0530e'" onmouseout="this.style.background='#FF671F'">Create Free Account →</button>
            <p style="font-size:0.76rem;color:#94a3b8;text-align:center;margin-top:10px;">Free plan: 5 articles/month • No credit card required</p>
          </form>
        </div>
      </div>`;
    document.body.appendChild(modal);
  }

  function openLoginModal(tab) {
    injectLoginModal();
    document.getElementById('nriLoginModal').style.display = 'block';
    _switchTab(tab || 'login');
  }

  function closeLoginModal() {
    const m = document.getElementById('nriLoginModal');
    if (m) m.style.display = 'none';
  }

  function _switchTab(tab) {
    const loginForm = document.getElementById('nriLoginForm');
    const regForm   = document.getElementById('nriRegForm');
    const loginBtn  = document.getElementById('tabLoginBtn');
    const regBtn    = document.getElementById('tabRegBtn');
    const subtitle  = document.getElementById('nriModalSubtitle');
    if (!loginForm) return;
    if (tab === 'login') {
      loginForm.style.display = 'block'; regForm.style.display = 'none';
      loginBtn.style.background = '#07152B'; loginBtn.style.color = '#fff';
      regBtn.style.background = '#fff'; regBtn.style.color = '#64748b';
      subtitle.textContent = 'Sign in to your account';
    } else {
      loginForm.style.display = 'none'; regForm.style.display = 'block';
      regBtn.style.background = '#07152B'; regBtn.style.color = '#fff';
      loginBtn.style.background = '#fff'; loginBtn.style.color = '#64748b';
      subtitle.textContent = 'Create your free account';
    }
  }

  function _doLogin(e) {
    e.preventDefault();
    const email = document.getElementById('loginEmail').value.trim();
    const pwd   = document.getElementById('loginPassword').value;
    const errEl = document.getElementById('loginError');
    const result = login(email, pwd);
    if (!result.ok) {
      errEl.textContent = result.error; errEl.style.display = 'block'; return;
    }
    errEl.style.display = 'none';
    closeLoginModal();
    window.location.reload();
  }

  function _doRegister(e) {
    e.preventDefault();
    const name    = document.getElementById('regName').value.trim();
    const email   = document.getElementById('regEmail').value.trim();
    const pwd     = document.getElementById('regPassword').value;
    const country = document.getElementById('regCountry').value;
    const errEl   = document.getElementById('regError');
    if (!name || !email || !pwd) { errEl.textContent = 'Please fill all fields.'; errEl.style.display = 'block'; return; }
    // Check if already registered
    const existing = _get(KEYS.READER);
    if (existing && existing.email === email) {
      errEl.textContent = 'An account with this email already exists. Please sign in.';
      errEl.style.display = 'block'; return;
    }
    register(email, pwd, name, country, []);
    errEl.style.display = 'none';
    closeLoginModal();
    window.location.href = 'reader.html?welcome=1';
  }

  /* ── Paywall Wall HTML ── */
  function getPaywallHTML(articlesUsed, limit) {
    return `
      <div style="text-align:center;padding:48px 24px;background:linear-gradient(135deg,#f8fafc,#eff6ff);border:2px solid #bfdbfe;border-radius:16px;margin:32px 0;">
        <div style="font-size:3rem;margin-bottom:12px;">🔒</div>
        <h3 style="font-family:'Cinzel',serif;font-size:1.5rem;font-weight:900;color:#07152B;margin-bottom:8px;">Premium Article</h3>
        <p style="color:#64748b;font-size:0.95rem;max-width:420px;margin:0 auto 20px;">
          You've read <strong>${articlesUsed}/${limit}</strong> free articles this month. 
          Upgrade to <strong>Premium</strong> for unlimited access to all diaspora news.
        </p>
        <div style="display:flex;gap:12px;justify-content:center;flex-wrap:wrap;">
          <a href="reader.html?tab=subscribe" style="padding:12px 28px;background:#FF671F;color:#fff;border-radius:8px;text-decoration:none;font-weight:800;font-size:0.95rem;transition:all 0.2s;">🚀 Upgrade to Premium</a>
          <button onclick="NRI_AUTH.openLoginModal()" style="padding:12px 24px;background:#fff;color:#07152B;border:2px solid #07152B;border-radius:8px;font-weight:700;font-size:0.95rem;cursor:pointer;font-family:inherit;">Sign In</button>
        </div>
        <p style="font-size:0.78rem;color:#94a3b8;margin-top:16px;">From ₹149/month • Cancel anytime</p>
      </div>`;
  }

  return {
    isLoggedIn, getReader, register, login, logout, updateProfile,
    getSub, isPremium, activatePlan,
    getUsage, canReadArticle, markArticleRead,
    canAskAI, markAIQuestion, canAskAIArticle, markAskAIArticle,
    canGetBriefing, markBriefingUsed,
    getBookmarks, toggleBookmark, isBookmarked,
    getPlanInfo, getAllPlans, formatDate,
    renderNavUserPill, openLoginModal, closeLoginModal,
    injectLoginModal, _switchTab, _doLogin, _doRegister,
    getPaywallHTML
  };
})();
