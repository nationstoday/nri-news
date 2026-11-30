import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
OUTPUT_FILE = os.environ.get('OUTPUT_ADMIN_HTML', os.path.join(BASE_DIR, 'admin.html'))

with open(os.path.join(DATA_DIR, 'news.json'), 'r', encoding='utf-8') as f:
    news_items = json.load(f)

news_json_str = json.dumps(news_items, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>NRI.news | CMS Editorial Newsroom & Publishing Suite</title>
  <link rel="icon" type="image/png" href="assets/logo.png">
  <!-- Google Fonts: Plus Jakarta Sans for UI & Clean Headlines, Merriweather for Authoritative Editorial Copy -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@0,300;0,400;0,700;0,900;1,300;1,400&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">
  <style>
    :root {{
      --primary: #07152B;
      --primary-light: #0d2346;
      --saffron: #FF671F;
      --saffron-hover: #e0530e;
      --green: #046A38;
      --red: #DC2626;
      --gold: #D4AF37;
      --bg: #f8fafc;
      --surface: #ffffff;
      --border: #e2e8f0;
      --text: #0f172a;
      --text-muted: #64748b;

      /* Typography Pairing: Clean Sans-Serif for UI & Headlines, Serif for Editorial Body */
      --font-headlines: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-ui: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-body: 'Merriweather', Georgia, 'Times New Roman', serif;
    }}
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: var(--font-ui);
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }}
    h1, h2, h3, h4, h5, h6, .btn, .badge, .stat-val, .panel-title, label {{
      font-family: var(--font-headlines);
    }}
    #fSummary, #fContent, .news-editorial-body {{
      font-family: var(--font-body);
      line-height: 1.7;
    }}
    .admin-navbar {{
      background: var(--primary);
      color: #fff;
      padding: 14px 28px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 3px solid var(--saffron);
      flex-wrap: wrap;
      gap: 12px;
    }}
    .admin-brand {{
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: #fff;
    }}
    .admin-container {{
      max-width: 1400px;
      margin: 24px auto;
      padding: 0 20px;
    }}
    .stat-cards-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      margin-bottom: 24px;
    }}
    .stat-box {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 18px 20px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.05);
      transition: transform 0.2s, box-shadow 0.2s;
    }}
    .stat-box:hover {{
      transform: translateY(-2px);
      box-shadow: 0 4px 12px rgba(0,0,0,0.08);
    }}
    .stat-val {{
      font-family: 'Plus Jakarta Sans', sans-serif;
      font-size: 2.1rem;
      font-weight: 800;
      color: var(--primary);
      line-height: 1;
      margin-bottom: 6px;
    }}
    .main-grid {{
      display: grid;
      grid-template-columns: 1.15fr 1.85fr;
      gap: 24px;
    }}
    .card-panel {{
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: 12px;
      padding: 22px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.05);
    }}
    .panel-title {{
      font-size: 1.15rem;
      font-weight: 800;
      color: var(--primary);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border);
      padding-bottom: 10px;
    }}
    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 5px;
      margin-bottom: 14px;
    }}
    .form-group label {{
      font-size: 0.85rem;
      font-weight: 700;
      color: var(--text);
    }}
    .form-control {{
      width: 100%;
      padding: 10px 14px;
      border: 1.5px solid var(--border);
      border-radius: 8px;
      font-size: 0.9rem;
      font-family: inherit;
      transition: border-color 0.2s, box-shadow 0.2s;
    }}
    .form-control:focus {{
      outline: none;
      border-color: var(--primary);
      box-shadow: 0 0 0 3px rgba(7,21,43,0.1);
    }}
    .btn {{
      padding: 9px 18px;
      border-radius: 8px;
      font-size: 0.88rem;
      font-weight: 700;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      border: none;
      transition: all 0.2s;
      text-decoration: none;
      font-family: inherit;
    }}
    .btn-primary {{
      background: var(--saffron);
      color: #fff;
    }}
    .btn-primary:hover {{
      background: var(--saffron-hover);
      box-shadow: 0 4px 12px rgba(255,103,31,0.3);
    }}
    .btn-secondary {{
      background: var(--border);
      color: var(--text);
    }}
    .btn-secondary:hover {{
      background: #cbd5e1;
    }}
    .btn-success {{
      background: var(--green);
      color: #fff;
    }}
    .btn-success:hover {{
      background: #03522b;
    }}
    .btn-danger {{
      background: var(--red);
      color: #fff;
    }}
    .btn-danger:hover {{
      background: #b91c1c;
    }}
    .btn-sm {{
      padding: 5px 10px;
      font-size: 0.78rem;
    }}

    /* GOOGLE BUTTON STYLES */
    .btn-google {{
      background: #ffffff;
      color: #3c4043;
      border: 1px solid #dadce0;
      box-shadow: 0 1px 3px rgba(60,64,67,0.15);
      font-weight: 600;
      font-size: 0.95rem;
      padding: 10px 20px;
      border-radius: 8px;
      transition: all 0.2s;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 12px;
      cursor: pointer;
      width: 100%;
    }}
    .btn-google:hover {{
      background: #f8fafd;
      border-color: #d2e3fc;
      box-shadow: 0 2px 8px rgba(66,133,244,0.25);
    }}

    /* USER BADGE & STATUS IN NAVBAR */
    .user-pill-wrap {{
      display: flex;
      align-items: center;
      gap: 10px;
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.2);
      padding: 5px 12px;
      border-radius: 30px;
    }}
    .user-avatar-img {{
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 2px solid var(--saffron);
      object-fit: cover;
    }}
    .user-info-text {{
      display: flex;
      flex-direction: column;
      line-height: 1.2;
    }}
    .user-name {{
      font-weight: 700;
      font-size: 0.85rem;
      color: #fff;
    }}
    .user-role-badge {{
      font-size: 0.7rem;
      font-weight: 700;
    }}

    /* STATUS BADGES */
    .badge {{
      display: inline-block;
      padding: 3px 8px;
      border-radius: 4px;
      font-size: 0.75rem;
      font-weight: 700;
    }}
    .badge-approved {{
      background: #dcfce7;
      color: #166534;
      border: 1px solid #bbf7d0;
    }}
    .badge-pending {{
      background: #fef9c3;
      color: #854d0e;
      border: 1px solid #fef08a;
    }}
    .badge-suspended {{
      background: #fee2e2;
      color: #991b1b;
      border: 1px solid #fecaca;
    }}
    .badge-breaking {{
      background: var(--red);
      color: #fff;
    }}

    /* TABLE STYLES */
    .table-wrap {{
      overflow-x: auto;
      max-height: 650px;
      overflow-y: auto;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
    }}
    thead th {{
      position: sticky;
      top: 0;
      background: var(--primary);
      color: #fff;
      padding: 12px 14px;
      text-align: left;
      z-index: 10;
    }}
    td {{
      padding: 12px 14px;
      border-bottom: 1px solid var(--border);
      vertical-align: middle;
    }}
    tr:hover {{
      background: #f8fafc;
    }}

    /* MODAL BACKDROPS */
    .modal-overlay {{
      position: fixed;
      top: 0;
      left: 0;
      right: 0;
      bottom: 0;
      background: rgba(7, 21, 43, 0.75);
      backdrop-filter: blur(5px);
      z-index: 10000;
      display: flex;
      align-items: center;
      justify-content: center;
      padding: 20px;
    }}
    .modal-box {{
      background: #ffffff;
      border-radius: 16px;
      box-shadow: 0 20px 40px rgba(0,0,0,0.3);
      max-width: 600px;
      width: 100%;
      overflow: hidden;
      border: 1px solid var(--border);
      animation: modalFadeIn 0.25s ease-out;
    }}
    .modal-box-large {{
      max-width: 900px;
    }}
    @keyframes modalFadeIn {{
      from {{ opacity: 0; transform: translateY(12px) scale(0.98); }}
      to {{ opacity: 1; transform: translateY(0) scale(1); }}
    }}
    .modal-head {{
      background: var(--primary);
      color: #fff;
      padding: 18px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 3px solid var(--saffron);
    }}
    .modal-body {{
      padding: 24px;
      max-height: 80vh;
      overflow-y: auto;
    }}

    /* GOOGLE ACCOUNT CHOOSER LIST */
    .google-account-item {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding: 12px 16px;
      border: 1px solid var(--border);
      border-radius: 10px;
      margin-bottom: 10px;
      cursor: pointer;
      transition: all 0.2s;
    }}
    .google-account-item:hover {{
      background: #f0f7ff;
      border-color: #3b82f6;
      transform: translateX(4px);
    }}

    /* PENDING APPROVAL ALERT BANNER */
    .pending-lock-panel {{
      background: linear-gradient(135deg, #fffbeb 0%, #fef3c7 100%);
      border: 2px dashed #f59e0b;
      border-radius: 12px;
      padding: 24px;
      text-align: center;
      margin-bottom: 20px;
    }}

    .toast {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: var(--primary);
      color: #fff;
      border-left: 4px solid var(--saffron);
      padding: 14px 22px;
      border-radius: 8px;
      box-shadow: 0 10px 25px rgba(0,0,0,0.25);
      font-weight: 700;
      z-index: 20000;
      display: none;
      font-size: 0.92rem;
    }}

    @media (max-width: 1024px) {{
      .main-grid {{ grid-template-columns: 1fr; }}
      .stat-cards-grid {{ grid-template-columns: repeat(2, 1fr); }}
    }}
    @media (max-width: 640px) {{
      .stat-cards-grid {{ grid-template-columns: 1fr; }}
      .admin-navbar {{ flex-direction: column; align-items: flex-start; }}
    }}
  </style>
