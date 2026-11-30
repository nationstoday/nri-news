# NRI.news — 6-Feature Implementation & Merge Guide

This document explains how the **6 proposed feature modules** were implemented, lists **every file created or modified**, and provides a **step-by-step merge guide** for integrating these features into a newer version of the codebase (e.g., when combining with another developer's frontend/backend/D1 updates).

---

## 1. Architecture Overview

The implementation uses a **hybrid frontend + Cloudflare Edge Worker** architecture designed to work both standalone (static preview) and with Cloudflare Workers AI:

1. **Client-Side State (`nri-auth.js`)**:
   - Uses `localStorage` (`NRI_READER`, `NRI_SUB`, `NRI_USAGE`, `NRI_BOOKMARKS`) and `sessionStorage` (`NRI_READ_<articleId>`) to manage reader sessions, subscription plans, monthly usage quotas, and bookmarks.
   - Injects a shared Sign In / Register modal and a navigation user pill (`#navUserPill`) across all pages.
2. **Dedicated Reader Portal (`reader.html`)**:
   - Hosts the Reader Dashboard (monthly usage meters), Subscription & Razorpay Checkout UI, AI Daily NRI Briefing generator, Bookmarks manager, and Profile editor.
3. **Edge API & Workers AI (`src/index.js` + `wrangler.jsonc`)**:
   - Exposes `/api/ai/assistant`, `/api/ai/ask-article`, and `/api/ai/briefing` powered by Cloudflare Workers AI (`@cf/meta/llama-3.1-8b-instruct` via the `AI` binding).
   - Provides `/api/auth/*`, `/api/subscriptions/activate`, and `/api/bookmarks/sync` stubs with `Phase 4 TODO` markers for D1 persistence.
   - Includes graceful client-side and server-side fallbacks when the AI binding or backend is not active (e.g., when serving via `python3 -m http.server 8080`).

---

## 2. Files Created & Modified

### New Files Created
| File | Purpose |
| :--- | :--- |
| `nri-auth.js` | Shared authentication, subscription, paywall, AI quota, bookmark, and modal/nav-pill library (`NRI_AUTH` global). |
| `reader.html` | Reader Account, Subscription Plans (Razorpay SDK), AI Daily Briefing, Bookmarks, and Profile page. |
| `README.md` | Quick-start documentation and API/localStorage reference. |
| `IMPLEMENTATION_AND_MERGE_GUIDE.md` | This implementation and merge guide. |

### Existing Files Modified
| File | What Changed |
| :--- | :--- |
| `index.html` | 1) Included `<script src="nri-auth.js"></script>` in `<head>`.<br>2) Added `<div id="navUserPill"></div>` in the header right-side action bar.<br>3) Added the floating **NRI.news AI Assistant** widget (`#nriAIWidget`) and initialization/chat JS before `</body>`. |
| `article.html` | 1) Included `<script src="nri-auth.js"></script>` in `<head>`.<br>2) Added `<div id="navUserPill"></div>` in the header nav.<br>3) Added the **Ask AI About This Article** panel (`#askAISection`) and paywall container (`#articlePaywall`) before `.article-actions-box`.<br>4) Added paywall enforcement (`enforcePaywall`), bookmark toggle (`toggleBookmarkArticle`), and Ask AI handlers (`askAIArticle`, `callArticleAI`) before `</body>`. |
| `src/index.js` | Replaced the minimal `/api/health` + `ASSETS` router with CORS handling, 3 Workers AI endpoints (`/api/ai/*`), and 5 auth/subscription/bookmark API stubs. |
| `wrangler.jsonc` | Added `"ai": { "binding": "AI" }` and commented `d1_databases` placeholder for Phase 4. |

### Untouched / Backup Files
- `admin.html`, `build.py`, `build_nri_*.py`, and `data/*.json` were **not** modified.
- Pre-modification backups were saved in `backups/`:
  - `backups/index_pre_features.html`
  - `backups/article_pre_features.html`
  - `backups/admin_pre_features.html`
  - `backups/worker_pre_features.js`

---

## 3. How Each of the 6 Features Was Implemented

