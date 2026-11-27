# -*- coding: utf-8 -*-
"""
Generates an executive-grade 2-page PDF overview for NRI.news via Headless Chrome.
"""

import os
import subprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
HTML_PATH = os.path.join(BASE_DIR, "nri_news_overview.html")
PDF_PATH = os.path.join(BASE_DIR, "NRI_News_Project_Overview.pdf")

html_content = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>NRI.news - Project Architecture & Production Roadmap</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Cinzel:wght@700;800&display=swap" rel="stylesheet">
  <style>
    @page {
      size: A4 portrait;
      margin: 12mm 14mm 12mm 14mm;
    }

    * {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    body {
      font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      color: #0f172a;
      background: #ffffff;
      line-height: 1.45;
      font-size: 9pt;
      -webkit-print-color-adjust: exact !important;
      print-color-adjust: exact !important;
    }

    .page {
      page-break-after: always;
      height: 100%;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .page:last-child {
      page-break-after: avoid;
    }

    /* TIRANGA STRIP ACCENT */
    .tiranga-strip {
      height: 4.5px;
      background: linear-gradient(90deg, #FF671F 0%, #FF671F 33.3%, #ffffff 33.3%, #ffffff 66.6%, #046A38 66.6%, #046A38 100%);
      width: 100%;
      margin-bottom: 12px;
      border-radius: 2px;
      border: 0.5px solid #e2e8f0;
    }

    /* HEADER */
    .header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding-bottom: 10px;
      border-bottom: 2px solid #e2e8f0;
      margin-bottom: 14px;
    }

    .brand-block {
      display: flex;
      align-items: center;
      gap: 12px;
    }

    .brand-logo {
      width: 44px;
      height: 44px;
      border-radius: 10px;
      background: #07152B;
      display: flex;
      align-items: center;
      justify-content: center;
      color: #FF671F;
      font-weight: 800;
      font-size: 16pt;
      border: 2px solid #FF671F;
      box-shadow: 0 2px 6px rgba(7, 21, 43, 0.15);
    }

    .brand-title h1 {
      font-size: 18pt;
      font-weight: 800;
      color: #07152B;
      letter-spacing: -0.5px;
      line-height: 1.1;
    }

    .brand-title h1 span {
      color: #FF671F;
    }

    .brand-title p {
      font-size: 7.5pt;
      color: #64748b;
      font-weight: 700;
      letter-spacing: 1px;
      text-transform: uppercase;
    }

    .doc-meta {
      text-align: right;
    }

    .doc-meta .badge {
      display: inline-block;
      background: #07152B;
      color: #ffffff;
      padding: 3px 9px;
      border-radius: 6px;
      font-size: 7.5pt;
      font-weight: 700;
      letter-spacing: 0.5px;
      margin-bottom: 3px;
    }

    .doc-meta p {
      font-size: 7.5pt;
      color: #64748b;
    }

    /* HIGHLIGHT BANNER */
    .hero-banner {
      background: linear-gradient(135deg, #07152B 0%, #0d2346 100%);
      color: #ffffff;
      padding: 12px 16px;
      border-radius: 8px;
      margin-bottom: 14px;
      border-left: 5px solid #FF671F;
    }

    .hero-banner h2 {
      font-size: 12pt;
      font-weight: 800;
      margin-bottom: 3px;
      color: #ffffff;
    }

    .hero-banner p {
      font-size: 8.5pt;
      color: #cbd5e1;
      line-height: 1.35;
    }

    /* METRIC CARDS GRID */
    .metrics-grid {
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 10px;
      margin-bottom: 14px;
    }

    .metric-card {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 9px 8px;
      text-align: center;
      border-top: 3px solid #07152B;
    }

    .metric-card.accent-saffron { border-top-color: #FF671F; }
    .metric-card.accent-green { border-top-color: #046A38; }
    .metric-card.accent-blue { border-top-color: #2563eb; }
    .metric-card.accent-red { border-top-color: #dc2626; }

    .metric-val {
      font-size: 14.5pt;
      font-weight: 800;
      color: #07152B;
      line-height: 1.1;
      margin-bottom: 2px;
    }

    .metric-label {
      font-size: 6.8pt;
      color: #64748b;
      font-weight: 600;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    /* SECTION TITLES */
    .section-title {
      font-size: 10.5pt;
      font-weight: 800;
      color: #07152B;
      margin-bottom: 8px;
      padding-bottom: 3px;
      border-bottom: 1.5px solid #e2e8f0;
      display: flex;
      align-items: center;
      justify-content: space-between;
    }

    .section-title span.tag {
      font-size: 7pt;
      background: #eff6ff;
      color: #1d4ed8;
      padding: 2px 7px;
      border-radius: 4px;
      font-weight: 700;
    }

    /* PAGE EXPERIENCES GRID */
    .experiences-grid {
      display: grid;
      grid-template-columns: 1fr 1fr 1fr;
      gap: 10px;
      margin-bottom: 10px;
    }

    .exp-card {
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      padding: 10px 12px;
      box-shadow: 0 1px 3px rgba(0,0,0,0.03);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }

    .exp-header {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 6px;
    }

    .exp-title {
      font-size: 9pt;
      font-weight: 700;
      color: #07152B;
    }

    .exp-file {
      font-family: monospace;
      font-size: 7pt;
      background: #f1f5f9;
      color: #475569;
      padding: 2px 5px;
      border-radius: 4px;
      font-weight: 600;
    }

    .exp-features {
      list-style: none;
      margin-bottom: 8px;
    }

    .exp-features li {
      font-size: 7.8pt;
      color: #334155;
      margin-bottom: 4px;
      position: relative;
      padding-left: 12px;
      line-height: 1.3;
    }

    .exp-features li::before {
      content: "•";
      color: #FF671F;
      font-size: 11pt;
      position: absolute;
      left: 0;
      top: -2px;
    }

    .exp-badge {
      font-size: 7pt;
      padding: 3px 6px;
      border-radius: 4px;
      text-align: center;
      font-weight: 700;
    }

    .badge-portal { background: #e0f2fe; color: #0369a1; }
    .badge-reader { background: #fef3c7; color: #b45309; }
    .badge-admin { background: #fce7f3; color: #be185d; }

    /* ARCHITECTURE FLOW */
    .arch-container {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 8px;
      padding: 10px 14px;
      margin-bottom: 12px;
    }

    .flow-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 6px;
    }

    .flow-box {
      flex: 1;
      background: #ffffff;
      border: 1px solid #cbd5e1;
      border-radius: 6px;
      padding: 7px 8px;
      text-align: center;
      box-shadow: 0 1px 2px rgba(0,0,0,0.02);
    }

    .flow-box h4 {
      font-size: 7.8pt;
      font-weight: 700;
      color: #07152B;
      margin-bottom: 2px;
    }

    .flow-box p {
      font-size: 6.8pt;
      color: #64748b;
      line-height: 1.25;
    }

    .flow-arrow {
      color: #94a3b8;
      font-weight: bold;
      font-size: 10pt;
    }

    /* ROADMAP TABLE */
    .roadmap-table {
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 12px;
      font-size: 7.8pt;
    }

    .roadmap-table th {
      background: #07152B;
      color: #ffffff;
      text-align: left;
      padding: 6px 9px;
      font-weight: 700;
      font-size: 7.2pt;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }

    .roadmap-table td {
      padding: 6px 9px;
      border-bottom: 1px solid #e2e8f0;
      vertical-align: top;
      color: #334155;
      line-height: 1.35;
    }

    .roadmap-table tr:nth-child(even) td {
      background: #f8fafc;
    }

    .status-badge {
      display: inline-block;
      padding: 2px 6px;
      border-radius: 4px;
      font-size: 6.5pt;
      font-weight: 800;
      text-transform: uppercase;
      letter-spacing: 0.3px;
    }

    .status-complete { background: #dcfce7; color: #15803d; }
    .status-ready { background: #e0e7ff; color: #3730a3; }
    .status-next { background: #fef9c3; color: #854d0e; }
    .status-planned { background: #f1f5f9; color: #475569; }

    /* DATA ASSETS BOX */
    .data-summary-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 10px;
      margin-bottom: 12px;
    }

    .data-box {
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 8px 10px;
    }

    .data-box h5 {
      font-size: 8pt;
      font-weight: 700;
      color: #07152B;
      margin-bottom: 4px;
      display: flex;
      align-items: center;
      gap: 5px;
    }

    .data-box p {
      font-size: 7.2pt;
      color: #475569;
      line-height: 1.3;
    }

    /* COMMAND CALLOUT */
    .command-box {
      background: #0f172a;
      color: #f8fafc;
      padding: 9px 12px;
      border-radius: 6px;
      font-family: monospace;
      font-size: 7.8pt;
      margin-bottom: 8px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }

    .command-box .cmd {
      color: #38bdf8;
    }

    .command-box .desc {
      color: #94a3b8;
      font-size: 6.8pt;
    }

    /* FOOTER */
    .doc-footer {
      border-top: 1px solid #e2e8f0;
      padding-top: 6px;
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 7pt;
      color: #94a3b8;
    }
  </style>
</head>
<body>

  <!-- ==================== PAGE 1 ==================== -->
  <div class="page">
    <div>
      <!-- TIRANGA STRIP ACCENT -->
      <div class="tiranga-strip"></div>

      <!-- HEADER -->
      <header class="header">
        <div class="brand-block">
          <div class="brand-logo">🇮🇳</div>
          <div class="brand-title">
            <h1>NRI<span>.news</span></h1>
            <p>The Official Global Indian Diaspora Platform &amp; News Network</p>
          </div>
        </div>
        <div class="doc-meta">
          <span class="badge">EXECUTIVE OVERVIEW SPECIFICATION</span>
          <p>Prepared for: Saniya / Advisory Board</p>
          <p>Target Deployment: Cloudflare Edge &amp; Workers</p>
        </div>
      </header>

      <!-- HERO BANNER -->
      <div class="hero-banner">
        <h2>Empowering 32+ Million Overseas Indians Across 195+ Countries</h2>
        <p>A unified digital ecosystem integrating real-time diaspora journalism, 180 Indian diplomatic establishments, 137+ verified community associations, 24x7 MEA MADAD emergency consular assistance, and an editorial newsroom suite.</p>
      </div>

      <!-- 5 KEY METRIC COUNTERS -->
      <div class="metrics-grid">
        <div class="metric-card accent-saffron">
          <div class="metric-val">32M+</div>
          <div class="metric-label">Global Diaspora</div>
        </div>
        <div class="metric-card">
          <div class="metric-val">195+</div>
          <div class="metric-label">Countries Covered</div>
        </div>
        <div class="metric-card accent-green">
          <div class="metric-val">180</div>
          <div class="metric-label">Indian Missions</div>
        </div>
        <div class="metric-card accent-blue">
          <div class="metric-val">137+</div>
          <div class="metric-label">Verified Assocs</div>
        </div>
        <div class="metric-card accent-red">
          <div class="metric-val">68</div>
          <div class="metric-label">Diaspora Stories</div>
        </div>
      </div>

      <!-- 3 CORE EXPERIENCES -->
      <h3 class="section-title">
        <span>The Three Core Frontend Experiences</span>
        <span class="tag">Fully Interactive Web Suite</span>
      </h3>
      
      <div class="experiences-grid">
        <!-- EXPERIENCE 1 -->
        <div class="exp-card">
          <div>
            <div class="exp-header">
              <div class="exp-title">1. Diaspora Portal</div>
              <div class="exp-file">index.html</div>
            </div>
            <ul class="exp-features">
              <li><strong>Sticky Emergency Bar:</strong> 24x7 MEA MADAD &amp; ICWF global helpline routing.</li>
              <li><strong>Breaking Ticker:</strong> Autoplay carousel for urgent diaspora developments.</li>
              <li><strong>News Desk:</strong> Category pills, 1 lead story, 3 spotlight, and 16+ story grid.</li>
              <li><strong>Associations Deck:</strong> 137 verified groups in Multi-Column, Grid &amp; Table views.</li>
              <li><strong>Diplomatic Missions:</strong> 180 Resident Missions &amp; Honorary Consuls.</li>
              <li><strong>PBD Showcase:</strong> Pravasi Bharatiya Divas history and fellowship hub.</li>
            </ul>
          </div>
          <div class="exp-badge badge-portal">Public Visitor Gateway</div>
        </div>

        <!-- EXPERIENCE 2 -->
        <div class="exp-card">
          <div>
            <div class="exp-header">
              <div class="exp-title">2. Article Reader</div>
              <div class="exp-file">article.html</div>
            </div>
            <ul class="exp-features">
              <li><strong>Editorial Masthead:</strong> Headline, date, bureau, category &amp; reading time.</li>
              <li><strong>Social Distribution:</strong> Instant WhatsApp API, X, FB, LinkedIn &amp; Telegram.</li>
              <li><strong>Print &amp; PDF Suite:</strong> Automated paper styling and vector PDF generation.</li>
              <li><strong>Canvas Image Export:</strong> Dynamic HTML5 Canvas renders PNG news cards.</li>
              <li><strong>Dynamic Routing:</strong> Supports ?id=news-xxx with fallback to latest story.</li>
              <li><strong>Related Stories:</strong> Intelligent sidebar surfacing relevant diaspora topics.</li>
            </ul>
          </div>
          <div class="exp-badge badge-reader">Reader &amp; Viral Distribution</div>
        </div>

        <!-- EXPERIENCE 3 -->
        <div class="exp-card">
          <div>
            <div class="exp-header">
              <div class="exp-title">3. CMS Newsroom</div>
              <div class="exp-file">admin.html</div>
            </div>
            <ul class="exp-features">
              <li><strong>Live Dashboard:</strong> Metrics for total news, breaking news &amp; editor accounts.</li>
              <li><strong>Story Composer:</strong> Clean form for headline, category, country &amp; full text.</li>
              <li><strong>Breaking Toggles:</strong> One-click pinning of stories to the homepage ticker.</li>
              <li><strong>Role Management:</strong> Super Admin vs Approved / Pending Correspondents.</li>
              <li><strong>Approvals Modal:</strong> Approve or suspend registered journalists with audit trail.</li>
              <li><strong>Data Backup:</strong> Instant JSON dump (nri_news_backup.json) &amp; seed reset.</li>
            </ul>
          </div>
          <div class="exp-badge badge-admin">Editorial &amp; Correspondent Suite</div>
        </div>
      </div>
    </div>

    <!-- PAGE 1 FOOTER -->
    <footer class="doc-footer">
      <div>NRI.news Executive Brief • Page 1 of 2</div>
      <div>Confidential &amp; Proprietary • NRI.news Editorial Bureau</div>
    </footer>
  </div>


  <!-- ==================== PAGE 2 ==================== -->
  <div class="page">
    <div>
      <!-- TIRANGA STRIP ACCENT -->
      <div class="tiranga-strip"></div>

      <!-- HEADER 2 -->
      <header class="header" style="margin-bottom: 12px;">
        <div class="brand-block">
          <div class="brand-logo" style="width:36px; height:36px; font-size:13pt;">🇮🇳</div>
          <div class="brand-title">
            <h1 style="font-size:15pt;">NRI<span>.news</span></h1>
            <p>Production Architecture &amp; Cloudflare Edge Roadmap</p>
          </div>
        </div>
        <div class="doc-meta">
          <span class="badge" style="background:#046A38;">CLOUDFLARE PRODUCTION SPEC</span>
          <p>Technical Implementation Plan</p>
        </div>
      </header>

      <!-- ARCHITECTURE FLOW -->
      <h3 class="section-title">
        <span>System Architecture &amp; Edge Delivery Flow</span>
        <span class="tag">Cloudflare Workers Static Assets</span>
      </h3>
      <div class="arch-container">
        <div class="flow-row">
          <div class="flow-box">
            <h4>1. Data Layer</h4>
            <p>Canonical JSON in <span style="font-family:monospace;">data/</span><br>(news, embassies, assocs)</p>
          </div>
          <div class="flow-arrow">➔</div>
          <div class="flow-box">
            <h4>2. Python Compilers</h4>
            <p><span style="font-family:monospace;">build_nri_*.py</span> &amp;<br><span style="font-family:monospace;">build.py</span> orchestrator</p>
          </div>
          <div class="flow-arrow">➔</div>
          <div class="flow-box">
            <h4>3. Compiled Assets</h4>
            <p>Pure HTML5, CSS3,<br>Vanilla ES6 &amp; Canvas</p>
          </div>
          <div class="flow-arrow">➔</div>
          <div class="flow-box" style="border-color:#FF671F; background:#fff7ed;">
            <h4>4. Cloudflare Edge</h4>
            <p>Worker Static Assets<br>330+ Global PoPs</p>
          </div>
          <div class="flow-arrow">➔</div>
          <div class="flow-box" style="border-color:#046A38; background:#f0fdf4;">
            <h4>5. End User</h4>
            <p>Instant mobile &amp; desktop<br>&lt;50ms load worldwide</p>
          </div>
        </div>
      </div>

      <!-- ROADMAP TABLE -->
      <h3 class="section-title">
        <span>Phased Implementation &amp; Production Roadmap</span>
        <span class="tag">5 Strategic Phases</span>
      </h3>
      <table class="roadmap-table">
        <thead>
          <tr>
            <th style="width: 14%;">Phase</th>
            <th style="width: 32%;">Objectives &amp; Deliverables</th>
            <th style="width: 38%;">Key Technical Components</th>
            <th style="width: 16%;">Current Status</th>
          </tr>
        </thead>
        <tbody>
          <tr>
            <td><strong>Phase 1</strong></td>
            <td>Project Preparation, Path Portability &amp; Baseline Verification</td>
            <td>Cross-platform Python paths, <span style="font-family:monospace;">build.py</span> runner, pristine Git repository baseline &amp; character-perfect diff checks.</td>
            <td><span class="status-badge status-complete">✓ Completed</span></td>
          </tr>
          <tr>
            <td><strong>Phase 2</strong></td>
            <td>Frontend Access &amp; Cloudflare Worker Gateway</td>
            <td><span style="font-family:monospace;">wrangler.jsonc</span> Static Assets configuration, <span style="font-family:monospace;">src/index.js</span> edge router, npm scripts.</td>
            <td><span class="status-badge status-complete">✓ Completed</span></td>
          </tr>
          <tr>
            <td><strong>Phase 3</strong></td>
            <td>Centralized Cloudflare D1 Edge Database</td>
            <td>D1 SQLite tables for news, embassies, associations, users &amp; sessions. Idempotent migration seed script from canonical JSON.</td>
            <td><span class="status-badge status-ready">Ready to Execute</span></td>
          </tr>
          <tr>
            <td><strong>Phase 4</strong></td>
            <td>Server-Side Auth &amp; Role-Based Security</td>
            <td>Secure password hashing, HttpOnly session cookies, Super Admin approvals API, CSRF protection.</td>
            <td><span class="status-badge status-next">Planned Next</span></td>
          </tr>
          <tr>
            <td><strong>Phase 5</strong></td>
            <td>Custom Domain &amp; Production Launch</td>
            <td>DNS mapping to <span style="font-family:monospace;">nri.news</span>, Cloudflare DDoS, WAF, Brotli compression, SSL certificates.</td>
            <td><span class="status-badge status-planned">Upcoming</span></td>
          </tr>
        </tbody>
      </table>

      <!-- DATA ASSETS SUMMARY -->
      <div class="data-summary-grid">
        <div class="data-box">
          <h5>📁 Canonical Datasets Preserved</h5>
          <p>• <strong>data/news.json:</strong> 68 stories across diplomacy, immigration, tech &amp; culture.<br>
          • <strong>data/embassies.json:</strong> 180 Indian missions &amp; consulates worldwide.<br>
          • <strong>data/associations.json:</strong> 137 verified diaspora organizations.</p>
        </div>
        <div class="data-box">
          <h5>🛡️ Zero-Risk Deployment Guarantee</h5>
          <p>• Staging target: <span style="font-family:monospace;">nri-news-staging</span> (isolated from live DNS).<br>
          • Clean local Git version control tracking all changes.<br>
          • Backups directory preserving pre-Phase-1 original HTML files.</p>
        </div>
      </div>

      <!-- IMMEDIATE COMMANDS CALLOUT -->
      <h3 class="section-title">Developer Commands &amp; Instant Preview</h3>
      <div class="command-box">
        <div>
          <span class="cmd">npm run preview</span> &nbsp;|&nbsp;
          <span class="cmd">python build.py --verify</span> &nbsp;|&nbsp;
          <span class="cmd">npm run deploy:preview</span>
        </div>
        <div class="desc">Local Port: 8080 &nbsp;•&nbsp; Target: nri-news-staging</div>
      </div>
    </div>

    <!-- PAGE 2 FOOTER -->
    <footer class="doc-footer">
      <div>NRI.news Executive Brief • Page 2 of 2</div>
      <div>Generated on November 27, 2026 • NRI.news Editorial Bureau</div>
    </footer>
  </div>

</body>
</html>
"""

# Write HTML
with open(HTML_PATH, "w", encoding="utf-8") as f:
    f.write(html_content)

print(f"✅ Refined 2-page HTML overview generated: {HTML_PATH}")

# Render PDF via Chrome Headless
chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
cmd = [
    chrome_path,
    "--headless=new",
    "--disable-gpu",
    "--no-pdf-header-footer",
    f"--print-to-pdf={PDF_PATH}",
    HTML_PATH
]

print("⏳ Rendering 2-page executive PDF via Chrome headless...")
res = subprocess.run(cmd, capture_output=True, text=True)

if os.path.exists(PDF_PATH) and os.path.getsize(PDF_PATH) > 0:
    print(f"🎉 SUCCESS: Pixel-perfect PDF created at: {PDF_PATH} ({os.path.getsize(PDF_PATH):,} bytes)")
else:
    print(f"❌ Failed to generate PDF: {res.stderr or res.stdout}")