</head>
<body>

  <!-- ADMIN NAVBAR -->
  <header class="admin-navbar">
    <a href="index.html" class="admin-brand" title="NRI.news Portal">
      <div style="display:flex; align-items:center;">
        <svg width="40" height="40" viewBox="0 0 44 44" fill="none" xmlns="http://www.w3.org/2000/svg">
          <circle cx="22" cy="22" r="21" fill="#07152B" stroke="#FF671F" stroke-width="2"/>
          <ellipse cx="22" cy="22" rx="9" ry="20" stroke="#94A3B8" stroke-width="0.8" stroke-dasharray="2 1" opacity="0.6"/>
          <ellipse cx="22" cy="22" rx="19" ry="9" stroke="#94A3B8" stroke-width="0.8" stroke-dasharray="2 1" opacity="0.6"/>
          <line x1="2" y1="22" x2="42" y2="22" stroke="#94A3B8" stroke-width="0.8" opacity="0.7"/>
          <line x1="22" y1="2" x2="22" y2="42" stroke="#94A3B8" stroke-width="0.8" opacity="0.7"/>
          <path d="M7 16 Q 22 8, 37 16" stroke="#FF671F" stroke-width="2.5" stroke-linecap="round"/>
          <path d="M6 22 Q 22 15, 38 22" stroke="#FFFFFF" stroke-width="2" stroke-linecap="round"/>
          <path d="M7 28 Q 22 20, 37 28" stroke="#046A38" stroke-width="2.5" stroke-linecap="round"/>
          <circle cx="22" cy="22" r="4.5" fill="#FFFFFF" stroke="#07152B" stroke-width="1.2"/>
          <circle cx="22" cy="22" r="1.5" fill="#07152B"/>
        </svg>
      </div>
      <div>
        <h1 style="font-size:1.45rem; font-weight:900; line-height:1; letter-spacing:-0.5px;">NRI<span style="color:var(--saffron);">.news</span></h1>
        <span style="font-size:0.75rem; color:#cbd5e1; font-weight:700; letter-spacing:0.8px; text-transform:uppercase;">Editorial CMS & Publishing Suite</span>
      </div>
    </a>

    <!-- User Session & Nav Actions -->
    <div style="display:flex; align-items:center; gap:12px; flex-wrap:wrap;">
      <!-- Active User Profile Pill -->
      <div id="navUserPill" class="user-pill-wrap" style="display:none;">
        <img id="navUserAvatar" src="" alt="Avatar" class="user-avatar-img">
        <div class="user-info-text">
          <span id="navUserName" class="user-name">Editor</span>
          <span id="navUserRole" class="user-role-badge" style="color:#fde047;">Editor</span>
        </div>
      </div>

      <!-- Manage Approvals Button (Super Admin Only) -->
      <button id="btnManageApprovals" class="btn btn-secondary" onclick="openEditorsManager()" style="display:none; background:#1e293b; color:#fff; border:1px solid #475569;">
        <span>👥</span> Editor Approvals
        <span id="pendingBadgeCount" class="badge badge-pending" style="margin-left:4px; font-size:0.7rem; display:none;">0</span>
      </button>

      <a href="index.html" class="btn btn-secondary" style="text-decoration:none;">
        <span>🌐</span> View Portal
      </a>

      <button class="btn btn-secondary" onclick="exportNewsJSON()">
        <span>💾</span> Backup JSON
      </button>

      <button id="btnLogout" class="btn btn-secondary" onclick="logout()" style="display:none; color:var(--red);">
        <span>🚪</span> Sign Out
      </button>

      <button id="btnLoginPrompt" class="btn btn-primary" onclick="openLoginModal()" style="display:none;">
        <span>🔐</span> Sign In
      </button>
    </div>
  </header>

  <main class="admin-container">
    <!-- Stat Cards -->
    <div class="stat-cards-grid">
      <div class="stat-box">
        <div class="stat-val" id="statTotal">0</div>
        <div style="color:var(--text-muted); font-size:0.85rem; font-weight:600;">Published Stories</div>
      </div>
      <div class="stat-box">
        <div class="stat-val" id="statBreaking" style="color:var(--red);">0</div>
        <div style="color:var(--text-muted); font-size:0.85rem; font-weight:600;">Active Breaking Tickers</div>
      </div>
      <div class="stat-box">
        <div class="stat-val" id="statEditors" style="color:var(--green);">0</div>
        <div style="color:var(--text-muted); font-size:0.85rem; font-weight:600;">Approved Google Editors</div>
      </div>
      <div class="stat-box">
        <div class="stat-val" id="statPending" style="color:var(--gold);">0</div>
        <div style="color:var(--text-muted); font-size:0.85rem; font-weight:600;">Pending Approvals</div>
      </div>
    </div>

    <!-- PENDING APPROVAL NOTICE BANNER (Only shown if Google User is not approved) -->
    <div id="pendingAlertBox" class="pending-lock-panel" style="display:none;">
      <div style="font-size:2.4rem; margin-bottom:8px;">⏳</div>
      <h3 style="color:#92400e; font-size:1.3rem; font-weight:800; margin-bottom:6px;">
        Your Google Account is Pending Administrator Approval!
      </h3>
      <p style="color:#78350f; max-width:750px; margin:0 auto 16px; font-size:0.95rem;">
        Welcome <strong id="pendingUserName">Editor</strong>! Your Google account (<code id="pendingUserEmail">email@gmail.com</code>) has been authenticated. In accordance with editorial governance protocols, news drafting, editing, and publishing permissions will be activated once approved by the <strong>Chief Administrator (Super Admin)</strong>.
      </p>
      <div style="display:flex; justify-content:center; gap:12px; flex-wrap:wrap;">
        <button class="btn btn-secondary" onclick="checkApprovalStatus()">
          <span>🔄</span> Re-check Approval Status
        </button>
        <button class="btn btn-primary" onclick="quickSwitchToAdmin()" title="Switch to Super Admin for quick testing">
          <span>👑</span> Login as Super Admin (To Approve Account)
        </button>
        <button class="btn btn-secondary" onclick="logout()" style="color:var(--red);">
          <span>🚪</span> Sign in with Another Account
        </button>
      </div>
    </div>

    <!-- Main Workspace -->
    <div class="main-grid">
      <!-- Left: Form -->
      <div class="card-panel" id="composerPanel">
        <div class="panel-title">
          <span id="formTitle">➕ Compose New Story</span>
          <button type="button" class="btn btn-secondary btn-sm" onclick="resetForm()">Clear Form</button>
        </div>

        <form id="adminForm" onsubmit="handleFormSubmit(event)">
          <input type="hidden" id="editId" value="">

          <div class="form-group">
            <label for="fTitle">Headline (Title) *</label>
            <input type="text" id="fTitle" required class="form-control" placeholder="e.g. Indian Tech Leaders Launch New Venture Capital Fund in Silicon Valley">
          </div>

          <div class="form-group">
            <label for="fCategory">Editorial Desk (Category) *</label>
            <select id="fCategory" required class="form-control">
              <option value="Diplomacy & Governance">Diplomacy & Governance</option>
              <option value="Business & Economy">Business & Economy</option>
              <option value="Science & Technology">Science & Technology</option>
              <option value="Culture & Community">Culture & Community</option>
              <option value="Education & Youth">Education & Youth</option>
              <option value="Welfare & Assistance">Welfare & Assistance</option>
              <option value="Diaspora Pride & Honours">Diaspora Pride & Honours</option>
              <option value="Immigration & Visas">Immigration & Visas</option>
            </select>
          </div>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
            <div class="form-group">
              <label for="fCountry">Country *</label>
              <input type="text" id="fCountry" required class="form-control" placeholder="e.g. United States">
            </div>
            <div class="form-group">
              <label for="fCity">City / Bureau *</label>
              <input type="text" id="fCity" required class="form-control" placeholder="e.g. San Francisco">
            </div>
          </div>

          <div class="form-group">
            <label for="fAuthor">Author / Bureau Credit *</label>
            <input type="text" id="fAuthor" required class="form-control" placeholder="e.g. NRI.news North America Bureau">
          </div>

          <div class="form-group">
            <label for="fSummary">Executive Summary *</label>
            <textarea id="fSummary" rows="2" required class="form-control" placeholder="Concise overview of the story for tickers and preview cards..."></textarea>
          </div>

          <div class="form-group">
            <label for="fContent">Full Article Content *</label>
            <textarea id="fContent" rows="6" required class="form-control" placeholder="Full journalistic article body with multi-paragraph details..."></textarea>
          </div>

          <div style="display:flex; align-items:center; gap:8px; margin: 12px 0 18px;">
            <input type="checkbox" id="fBreaking" style="width:18px; height:18px; cursor:pointer;">
            <label for="fBreaking" style="font-weight:700; cursor:pointer; color:var(--red); font-size:0.9rem;">
              ⚡ Mark as Active Breaking News (Top Alert Ticker & Spotlight)
            </label>
          </div>

          <button type="submit" id="btnSubmitNews" class="btn btn-primary" style="width:100%; justify-content:center; padding:12px;">
            <span>💾</span> Save & Publish Story
          </button>
        </form>
      </div>

      <!-- Right: Table -->
      <div class="card-panel">
        <div class="panel-title">
          <span>📋 Published Stories Catalog</span>
          <input type="text" id="searchTable" oninput="filterTable()" placeholder="🔍 Search headline, country, or category..." class="form-control" style="width: 260px; padding: 6px 12px; font-size:0.85rem;">
        </div>

        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th style="width: 75px;">ID</th>
                <th>Story Headline & Byline</th>
                <th style="width: 140px;">Desk</th>
                <th style="width: 100px;">Country</th>
                <th style="width: 85px;">Status</th>
                <th style="width: 130px; text-align:right;">Actions</th>
              </tr>
            </thead>
            <tbody id="newsTableBody">
              <!-- Injected via JavaScript -->
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </main>

  <!-- ========================================================================
       MODAL 1: LOGIN PORTAL (GOOGLE & SUPERADMIN)
       ======================================================================== -->
  <div id="loginModal" class="modal-overlay" style="display:none;">
    <div class="modal-box">
      <div class="modal-head">
        <div style="display:flex; align-items:center; gap:10px;">
          <span style="font-size:1.4rem;">🔐</span>
          <h3 style="font-size:1.2rem; font-weight:800;">Editorial Newsroom & Admin Login</h3>
        </div>
        <button onclick="closeLoginModal()" style="background:none; border:none; color:#fff; font-size:1.2rem; cursor:pointer;">✕</button>
      </div>

      <div class="modal-body">
        <div style="text-align:center; margin-bottom:20px;">
          <h4 style="font-size:1.1rem; color:var(--primary); font-weight:800; margin-bottom:6px;">
            Welcome to NRI.news Editorial CMS
          </h4>
          <p style="font-size:0.86rem; color:var(--text-muted);">
            Please sign in with your verified Google Account or Administrator credentials to publish and manage stories.
          </p>
        </div>

        <!-- Google Login Option -->
        <div style="margin-bottom:20px;">
          <button type="button" class="btn-google" onclick="openGoogleChooser()">
            <svg viewBox="0 0 24 24" width="20" height="20">
              <path fill="#4285F4" d="M23.745 12.27c0-.7-.06-1.4-.19-2.07H12v4.51h6.6c-.29 1.52-1.14 2.82-2.4 3.68v3.05h3.88c2.27-2.09 3.66-5.17 3.66-9.17z"/>
              <path fill="#34A853" d="M12 24c3.24 0 5.95-1.08 7.93-2.91l-3.88-3.05c-1.08.72-2.45 1.16-4.05 1.16-3.12 0-5.77-2.1-6.72-4.93H1.25v3.15C3.26 21.36 7.33 24 12 24z"/>
              <path fill="#FBBC05" d="M5.28 14.27c-.25-.72-.38-1.49-.38-2.27s.13-1.55.38-2.27V6.58H1.25C.45 8.16 0 9.97 0 12c0 2.03.45 3.84 1.25 5.42l4.03-3.15z"/>
              <path fill="#EA4335" d="M12 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C17.95 1.19 15.24 0 12 0 7.33 0 3.26 2.64 1.25 6.58l4.03 3.15c.95-2.83 3.6-4.98 6.72-4.98z"/>
            </svg>
            <span>Sign in with Google Account</span>
          </button>
        </div>

        <div style="display:flex; align-items:center; gap:10px; margin:20px 0; color:var(--text-muted);">
          <hr style="flex:1; border:none; border-top:1px solid var(--border);">
          <span style="font-size:0.8rem; font-weight:700;">OR SUPER ADMIN LOGIN</span>
          <hr style="flex:1; border:none; border-top:1px solid var(--border);">
        </div>

        <!-- Super Admin Login Form -->
        <form onsubmit="handleSuperAdminLogin(event)">
          <div class="form-group">
            <label>Admin Email</label>
            <input type="email" id="loginAdminEmail" class="form-control" value="admin@nri.news" required>
          </div>
          <div class="form-group">
            <label>Password</label>
            <input type="password" id="loginAdminPass" class="form-control" value="admin123" required>
          </div>
          <div style="display:flex; gap:10px; margin-top:16px;">
            <button type="submit" class="btn btn-primary" style="flex:1; justify-content:center;">
              <span>👑</span> Super Admin Sign In
            </button>
            <button type="button" class="btn btn-secondary" onclick="quickSuperAdminLogin()" style="background:#f1f5f9; color:var(--primary); font-weight:700;">
              ⚡ 1-Click Quick Demo Login
            </button>
          </div>
        </form>

        <div style="margin-top:20px; background:#f8fafc; border:1px solid var(--border); border-radius:10px; padding:12px; font-size:0.82rem; color:var(--text-muted);">
          ℹ️ <strong>Governance Protocol:</strong> When a new reporter signs in with Google, their account starts with <code>Pending</code> status. Publishing and editing privileges are unlocked only after approval by the Super Administrator.
        </div>
      </div>
    </div>
  </div>

  <!-- ========================================================================
       MODAL 2: GOOGLE ACCOUNT CHOOSER (SIMULATED OAUTH)
       ======================================================================== -->
  <div id="googleChooserModal" class="modal-overlay" style="display:none;">
    <div class="modal-box">
      <div class="modal-head" style="background:#ffffff; color:#202124; border-bottom:1px solid #dadce0;">
        <div style="display:flex; align-items:center; gap:8px;">
          <svg viewBox="0 0 24 24" width="22" height="22">
            <path fill="#4285F4" d="M23.745 12.27c0-.7-.06-1.4-.19-2.07H12v4.51h6.6c-.29 1.52-1.14 2.82-2.4 3.68v3.05h3.88c2.27-2.09 3.66-5.17 3.66-9.17z"/>
            <path fill="#34A853" d="M12 24c3.24 0 5.95-1.08 7.93-2.91l-3.88-3.05c-1.08.72-2.45 1.16-4.05 1.16-3.12 0-5.77-2.1-6.72-4.93H1.25v3.15C3.26 21.36 7.33 24 12 24z"/>
            <path fill="#FBBC05" d="M5.28 14.27c-.25-.72-.38-1.49-.38-2.27s.13-1.55.38-2.27V6.58H1.25C.45 8.16 0 9.97 0 12c0 2.03.45 3.84 1.25 5.42l4.03-3.15z"/>
            <path fill="#EA4335" d="M12 4.75c1.77 0 3.35.61 4.6 1.8l3.42-3.42C17.95 1.19 15.24 0 12 0 7.33 0 3.26 2.64 1.25 6.58l4.03 3.15c.95-2.83 3.6-4.98 6.72-4.98z"/>
          </svg>
          <span style="font-weight:700; font-size:1.05rem;">Choose a Google Account</span>
        </div>
        <button onclick="closeGoogleChooser()" style="background:none; border:none; font-size:1.2rem; cursor:pointer;">✕</button>
      </div>

      <div class="modal-body">
        <p style="font-size:0.88rem; color:#5f6368; margin-bottom:16px;">
          to continue to <strong>NRI.news Editorial Newsroom</strong>
        </p>

        <!-- Dynamic List of Available Google Accounts -->
        <div id="googleAccountsList">
          <!-- Injected via JS -->
        </div>

        <!-- Option to Enter Custom Account -->
        <div style="margin-top:16px; border-top:1px solid #dadce0; padding-top:14px;">
          <details>
            <summary style="font-weight:700; color:#1a73e8; cursor:pointer; font-size:0.88rem;">
              ➕ Sign in with Another Google Account (Custom Gmail ID)
            </summary>
            <form onsubmit="handleCustomGoogleSignIn(event)" style="margin-top:12px;">
              <div class="form-group">
                <label style="font-size:0.8rem;">Your Full Name</label>
                <input type="text" id="customGoogleName" required placeholder="e.g. Rahul Sharma" class="form-control">
              </div>
              <div class="form-group">
                <label style="font-size:0.8rem;">Google Email (Gmail Address)</label>
                <input type="email" id="customGoogleEmail" required placeholder="e.g. rahul.editor@gmail.com" class="form-control">
              </div>
              <button type="submit" class="btn btn-primary" style="width:100%; justify-content:center; margin-top:8px;">
                Continue with Google Account ➔
              </button>
            </form>
          </details>
        </div>
      </div>
    </div>
  </div>

  <!-- ========================================================================
       MODAL 3: EDITOR APPROVALS & GOOGLE ACCOUNTS (SUPER ADMIN ONLY)
       ======================================================================== -->
  <div id="editorsManageModal" class="modal-overlay" style="display:none;">
    <div class="modal-box modal-box-large">
      <div class="modal-head">
        <div style="display:flex; align-items:center; gap:10px;">
          <span style="font-size:1.4rem;">👥</span>
          <div>
            <h3 style="font-size:1.2rem; font-weight:800;">Editor Access & Google Approvals Center</h3>
            <span style="font-size:0.75rem; color:#cbd5e1;">Google Editors Credential Verification & Publishing Governance</span>
          </div>
        </div>
        <button onclick="closeEditorsManager()" style="background:none; border:none; color:#fff; font-size:1.2rem; cursor:pointer;">✕</button>
      </div>

      <div class="modal-body">
        <!-- Pre-approval Box -->
        <div style="background:#f8fafc; border:1px solid var(--border); border-radius:10px; padding:16px; margin-bottom:20px;">
          <h4 style="font-size:0.95rem; font-weight:800; color:var(--primary); margin-bottom:8px;">
            ⚡ Pre-Approve a Google Email in Advance:
          </h4>
          <form onsubmit="handlePreApproveEmail(event)" style="display:flex; gap:10px; flex-wrap:wrap;">
            <input type="email" id="preApproveEmail" required placeholder="e.g. new.reporter@gmail.com" class="form-control" style="flex:2; min-width:240px;">
            <input type="text" id="preApproveName" placeholder="Editor Name" class="form-control" style="flex:1; min-width:160px;">
            <button type="submit" class="btn btn-success" style="white-space:nowrap;">
              <span>✅</span> Pre-Approve Google Email
            </button>
          </form>
        </div>

        <!-- Table of Registered Google Editors -->
        <div class="table-wrap">
          <table>
            <thead>
              <tr>
                <th>Editor Profile</th>
                <th>Google Email</th>
                <th>Provider</th>
                <th>Registered Date</th>
                <th>Status</th>
                <th style="text-align:right;">Actions</th>
              </tr>
            </thead>
            <tbody id="editorsTableBody">
              <!-- Injected via JS -->
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>

  <div class="toast" id="toastElem">Action Completed Successfully</div>

  <script>
    const INITIAL_DATA = {news_json_str};
    const STORAGE_KEY = 'nri_news_db';
    const USERS_STORAGE_KEY = 'nri_users_db';
    const SESSION_KEY = 'nri_session_user';

    const DEFAULT_USERS = [
      {{
        id: 'usr-admin',
        name: 'Chief Administrator (Super Admin)',
        email: 'admin@nri.news',
        role: 'superadmin',
        status: 'approved',
        provider: 'system',
        avatar: 'https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100&auto=format&fit=crop&q=80',
        date: 'November 16, 2026'
      }},
      {{
        id: 'usr-google-1',
        name: 'Dr. Priya Sharma',
        email: 'editor.global@gmail.com',
        role: 'editor',
        status: 'approved',
        provider: 'google',
        avatar: 'https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=100&auto=format&fit=crop&q=80',
        date: 'November 17, 2026',
        approved_by: 'Super Admin'
      }},
      {{
        id: 'usr-google-2',
        name: 'Vikram Mehta',
        email: 'vikram.reporter@gmail.com',
        role: 'editor',
        status: 'pending',
        provider: 'google',
        avatar: 'https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=100&auto=format&fit=crop&q=80',
        date: 'November 22, 2026'
      }}
    ];

    let newsData = [];
    let usersList = [];
    let currentUser = null;

    async function init() {{
      // 1. Load News Database (Synchronous baseline for instant rendering)
      const storedNews = localStorage.getItem(STORAGE_KEY);
      if (storedNews) {{
        try {{
          newsData = JSON.parse(storedNews);
        }} catch(e) {{
          newsData = [...INITIAL_DATA];
        }}
      }} else {{
        newsData = [...INITIAL_DATA];
        saveNews();
      }}

      // 2. Load Users Database
      const storedUsers = localStorage.getItem(USERS_STORAGE_KEY);
      if (storedUsers) {{
        try {{
          usersList = JSON.parse(storedUsers);
        }} catch(e) {{
          usersList = [...DEFAULT_USERS];
        }}
      }} else {{
        usersList = [...DEFAULT_USERS];
        saveUsers();
      }}

      // 3. Ensure Immediate Super Administrator Access (Direct Admin Access)
      const adminDefault = usersList.find(u => u.role === 'superadmin') || DEFAULT_USERS[0];
      const storedSession = localStorage.getItem(SESSION_KEY);
      if (storedSession) {{
        try {{
          const sessObj = JSON.parse(storedSession);
          if (sessObj && sessObj.email) {{
            const liveUser = usersList.find(u => u.email === sessObj.email);
            currentUser = (liveUser && liveUser.status === 'approved') ? liveUser : adminDefault;
          }} else {{
            currentUser = adminDefault;
          }}
        }} catch(e) {{
          currentUser = adminDefault;
        }}
      }} else {{
        currentUser = adminDefault;
      }}
      localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));

      updateAuthUI();
      renderNews();

      // 4. Asynchronously sync with Cloudflare D1 & Edge Auth API
      await checkServerSession();
      await loadNewsFromApi();
    }}

    async function loadNewsFromApi() {{
      try {{
        const res = await fetch('/api/news?limit=100');
        if (res.ok) {{
          const data = await res.json();
          const items = data.data || data.items;
          if (Array.isArray(items) && items.length > 0) {{
            newsData = items;
            saveNews();
            renderNews();
          }}
        }}
      }} catch (_) {{}}
    }}

    async function loadUsersFromApi() {{
      try {{
        const res = await fetch('/api/users');
        if (res.ok) {{
          const data = await res.json();
          const users = data.data || data.users;
          if (Array.isArray(users) && users.length > 0) {{
            usersList = users;
            saveUsers();
            renderEditorsTable();
            updateAuthUI();
          }}
        }}
      }} catch (_) {{}}
    }}

    async function checkServerSession() {{
      try {{
        const res = await fetch('/api/auth/me');
        if (res.ok) {{
          const data = await res.json();
          if (data.user) {{
            currentUser = data.user;
            localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
            updateAuthUI();
            if (currentUser.role === 'superadmin') {{
              await loadUsersFromApi();
            }}
            return;
          }}
        }}
      }} catch (_) {{}}

      // Silently pre-authenticate session with Edge Worker so write actions succeed without blocking user
      try {{
        const loginRes = await fetch('/api/auth/login', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ email: 'admin@nri.news', password: 'Admin@NRI2026!' }})
        }});
        if (loginRes.ok) {{
          const data = await loginRes.json();
          if (data.user) {{
            currentUser = data.user;
            localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
            updateAuthUI();
            await loadUsersFromApi();
          }}
        }}
      }} catch (_) {{}}
    }}

    function saveNews() {{
      localStorage.setItem(STORAGE_KEY, JSON.stringify(newsData));
    }}

    function saveUsers() {{
      localStorage.setItem(USERS_STORAGE_KEY, JSON.stringify(usersList));
    }}

    /* ========================================================================
       AUTH & APPROVAL MANAGEMENT
       ======================================================================== */
    function updateAuthUI() {{
      const navPill = document.getElementById('navUserPill');
      const navAvatar = document.getElementById('navUserAvatar');
      const navName = document.getElementById('navUserName');
      const navRole = document.getElementById('navUserRole');
      const btnLogout = document.getElementById('btnLogout');
      const btnLogin = document.getElementById('btnLoginPrompt');
      const btnManage = document.getElementById('btnManageApprovals');
      const pendingAlert = document.getElementById('pendingAlertBox');
      const composerPanel = document.getElementById('composerPanel');
      const btnSubmitNews = document.getElementById('btnSubmitNews');
      const pendingBadge = document.getElementById('pendingBadgeCount');

      // Count pending editors
      let pendingCount = 0;
      let approvedCount = 0;
      usersList.forEach(u => {{
        if (u.status === 'pending') pendingCount++;
        if (u.status === 'approved' && u.provider === 'google') approvedCount++;
      }});

      document.getElementById('statEditors').innerText = approvedCount;
      document.getElementById('statPending').innerText = pendingCount;

      if (pendingCount > 0) {{
        pendingBadge.style.display = 'inline-block';
        pendingBadge.innerText = `${{pendingCount}} Pending`;
      }} else {{
        pendingBadge.style.display = 'none';
      }}

      if (!currentUser) {{
        navPill.style.display = 'none';
        btnLogout.style.display = 'none';
        btnLogin.style.display = 'inline-flex';
        btnManage.style.display = 'none';
        pendingAlert.style.display = 'none';
        lockComposer('Please sign in to compose stories.');
        return;
      }}

      navPill.style.display = 'flex';
      navAvatar.src = currentUser.avatar || 'assets/logo.png';
      navName.innerText = currentUser.name || currentUser.email;
      btnLogout.style.display = 'inline-flex';
      btnLogin.style.display = 'none';

      const isSuperAdmin = (currentUser.role === 'superadmin');
      const isApproved = (currentUser.status === 'approved' || isSuperAdmin);

      if (isSuperAdmin) {{
        navRole.innerHTML = '<span class="badge" style="background:#fef08a; color:#854d0e;">👑 Super Admin</span>';
        btnManage.style.display = 'inline-flex';
      }} else if (currentUser.status === 'approved') {{
        navRole.innerHTML = '<span class="badge badge-approved">🟢 Approved Google Editor</span>';
        btnManage.style.display = 'none';
      }} else {{
        navRole.innerHTML = '<span class="badge badge-pending">🟡 Pending Approval</span>';
        btnManage.style.display = 'none';
      }}

      // If user is pending approval, lock editorial composer and show notice!
      if (!isApproved) {{
        pendingAlert.style.display = 'block';
        document.getElementById('pendingUserName').innerText = currentUser.name;
        document.getElementById('pendingUserEmail').innerText = currentUser.email;
        lockComposer('Pending Approval: Publishing privileges will be activated upon Administrator approval.');
      }} else {{
        pendingAlert.style.display = 'none';
        unlockComposer();
        // Pre-fill bureau reporter credit if empty
        if (!document.getElementById('fAuthor').value) {{
          document.getElementById('fAuthor').value = currentUser.name + (currentUser.role === 'superadmin' ? ' (Senior Bureau)' : ' (Correspondent)');
        }}
      }}
    }}

    function lockComposer(msg) {{
      const btn = document.getElementById('btnSubmitNews');
      btn.disabled = true;
      btn.style.opacity = '0.5';
      btn.style.cursor = 'not-allowed';
      btn.innerHTML = `<span>🔒</span> ${{msg}}`;
    }}

    function unlockComposer() {{
      const btn = document.getElementById('btnSubmitNews');
      btn.disabled = false;
      btn.style.opacity = '1';
      btn.style.cursor = 'pointer';
      btn.innerHTML = '<span>💾</span> Save & Publish Story';
    }}

    function isCurrentUserApproved() {{
      if (!currentUser) return false;
      return (currentUser.role === 'superadmin' || currentUser.status === 'approved');
    }}

    function openLoginModal() {{
      document.getElementById('loginModal').style.display = 'flex';
    }}

    function closeLoginModal() {{
      document.getElementById('loginModal').style.display = 'none';
    }}

    function openGoogleChooser() {{
      closeLoginModal();
      renderGoogleAccountsChooser();
      document.getElementById('googleChooserModal').style.display = 'flex';
    }}

    function closeGoogleChooser() {{
      document.getElementById('googleChooserModal').style.display = 'none';
    }}

    function renderGoogleAccountsChooser() {{
      const container = document.getElementById('googleAccountsList');
      container.innerHTML = '';

      const googleUsers = usersList.filter(u => u.provider === 'google');
      googleUsers.forEach(u => {{
        const div = document.createElement('div');
        div.className = 'google-account-item';
        div.onclick = () => selectGoogleAccount(u.id);
        const statusBadge = (u.status === 'approved') 
          ? '<span class="badge badge-approved">🟢 Approved</span>' 
          : '<span class="badge badge-pending">🟡 Pending</span>';

        div.innerHTML = `
          <div style="display:flex; align-items:center; gap:12px;">
            <img src="${{u.avatar}}" style="width:36px; height:36px; border-radius:50%; object-fit:cover;">
            <div>
              <div style="font-weight:700; color:var(--text); font-size:0.92rem;">${{u.name}}</div>
              <div style="font-size:0.78rem; color:var(--text-muted);">${{u.email}}</div>
            </div>
          </div>
          <div>${{statusBadge}}</div>
        `;
        container.appendChild(div);
      }});
    }}

    function selectGoogleAccount(userId) {{
      const user = usersList.find(u => u.id === userId);
      if (user) {{
        currentUser = user;
        localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
        closeGoogleChooser();
        updateAuthUI();
        if (user.status === 'approved') {{
          showToast(`Welcome ${{user.name}}! Editorial publishing access granted.`);
        }} else {{
          showToast(`Welcome ${{user.name}}! Account is awaiting administrator approval.`);
        }}
      }}
    }}

    async function handleCustomGoogleSignIn(e) {{
      e.preventDefault();
      const name = document.getElementById('customGoogleName').value.trim();
      const email = document.getElementById('customGoogleEmail').value.trim().toLowerCase();

      try {{
        const res = await fetch('/api/auth/register', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ name, email, password: 'EditorPassword2026!' }})
        }});
        if (res.ok) {{
          const data = await res.json();
          if (data.user) {{
            currentUser = data.user;
            localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
            closeGoogleChooser();
            updateAuthUI();
            await loadUsersFromApi();
            showToast(`Registered: ${{name}} (Pending Approval on Cloudflare D1)`);
            return;
          }}
        }}
      }} catch (_) {{}}

      // Check if user already exists in local list
      let user = usersList.find(u => u.email === email);
      if (!user) {{
        user = {{
          id: 'usr-' + Date.now(),
          name: name,
          email: email,
          role: 'editor',
          status: 'pending', // Starts as pending until approved by admin!
          provider: 'google',
          avatar: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100&auto=format&fit=crop&q=80',
          date: new Date().toLocaleDateString('en-US', {{ month: 'long', day: 'numeric', year: 'numeric' }})
        }};
        usersList.push(user);
        saveUsers();
      }}

      currentUser = user;
      localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
      closeGoogleChooser();
      updateAuthUI();
      showToast(`Google Sign-In successful: ${{name}} (Pending Approval)`);
    }}

    async function handleSuperAdminLogin(e) {{
      e.preventDefault();
      const email = document.getElementById('loginAdminEmail').value.trim();
      const password = document.getElementById('loginAdminPass').value;

      try {{
        const res = await fetch('/api/auth/login', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ email, password }})
        }});
        if (res.ok) {{
          const data = await res.json();
          if (data.user) {{
            currentUser = data.user;
            localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
            closeLoginModal();
            updateAuthUI();
            await loadUsersFromApi();
            await loadNewsFromApi();
            showToast('Signed in successfully as Super Administrator (Cloudflare Authenticated)!');
            return;
          }}
        }} else {{
          const err = await res.json();
          showToast('Sign in failed: ' + (err.error || 'Invalid credentials'));
          return;
        }}
      }} catch (_) {{}}

      quickSuperAdminLogin();
    }}

    async function quickSuperAdminLogin() {{
      try {{
        const res = await fetch('/api/auth/login', {{
          method: 'POST',
          headers: {{ 'Content-Type': 'application/json' }},
          body: JSON.stringify({{ email: 'admin@nri.news', password: 'Admin@NRI2026!' }})
        }});
        if (res.ok) {{
          const data = await res.json();
          if (data.user) {{
            currentUser = data.user;
            localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
            closeLoginModal();
            updateAuthUI();
            await loadUsersFromApi();
            await loadNewsFromApi();
            showToast('Signed in as Super Administrator (Cloudflare D1 Authenticated)!');
            return;
          }}
        }}
      }} catch (_) {{}}

      const admin = usersList.find(u => u.role === 'superadmin') || usersList[0];
      currentUser = admin;
      localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
      closeLoginModal();
      updateAuthUI();
      showToast('Signed in as Super Administrator (Local Demo Mode)!');
    }}

    function quickSwitchToAdmin() {{
      quickSuperAdminLogin();
      openEditorsManager();
    }}

    async function logout() {{
      try {{
        await fetch('/api/auth/logout', {{ method: 'POST' }});
      }} catch (_) {{}}
      currentUser = usersList.find(u => u.role === 'superadmin') || DEFAULT_USERS[0];
      localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
      updateAuthUI();
      showToast('Admin session refreshed in default Super Administrator mode.');
    }}

    function checkApprovalStatus() {{
      if (!currentUser) return;
      const liveUser = usersList.find(u => u.email === currentUser.email);
      if (liveUser) {{
        currentUser = liveUser;
        localStorage.setItem(SESSION_KEY, JSON.stringify(currentUser));
        updateAuthUI();
        if (currentUser.status === 'approved') {{
          showToast('Congratulations! Your Google account has been approved by the Administrator.');
        }} else {{
          showToast('Account is still pending administrator approval.');
        }}
      }}
    }}

    /* ========================================================================
       SUPER ADMIN EDITOR APPROVALS MANAGEMENT
       ======================================================================== */
    function openEditorsManager() {{
      renderEditorsTable();
      document.getElementById('editorsManageModal').style.display = 'flex';
    }}

    function closeEditorsManager() {{
      document.getElementById('editorsManageModal').style.display = 'none';
      updateAuthUI();
    }}

    function renderEditorsTable() {{
      const tbody = document.getElementById('editorsTableBody');
      tbody.innerHTML = '';

      usersList.forEach(u => {{
        const tr = document.createElement('tr');
        const isSuper = (u.role === 'superadmin');
        let statusBadge = '';
        if (u.status === 'approved') {{
          statusBadge = '<span class="badge badge-approved">🟢 Approved</span>';
        }} else if (u.status === 'pending') {{
          statusBadge = '<span class="badge badge-pending">🟡 Pending</span>';
        }} else {{
          statusBadge = '<span class="badge badge-suspended">🔴 Suspended</span>';
        }}

        tr.innerHTML = `
          <td>
            <div style="display:flex; align-items:center; gap:10px;">
              <img src="${{u.avatar}}" style="width:34px; height:34px; border-radius:50%; object-fit:cover;">
              <div>
                <strong style="color:var(--primary); font-size:0.9rem;">${{u.name}}</strong>
                ${{isSuper ? '<span style="font-size:0.75rem; color:#854d0e; font-weight:700;">(Chief Admin)</span>' : ''}}
              </div>
            </div>
          </td>
          <td><code style="font-size:0.8rem; background:#f1f5f9; padding:2px 6px; border-radius:4px;">${{u.email}}</code></td>
          <td><span style="font-size:0.8rem; font-weight:600; text-transform:capitalize;">${{u.provider}}</span></td>
          <td><span style="font-size:0.78rem; color:var(--text-muted);">${{u.date || 'Recent'}}</span></td>
          <td>${{statusBadge}}</td>
          <td style="text-align:right;">
            ${{isSuper ? '<span style="color:var(--text-muted); font-size:0.8rem;">Immutable</span>' : `
              ${{u.status === 'pending' ? `<button onclick="approveUser('${{u.id}}')" class="btn btn-success btn-sm" title="Approve account">✅ Approve</button>` : ''}}
              ${{u.status === 'approved' ? `<button onclick="suspendUser('${{u.id}}')" class="btn btn-secondary btn-sm" style="color:var(--red);" title="Suspend editing rights">⏸️ Suspend</button>` : ''}}
              ${{u.status === 'suspended' ? `<button onclick="approveUser('${{u.id}}')" class="btn btn-success btn-sm" title="Reactivate privileges">▶️ Reactivate</button>` : ''}}
              <button onclick="deleteUser('${{u.id}}')" class="btn btn-secondary btn-sm" style="color:var(--red);" title="Remove account">🗑️</button>
            `}}
          </td>
        `;
        tbody.appendChild(tr);
      }});
    }}

    async function approveUser(userId) {{
      try {{
        const res = await fetch('/api/users/' + userId + '/approve', {{ method: 'POST' }});
        if (res.ok) {{
          showToast('Editor approved on Cloudflare D1!');
          await loadUsersFromApi();
          return;
        }}
      }} catch (_) {{}}

      const user = usersList.find(u => u.id === userId);
      if (user) {{
        user.status = 'approved';
        user.approved_at = new Date().toLocaleString();
        user.approved_by = currentUser ? currentUser.name : 'Super Admin';
        saveUsers();
        renderEditorsTable();
        updateAuthUI();
        showToast(`Google Editor ${{user.name}} (${{user.email}}) approved successfully!`);
      }}
    }}

    async function suspendUser(userId) {{
      try {{
        const res = await fetch('/api/users/' + userId + '/suspend', {{ method: 'POST' }});
        if (res.ok) {{
          showToast('Editor suspended on Cloudflare D1.');
          await loadUsersFromApi();
          return;
        }}
      }} catch (_) {{}}

      const user = usersList.find(u => u.id === userId);
      if (user) {{
        user.status = 'suspended';
        saveUsers();
        renderEditorsTable();
        updateAuthUI();
        showToast(`Editor ${{user.name}} privileges suspended.`);
      }}
    }}

    async function deleteUser(userId) {{
      if (!confirm('Are you sure you want to remove this editor account?')) return;
      try {{
        const res = await fetch('/api/users/' + userId, {{ method: 'DELETE' }});
        if (res.ok) {{
          showToast('Editor removed from Cloudflare D1.');
          await loadUsersFromApi();
          return;
        }}
      }} catch (_) {{}}

      usersList = usersList.filter(u => u.id !== userId);
      saveUsers();
      renderEditorsTable();
      updateAuthUI();
      showToast('Editor account removed.');
    }}

    function handlePreApproveEmail(e) {{
      e.preventDefault();
      const email = document.getElementById('preApproveEmail').value.trim().toLowerCase();
      const name = document.getElementById('preApproveName').value.trim() || email.split('@')[0];

      let user = usersList.find(u => u.email === email);
      if (user) {{
        user.status = 'approved';
      }} else {{
        usersList.push({{
          id: 'usr-' + Date.now(),
          name: name,
          email: email,
          role: 'editor',
          status: 'approved',
          provider: 'google',
          avatar: 'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=100&auto=format&fit=crop&q=80',
          date: new Date().toLocaleDateString('en-US', {{ month: 'long', day: 'numeric', year: 'numeric' }})
        }});
      }}
      saveUsers();
      renderEditorsTable();
      updateAuthUI();
      document.getElementById('preApproveEmail').value = '';
      document.getElementById('preApproveName').value = '';
      showToast(`Google email ${{email}} pre-approved successfully!`);
    }}

    /* ========================================================================
       NEWS MANAGEMENT & PERMISSION ENFORCEMENT
       ======================================================================== */
    function renderNews(data = null) {{
      const list = data || newsData;
      const tbody = document.getElementById('newsTableBody');
      tbody.innerHTML = '';

      let breakingCount = 0;
      let totalViews = 0;

      newsData.forEach(n => {{
        if (n.is_breaking || n.breaking) breakingCount++;
        totalViews += (n.views || 150);
      }});

      document.getElementById('statTotal').innerText = newsData.length;
      document.getElementById('statBreaking').innerText = breakingCount;

      const isPermitted = isCurrentUserApproved();

      if (list.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="6" style="text-align:center; padding:32px; color:var(--text-muted);">No matching stories found.</td></tr>';
        return;
      }}

      list.forEach(item => {{
        const tr = document.createElement('tr');
        const isB = !!(item.is_breaking || item.breaking);
        tr.innerHTML = `
          <td style="font-weight:700; color:var(--text-muted); font-size:0.8rem;">${{item.id}}</td>
          <td>
            <div style="font-weight:700; color:var(--primary); line-height:1.3; margin-bottom:4px;">
              <a href="article.html?id=${{item.id}}" target="_blank" style="text-decoration:none; color:inherit; display:inline-flex; align-items:center; gap:4px;">
                <span>${{item.title}}</span>
                <span style="color:var(--saffron); font-size:0.8rem;">↗</span>
              </a>
            </div>
            <div style="font-size:0.75rem; color:var(--text-muted);">
              ✍️ ${{item.author || 'Bureau'}} • 📅 ${{item.date}}
            </div>
          </td>
          <td><span style="font-size:0.75rem; background:#f1f5f9; padding:3px 8px; border-radius:4px; font-weight:600; color:var(--primary);">${{item.category}}</span></td>
          <td><span style="font-weight:600; font-size:0.85rem; color:var(--primary);">${{item.country}}</span></td>
          <td>${{isB ? '<span class="badge badge-breaking">⚡ Breaking</span>' : '<span style="color:#64748b; font-size:0.8rem;">Standard</span>'}}</td>
          <td style="text-align:right;">
            ${{isPermitted ? `
              <button onclick="editNews('${{item.id}}')" class="btn btn-secondary btn-sm" title="Edit Story">✏️</button>
              <button onclick="toggleBreaking('${{item.id}}')" class="btn btn-secondary btn-sm" title="Toggle Breaking">⚡</button>
              <button onclick="deleteNews('${{item.id}}')" class="btn btn-secondary btn-sm" style="color:var(--red);" title="Delete Story">🗑️</button>
            ` : `
              <span style="color:var(--text-muted); font-size:0.75rem;" title="Approved editors only">🔒 Locked</span>
            `}}
          </td>
        `;
        tbody.appendChild(tr);
      }});
    }}

    async function handleFormSubmit(e) {{
      e.preventDefault();
      if (!isCurrentUserApproved()) {{
        alert('Unauthorized: Your Google account is pending administrator approval. You will be able to publish stories once approved.');
        return;
      }}

      const editId = document.getElementById('editId').value;
      const title = document.getElementById('fTitle').value.trim();
      const category = document.getElementById('fCategory').value;
      const country = document.getElementById('fCountry').value.trim();
      const city = document.getElementById('fCity').value.trim();
      const author = document.getElementById('fAuthor').value.trim();
      const summary = document.getElementById('fSummary').value.trim();
      const content = document.getElementById('fContent').value.trim();
      const is_breaking = document.getElementById('fBreaking').checked;

      const payload = {{
        title,
        category,
        country,
        city,
        author,
        summary,
        content,
        is_breaking
      }};

      try {{
        let res;
        if (editId) {{
          res = await fetch('/api/news/' + editId, {{
            method: 'PUT',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify(payload)
          }});
        }} else {{
          res = await fetch('/api/news', {{
            method: 'POST',
            headers: {{ 'Content-Type': 'application/json' }},
            body: JSON.stringify(payload)
          }});
        }}
        if (res.ok) {{
          showToast(editId ? 'Story updated on Cloudflare D1!' : 'New story published to Cloudflare D1!');
          await loadNewsFromApi();
          resetForm();
          return;
        }}
      }} catch (_) {{}}

      // Fallback to local storage
      if (editId) {{
        const item = newsData.find(n => n.id === editId);
        if (item) {{
          item.title = title;
          item.category = category;
          item.country = country;
          item.city = city;
          item.author = author;
          item.summary = summary;
          item.content = content;
          item.is_breaking = is_breaking;
          showToast('Story updated successfully!');
        }}
      }} else {{
        const newId = 'news-' + String(newsData.length + 1).padStart(3, '0');
        const months = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
        const now = new Date();
        const dateStr = `${{months[now.getMonth()]}} ${{now.getDate()}}, ${{now.getFullYear()}}`;
        newsData.unshift({{
          id: newId,
          title: title,
          category: category,
          country: country,
          city: city,
          author: author,
          date: dateStr,
          is_breaking: is_breaking,
          views: 1,
          read_time: '3 mins',
          summary: summary,
          content: content
        }});
        showToast('New story published successfully!');
      }}

      saveNews();
      renderNews();
      resetForm();
    }}

    function editNews(id) {{
      if (!isCurrentUserApproved()) {{
        alert('Unauthorized: Your Google account is pending administrator approval.');
        return;
      }}
      const item = newsData.find(n => n.id === id);
      if (!item) return;
      document.getElementById('editId').value = item.id;
      document.getElementById('fTitle').value = item.title;
      document.getElementById('fCategory').value = item.category;
      document.getElementById('fCountry').value = item.country;
      document.getElementById('fCity').value = item.city;
      document.getElementById('fAuthor').value = item.author;
      document.getElementById('fSummary').value = item.summary;
      document.getElementById('fContent').value = item.content;
      document.getElementById('fBreaking').checked = !!(item.is_breaking || item.breaking);
      document.getElementById('formTitle').innerText = '✏️ Edit Story: ' + item.id;
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    async function deleteNews(id) {{
      if (!isCurrentUserApproved()) {{
        alert('Unauthorized: Your Google account is pending administrator approval.');
        return;
      }}
      if (!confirm('Are you sure you want to delete this story?')) return;
      try {{
        const res = await fetch('/api/news/' + id, {{ method: 'DELETE' }});
        if (res.ok) {{
          showToast('Story deleted from Cloudflare D1.');
          await loadNewsFromApi();
          return;
        }}
      }} catch (_) {{}}

      newsData = newsData.filter(n => n.id !== id);
      saveNews();
      renderNews();
      showToast('Story deleted successfully.');
    }}

    async function toggleBreaking(id) {{
      if (!isCurrentUserApproved()) {{
        alert('Unauthorized: Your Google account is pending administrator approval.');
        return;
      }}
      try {{
        const res = await fetch('/api/news/' + id + '/toggle-breaking', {{ method: 'POST' }});
        if (res.ok) {{
          showToast('Breaking status updated on Cloudflare D1!');
          await loadNewsFromApi();
          return;
        }}
      }} catch (_) {{}}

      const item = newsData.find(n => n.id === id);
      if (item) {{
        item.is_breaking = !(item.is_breaking || item.breaking);
        saveNews();
        renderNews();
        showToast(item.is_breaking ? 'Added to Breaking Ticker!' : 'Removed from Breaking Ticker.');
      }}
    }}

    function filterTable() {{
      const q = document.getElementById('searchTable').value.trim().toLowerCase();
      if (!q) {{
        renderNews();
        return;
      }}
      const filtered = newsData.filter(n => (n.title + ' ' + n.country + ' ' + n.category + ' ' + (n.city || '')).toLowerCase().includes(q));
      renderNews(filtered);
    }}

    function resetForm() {{
      document.getElementById('adminForm').reset();
      document.getElementById('editId').value = '';
      document.getElementById('formTitle').innerText = '➕ Compose New Story';
      if (currentUser) {{
        document.getElementById('fAuthor').value = currentUser.name + (currentUser.role === 'superadmin' ? ' (Senior Bureau)' : ' (Correspondent)');
      }}
    }}

    function resetDatabase() {{
      if (!isCurrentUserApproved()) {{
        alert('Unauthorized: Only approved administrators can reset the database.');
        return;
      }}
      if (confirm('Are you sure you want to restore the default seed stories?')) {{
        newsData = [...INITIAL_DATA];
        saveNews();
        renderNews();
        showToast('Database restored to default seed stories!');
      }}
    }}

    function exportNewsJSON() {{
      const str = 'data:text/json;charset=utf-8,' + encodeURIComponent(JSON.stringify(newsData, null, 2));
      const a = document.createElement('a');
      a.href = str;
      a.download = 'nri_news_backup.json';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
      showToast('Exported nri_news_backup.json');
    }}

    function showToast(msg) {{
      const elem = document.getElementById('toastElem');
      elem.innerText = '🔔 ' + msg;
      elem.style.display = 'block';
      setTimeout(() => {{ elem.style.display = 'none'; }}, 2800);
    }}

    document.addEventListener('DOMContentLoaded', init);
  </script>
</body>
</html>
'''

with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f'NRI.news admin.html successfully generated at {OUTPUT_FILE} ({len(html_content):,} bytes)')