### Feature 1: Reader Authentication & Profile
- **Files:** `nri-auth.js`, `reader.html`, `index.html`, `article.html`, `src/index.js`
- **Implementation:**
  - `NRI_AUTH.register(email, password, name, country, interests)` stores the reader object in `localStorage` (`NRI_READER`) and activates the `free` plan.
  - `NRI_AUTH.login(email, password)` validates credentials against `NRI_READER` (`btoa(password)` demo check; real PBKDF2 hashing belongs on the backend in D1 Phase 4).
  - `NRI_AUTH.injectLoginModal()` & `NRI_AUTH.openLoginModal(tab)` dynamically render a Sign In / Register modal on any page.
  - `NRI_AUTH.renderNavUserPill('navUserPill')` renders **Sign In** / **Join Free** buttons when logged out, or the user's avatar, name, and `FREE`/`PRO` badge linking to `reader.html` when logged in.
  - `reader.html` (`#tab-profile`) lets users edit their name, country, and comma-separated news interests via `NRI_AUTH.updateProfile()`.

### Feature 2: Subscription & Payment Management
- **Files:** `nri-auth.js`, `reader.html`, `src/index.js`
- **Implementation:**
  - 5 plans defined in `NRI_AUTH` (`PLANS`):
    - `free` (₹0), `monthly` (₹149 / 30 days), `quarterly` (₹399 / 90 days), `halfyearly` (₹699 / 180 days), `yearly` (₹1199 / 365 days).
  - `reader.html` loads `https://checkout.razorpay.com/v1/checkout.js` and renders plan cards in `#plansGrid` plus a Free vs. Premium comparison table and Payment History card.
  - `initPayment(planKey, amount, label)` opens the Razorpay checkout modal (currently configured with `key: 'rzp_test_PLACEHOLDER_KEY'`).
  - On payment success, `NRI_AUTH.activatePlan(planKey, paymentId)` updates `NRI_SUB` with `startDate`, `endDate`, `status: 'active'`, and `paymentId`, and sends a best-effort `POST /api/subscriptions/activate` to the Worker.
  - `NRI_AUTH.getSub()` automatically checks `endDate` and downgrades expired paid plans back to `free`.

### Feature 3: News Paywall & Access Control
- **Files:** `article.html`, `nri-auth.js`
- **Implementation:**
  - Monthly usage resets automatically when `YYYY-MM` changes (`_resetMonthUsage()` in `nri-auth.js`).
  - Free users are allowed **5 full articles per month** (`PLANS.free.articles = 5`); Premium users have unlimited access.
  - On `article.html` load, `enforcePaywall()` runs `NRI_AUTH.canReadArticle()`.
    - **If allowed:** increments `articlesRead` once per browser session per article (`sessionStorage` key `NRI_READ_<id>`).
    - **If limit reached:** truncates and fades out `#articleBody` (`maxHeight: 120px`, CSS gradient `maskImage`), hides `#askAISection`, and displays `NRI_AUTH.getPaywallHTML(used, limit)` inside `#articlePaywall` with Upgrade / Sign In CTAs.

### Feature 4: NRI.news AI Assistant
- **Files:** `index.html`, `src/index.js`, `nri-auth.js`
- **Implementation:**
  - Floating `🤖` button (`#nriAIBtn`) at bottom-right of `index.html` toggles `#nriAIBubble` chat window.
  - Quotas enforced via `NRI_AUTH.canAskAI()` / `NRI_AUTH.markAIQuestion()`: **5 questions/month** (Free) vs **100 questions/month** (Premium).
  - `sendAIMessage()` sends `{ question, context, history }` (last 6 messages) to `POST /api/ai/assistant`.
  - Worker calls `env.AI.run('@cf/meta/llama-3.1-8b-instruct', ...)` with `NRI_SYSTEM_PROMPT`.
  - If the backend is unreachable (e.g., static server), `generateAIFallback(question)` provides topic-aware responses for Passport, UAE/Visa, Embassies, OCI/PIO, PBD, MEA MADAD, and Associations.

### Feature 5: Ask AI About This Article (+ Bookmarks)
- **Files:** `article.html`, `src/index.js`, `nri-auth.js`
- **Implementation:**
  - Blue `#askAISection` panel rendered on `article.html` with 4 AI actions (`Summarize`, `Explain Simply`, `Key Points`, `Ask a Question`) and a `Bookmark` button (`#bmBtn`).
  - Quotas: Free gets **3 demo uses** (`askAiUses`); Premium usage counts toward the **100/month** `aiQuestions` quota. Bookmarks allow **10** (Free) or **unlimited** (Premium).
  - `callArticleAI(type, customQ)` posts `{ prompt, articleTitle, articleContent, email }` (up to 1500 chars of article text) to `POST /api/ai/ask-article`, falling back to `generateArticleFallback()` if offline.

### Feature 6: AI Daily NRI Briefing
- **Files:** `reader.html`, `src/index.js`, `nri-auth.js`
- **Implementation:**
  - Located in the **AI Daily Briefing** tab (`#tab-briefing`) of `reader.html`.
  - Lets the reader select a Country/Region (auto-prefilled from their profile) and Topic.
  - Quota via `NRI_AUTH.canGetBriefing()`: Free users get **1 sample preview** (`briefingDate = 'used'`); Premium users get **1 fresh briefing per day** (`briefingDate = new Date().toDateString()`).
  - `generateBriefing()` calls `POST /api/ai/briefing` on the Worker to generate a 5-story digest via Workers AI, with a client-side `renderMockBriefing()` fallback (showing 2 stories + upsell for Free sample, 5 stories for Premium).

---

## 4. How to Merge These Changes With the Newer Version

Because another intern is actively working on the newer version (likely updating `src/`, D1 migrations, and/or `build_nri_*.py` / HTML pages), follow these steps carefully to avoid losing either set of work.

### Step 1: Watch Out for the Python Build Pipeline (`build.py`)
- In this repo, `build_nri_index.py` and `build_nri_article.py` generate `index.html` and `article.html`.
- **Important:** The 6 features were added **directly to `index.html` and `article.html`**, NOT inside `build_nri_index.py` or `build_nri_article.py`.
- If the newer version runs `python build.py`, it will **overwrite** `index.html` and `article.html`.
- **What to do:**
  - Either port the 3 small HTML/JS blocks (listed in Steps 3 & 4 below) into `build_nri_index.py` and `build_nri_article.py`, **OR**
  - Let the newer version run `build.py` first, and then re-apply the blocks into the newly generated `index.html` and `article.html`.

### Step 2: Copy Standalone New Files Directly
Copy these two files directly into the newer project root (they have no conflicts unless a file with the same name was created):
- `nri-auth.js`
- `reader.html`

### Step 3: Merge `index.html` (3 Insertion Points)
In the newer `index.html` (or `build_nri_index.py` template):
1. **In `<head>`** (before `</head>`):
   ```html
   <script src="nri-auth.js"></script>
   ```
2. **In `<header>` nav** (alongside the right-side CTA button):
   ```html
   <div id="navUserPill"></div>
   ```
3. **Before `</body>`**:
   - Copy the `<!-- FEATURE 4: NRI.news AI ASSISTANT -->` `#nriAIWidget` HTML block and the `<script>` block containing `NRI_AUTH.renderNavUserPill('navUserPill')`, `toggleAIWidget()`, `sendAIMessage()`, and `generateAIFallback()`.
   - *(Note: Watch out for floating widget z-index `8000` if the newer UI adds any bottom-right floating buttons.)*

### Step 4: Merge `article.html` (4 Insertion Points)
In the newer `article.html` (or `build_nri_article.py` template):
1. **In `<head>`** (before `</head>`):
   ```html
   <script src="nri-auth.js"></script>
   ```
2. **In `<header>` nav**:
   ```html
   <div id="navUserPill"></div>
   ```
3. **Inside the article card** (right after `#articleBody` and before `.article-actions-box`):
   - Copy `#askAISection`, its `<style>` block (`.ask-ai-btn`), and `<div id="articlePaywall" style="display:none;"></div>`.
4. **Before `</body>`**:
   - Copy the `<script>` block containing `updateAskAIQuotaNote`, `toggleBookmarkArticle`, `enforcePaywall`, `askAIArticle`, `callArticleAI`, and `generateArticleFallback`.
   - **Check variable compatibility:** `callArticleAI()` reads the global `currentArticle` object (`currentArticle.title`, `currentArticle.content`, `currentArticle.summary`) and `toggleBookmarkArticle()` reads `?id=` from `location.search`. If the newer `article.html` fetches articles from `/api/news` asynchronously instead of `EMBEDDED_NEWS`, ensure `enforcePaywall()` runs **after** `currentArticle` is loaded and rendered.

### Step 5: Merge `src/index.js` & `wrangler.jsonc`
The newer version likely added modular route handlers in `src/api/` (`news.js`, `associations.js`, `embassies.js`, `auth.js`, `users.js`) and D1 bindings.
1. **`wrangler.jsonc`**: Keep the newer `d1_databases` binding and **add** the Workers AI binding alongside it:
   ```jsonc
   "ai": {
     "binding": "AI"
   }
   ```
2. **`src/index.js`**: Do **not** blindly overwrite the newer `src/index.js`! Instead:
   - Keep the newer router for `/api/news`, `/api/associations`, `/api/embassies`, `/api/users`, and admin `/api/auth/*`.
   - **Add** the 3 AI route handlers (`/api/ai/assistant`, `/api/ai/ask-article`, `/api/ai/briefing`) and `callWorkersAI()` helper from our `src/index.js` (or extract them into `src/api/ai.js` and import them).
   - **Add** `/api/subscriptions/activate` and `/api/bookmarks/sync` (or wire them to D1 tables).
   - **Avoid route collisions on `/api/auth/*`:** The newer version uses `/api/auth/login` and `/api/auth/logout` for CMS admin/correspondent accounts. Rename the reader auth endpoints (e.g., `/api/reader/register`, `/api/reader/login`, `/api/reader/me`) if keeping both admin and reader auth separate, or unify them via a `role` column (`reader` vs `correspondent` vs `superadmin`) in D1.

### Step 6: Migrate from `localStorage` to D1 (When Ready)
Currently, `nri-auth.js` stores state in `localStorage`. When connecting to the newer D1 backend:
1. Add D1 tables/columns for `readers` (or `role='reader'` in `users`), `subscriptions` (`plan`, `start_date`, `end_date`, `payment_id`, `status`), `reader_usage` (`month`, `articles_read`, `ai_questions`, `ask_ai_uses`, `briefing_date`), and `bookmarks` (`user_id`, `article_id`).
2. Update `nri-auth.js` methods (`register`, `login`, `activatePlan`, `markArticleRead`, `markAIQuestion`, `toggleBookmark`) to `fetch()` the real D1 API endpoints instead of reading/writing `localStorage`.
3. Enforce the paywall (`canReadArticle`) and AI quotas (`canAskAI`, `canGetBriefing`) **server-side** in the Worker before returning full article bodies or calling `env.AI.run()`.

---

## 5. Post-Merge Configuration & Verification Checklist

1. **Razorpay Key**: In `reader.html`, replace `rzp_test_PLACEHOLDER_KEY` with your real Razorpay Test/Live Key ID, and add server-side payment signature verification (`razorpay_signature` HMAC-SHA256) in `/api/subscriptions/activate` before production launch.
2. **Validate JS Syntax**: Run `node --check` on `nri-auth.js`, `src/index.js`, and all inline `<script>` blocks in `index.html`, `article.html`, and `reader.html` (all currently pass `node --check` with zero syntax errors).
3. **Test Locally**:
   - Static UI + fallback mode: `npm run preview` (`http://localhost:8080`)
   - Full Worker + Workers AI + API routes: `npm run dev` (`http://localhost:8787`)
4. **Test End-to-End Flow**:
   - Register/Sign In from `index.html` → verify `#navUserPill` updates.
   - Open `reader.html` → verify usage meters, Razorpay modal trigger, and AI Daily Briefing.
   - Open `article.html?id=news-001` → verify Ask AI buttons, Bookmark toggle, and paywall trigger after 5 free articles.
   - Open `index.html` → verify floating `🤖` AI Assistant widget responds.
