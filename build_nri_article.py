# -*- coding: utf-8 -*-
"""
Generates dedicated article.html for NRI.news
Features:
- Separate URL support: article.html?id=news-xxx
- Top Centered Masthead: NRI.news, Tagline, Date, Location, Category, Bureau Reporter
- Full Article Content & Headline
- Social Media Share Buttons (WhatsApp, X, Facebook, LinkedIn, Telegram, Email, Copy Link)
- Complete Print, PDF, and PNG Image Export (HTML5 Canvas rendering the entire article)
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NEWS_FILE = os.path.join(BASE_DIR, 'data', 'news.json')
ARTICLE_HTML = os.environ.get('OUTPUT_ARTICLE_HTML', os.path.join(BASE_DIR, 'article.html'))

with open(NEWS_FILE, 'r', encoding='utf-8') as f:
    news_items = json.load(f)

news_json_str = json.dumps(news_items, ensure_ascii=False)

html_content = f'''<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title id="pageTitle">Article Details | NRI.news</title>
  <link rel="icon" type="image/png" href="assets/logo.png">

  <!-- Google Fonts: Plus Jakarta Sans for clean modern headlines/UI + Merriweather for authoritative body text -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&family=Inter:wght@400;500;600;700;800&family=Merriweather:ital,wght@0,300;0,400;0,700;0,900;1,300;1,400;1,700&display=swap" rel="stylesheet">

  <style>
    :root {{
      --primary: #07152B;
      --saffron: #FF671F;
      --saffron-dark: #e0530e;
      --navy-dark: #050E1F;
      --navy-light: #0d2242;
      --green: #046A38;
      --text-main: #0f172a;
      --text-muted: #64748b;
      --bg-page: #f8fafc;
      --bg-card: #ffffff;
      --border-color: #e2e8f0;
      
      /* Typography System: Clean Sans-Serif for Headlines & UI, Authoritative Serif for Body Text */
      --font-sans: 'Plus Jakarta Sans', 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-display: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
      --font-serif: 'Merriweather', Georgia, serif;
      --font-body: 'Merriweather', Georgia, serif;
    }}

    * {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    body {{
      font-family: var(--font-sans);
      background: var(--bg-page);
      color: var(--text-main);
      line-height: 1.7;
    }}

    /* TOP SCROLL PROGRESS BAR */
    .scroll-progress-bar {{
      position: fixed;
      top: 0;
      left: 0;
      height: 3.5px;
      width: 100%;
      background: linear-gradient(90deg, #FF671F 0%, #06038D 50%, #046A38 100%);
      transform-origin: 0 50%;
      transform: scaleX(0);
      z-index: 99999;
      pointer-events: none;
      transition: transform 0.08s linear;
    }}
    @media (prefers-reduced-motion: no-preference) {{
      @supports (animation-timeline: scroll()) {{
        @keyframes grow-scroll-progress {{
          from {{ transform: scaleX(0); }}
          to {{ transform: scaleX(1); }}
        }}
        .scroll-progress-bar {{
          animation: grow-scroll-progress auto linear;
          animation-timeline: scroll();
        }}
      }}
    }}

    /* NEXT STORY FLOATING SNEAK-PEEK PILL */
    .next-story-pill {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #07152B;
      color: #ffffff;
      padding: 10px 18px;
      border-radius: 9999px;
      box-shadow: 0 8px 24px rgba(7, 21, 43, 0.28), 0 0 0 2px rgba(255, 103, 31, 0.45);
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      cursor: pointer;
      z-index: 990;
      transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
      backdrop-filter: blur(8px);
      user-select: none;
    }}
    .next-story-pill:hover {{
      transform: translateY(-3px) scale(1.03);
      box-shadow: 0 12px 30px rgba(7, 21, 43, 0.4), 0 0 0 2px var(--saffron);
      background: #0A1C38;
      color: #ffffff;
    }}
    .next-story-pulse-dot {{
      width: 8px;
      height: 8px;
      border-radius: 50%;
      background: #FF671F;
      animation: nextPulse 2s infinite;
      flex-shrink: 0;
    }}
    @keyframes nextPulse {{
      0% {{ box-shadow: 0 0 0 0 rgba(255, 103, 31, 0.7); }}
      70% {{ box-shadow: 0 0 0 8px rgba(255, 103, 31, 0); }}
      100% {{ box-shadow: 0 0 0 0 rgba(255, 103, 31, 0); }}
    }}
    .next-story-info {{
      display: flex;
      flex-direction: column;
      line-height: 1.2;
    }}
    .next-story-label {{
      font-size: 0.65rem;
      font-weight: 800;
      letter-spacing: 0.8px;
      color: #FF8B47;
      text-transform: uppercase;
      font-family: var(--font-sans);
    }}
    .next-story-title {{
      font-size: 0.85rem;
      font-weight: 700;
      color: #ffffff;
      max-width: 260px;
      overflow: hidden;
      text-overflow: ellipsis;
      white-space: nowrap;
      font-family: var(--font-sans);
    }}

    /* TOP EMERGENCY & PORTAL TICKER */
    .top-emergency-bar {{
      background: linear-gradient(90deg, #991b1b 0%, #dc2626 50%, #991b1b 100%);
      color: #fff;
      font-size: 0.85rem;
      padding: 6px 16px;
      font-weight: 600;
      display: flex;
      justify-content: space-between;
      align-items: center;
      position: sticky;
      top: 0;
      z-index: 1000;
    }}
    .top-emergency-bar a {{
      color: #fff;
      text-decoration: underline;
      margin-left: 8px;
    }}

    /* MAIN SITE HEADER */
    .site-header {{
      background: #ffffff;
      border-bottom: 2px solid var(--border-color);
      position: sticky;
      top: 33px;
      z-index: 999;
      box-shadow: 0 4px 12px rgba(0,0,0,0.04);
    }}
    .header-container {{
      max-width: 1280px;
      margin: 0 auto;
      padding: 12px 24px;
      display: flex;
      justify-content: space-between;
      align-items: center;
    }}
    .brand-link {{
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: inherit;
      transition: transform 0.2s ease;
    }}
    .brand-link:hover {{
      transform: translateY(-1px);
    }}
    .brand-emblem-badge {{
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.3s ease;
    }}
    .brand-link:hover .brand-emblem-badge {{
      transform: scale(1.08) rotate(3deg);
    }}
    .brand-title-box h1 {{
      font-family: var(--font-display);
      font-size: 1.85rem;
      font-weight: 900;
      color: var(--primary);
      line-height: 1;
      letter-spacing: -0.5px;
    }}
    .brand-title-box h1 span {{
      color: var(--saffron);
      text-shadow: 0 0 16px rgba(255, 103, 31, 0.4);
    }}
    .brand-title-box p {{
      font-size: 0.72rem;
      color: var(--text-muted);
      font-weight: 800;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      margin-top: 2px;
    }}

    .header-nav-btn {{
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 8px 16px;
      border-radius: 8px;
      text-decoration: none;
      font-weight: 700;
      font-size: 0.9rem;
      transition: all 0.2s ease;
    }}
    .btn-home {{
      background: #eff6ff;
      color: #1d4ed8;
      border: 1px solid #bfdbfe;
    }}
    .btn-home:hover {{
      background: #dbeafe;
    }}
    .btn-admin {{
      background: #f1f5f9;
      color: var(--primary);
      border: 1px solid #cbd5e1;
    }}
    .btn-admin:hover {{
      background: #e2e8f0;
    }}

    /* BREADCRUMB */
    .breadcrumb-bar {{
      max-width: 900px;
      margin: 18px auto 0 auto;
      padding: 0 16px;
      font-size: 0.88rem;
      color: var(--text-muted);
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }}
    .breadcrumb-bar a {{
      color: var(--primary);
      text-decoration: none;
      font-weight: 600;
    }}
    .breadcrumb-bar a:hover {{
      text-decoration: underline;
    }}

    /* MAIN CONTAINER */
    .container {{
      max-width: 900px;
      margin: 20px auto 60px auto;
      padding: 0 16px;
    }}

    /* ARTICLE MAIN CARD */
    .article-main-card {{
      background: var(--bg-card);
      border: 1px solid var(--border-color);
      border-radius: 16px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.06);
      padding: 36px 40px;
      position: relative;
    }}

    /* TOP CENTERED MASTHEAD */
    .article-top-masthead {{
      text-align: center;
      border-bottom: 2px solid #e2e8f0;
      padding-bottom: 18px;
      margin-bottom: 26px;
      background: linear-gradient(180deg, #f8fafc 0%, #ffffff 100%);
      border-radius: 12px 12px 0 0;
      padding-top: 14px;
    }}
    .masthead-logo-title {{
      font-family: var(--font-display);
      font-size: 2.3rem;
      font-weight: 900;
      color: var(--primary);
      letter-spacing: 0.8px;
      margin-bottom: 4px;
      line-height: 1.1;
    }}
    .masthead-logo-title span {{
      color: var(--saffron);
    }}
    .masthead-tagline {{
      font-size: 0.95rem;
      color: #475569;
      font-weight: 700;
      margin-bottom: 10px;
      letter-spacing: 0.3px;
    }}
    .masthead-meta-bar {{
      display: inline-flex;
      align-items: center;
      gap: 16px;
      background: #f1f5f9;
      padding: 6px 18px;
      border-radius: 999px;
      font-size: 0.85rem;
      color: #334155;
      font-weight: 600;
      border: 1px solid #e2e8f0;
      flex-wrap: wrap;
      justify-content: center;
    }}
    .masthead-meta-bar span.pill {{
      background: #fff;
      padding: 2px 10px;
      border-radius: 20px;
      font-weight: 700;
      color: var(--saffron);
      border: 1px solid #fed7aa;
    }}

    /* HEADLINE: CLEAN MODERN SANS-SERIF */
    .article-headline {{
      font-family: var(--font-sans);
      font-size: 2.3rem;
      font-weight: 800;
      line-height: 1.28;
      letter-spacing: -0.02em;
      color: var(--primary);
      margin-bottom: 18px;
    }}

    /* BYLINE & META */
    .article-byline-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      padding-bottom: 20px;
      margin-bottom: 24px;
      border-bottom: 1px solid var(--border-color);
      flex-wrap: wrap;
      font-family: var(--font-sans);
    }}
    .byline-left {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      font-size: 0.92rem;
      color: var(--text-muted);
    }}
    .byline-left strong {{
      color: var(--text-main);
    }}
    .badge-breaking {{
      background: #dc2626;
      color: #fff;
      font-size: 0.78rem;
      padding: 3px 10px;
      border-radius: 6px;
      font-weight: 700;
      display: inline-flex;
      align-items: center;
      gap: 4px;
    }}

    /* ARTICLE SUMMARY LEAD BOX: AUTHORITATIVE SERIF */
    .article-summary-box {{
      background: #fff8f0;
      border-left: 5px solid var(--saffron);
      padding: 20px 26px;
      border-radius: 0 10px 10px 0;
      margin-bottom: 30px;
      font-family: var(--font-serif);
      font-size: 1.18rem;
      line-height: 1.78;
      color: #1f2937;
      font-weight: 500;
      font-style: italic;
    }}

    /* ARTICLE BODY: AUTHORITATIVE SERIF */
    .article-body-content {{
      font-family: var(--font-serif);
      font-size: 1.12rem;
      line-height: 1.88;
      color: #1e293b;
      margin-bottom: 36px;
    }}
    .article-body-content p {{
      margin-bottom: 22px;
      text-align: left;
    }}
    .article-body-content p:last-child {{
      margin-bottom: 0;
    }}

    /* ACTIONS BOX (SOCIAL SHARE & DOWNLOAD) */
    .article-actions-box {{
      background: #f8fafc;
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 24px;
      margin-top: 36px;
      box-shadow: 0 2px 6px rgba(0,0,0,0.03);
    }}
    .actions-box-title {{
      font-size: 1.05rem;
      font-weight: 800;
      color: var(--primary);
      margin-bottom: 16px;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .social-share-row {{
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
      margin-bottom: 20px;
    }}
    .share-btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 8px 16px;
      border-radius: 8px;
      font-weight: 700;
      font-size: 0.88rem;
      text-decoration: none;
      color: #fff;
      cursor: pointer;
      border: none;
      transition: transform 0.15s ease, opacity 0.15s ease;
    }}
    .share-btn:hover {{
      transform: translateY(-2px);
      opacity: 0.95;
    }}
    .share-whatsapp {{ background: #25D366; }}
    .share-twitter  {{ background: #000000; }}
    .share-facebook {{ background: #1877F2; }}
    .share-linkedin {{ background: #0A66C2; }}
    .share-telegram {{ background: #229ED9; }}
    .share-email    {{ background: #ea4335; }}
    .share-copy     {{ background: #475569; }}

    .download-export-row {{
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
      padding-top: 18px;
      border-top: 1px solid var(--border-color);
    }}
    .action-pill-btn {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 20px;
      border-radius: 10px;
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      transition: all 0.2s ease;
      text-decoration: none;
      border: none;
    }}
    .btn-print {{
      background: #f1f5f9;
      color: #0f172a;
      border: 1px solid #cbd5e1;
    }}
    .btn-print:hover {{
      background: #e2e8f0;
    }}
    .btn-pdf {{
      background: #fee2e2;
      color: #991b1b;
      border: 1px solid #fecaca;
    }}
    .btn-pdf:hover {{
      background: #fca5a5;
      color: #7f1d1d;
    }}
    .btn-image {{
      background: #e0f2fe;
      color: #0369a1;
      border: 1px solid #bae6fd;
    }}
    .btn-image:hover {{
      background: #bae6fd;
      color: #0c4a6e;
    }}

    /* RELATED STORIES */
    .related-stories-section {{
      margin-top: 48px;
    }}
    .related-header {{
      font-family: var(--font-display);
      font-size: 1.4rem;
      font-weight: 800;
      color: var(--primary);
      margin-bottom: 20px;
      padding-bottom: 8px;
      border-bottom: 2px solid var(--saffron);
      display: inline-block;
    }}
    .related-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
      gap: 18px;
    }}
    .related-card {{
      background: #ffffff;
      border: 1px solid var(--border-color);
      border-radius: 12px;
      padding: 18px;
      text-decoration: none;
      color: inherit;
      transition: all 0.2s ease;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
    }}
    .related-card:hover {{
      transform: translateY(-3px);
      box-shadow: 0 8px 20px rgba(0,0,0,0.08);
      border-color: #cbd5e1;
    }}
    .related-card-cat {{
      font-size: 0.78rem;
      font-weight: 700;
      color: var(--saffron);
      margin-bottom: 6px;
    }}
    .related-card-title {{
      font-size: 0.98rem;
      font-weight: 700;
      color: var(--primary);
      line-height: 1.4;
      margin-bottom: 8px;
    }}
    .related-card-meta {{
      font-size: 0.8rem;
      color: var(--text-muted);
    }}

    /* FOOTER */
    .site-footer {{
      background: var(--navy-dark);
      color: #e2e8f0;
      padding: 36px 20px 24px;
      margin-top: 60px;
      border-top: 3px solid var(--saffron);
      text-align: center;
      font-size: 0.9rem;
    }}
    .site-footer p {{
      margin-bottom: 8px;
      color: #94a3b8;
    }}
    .site-footer a {{
      color: #38bdf8;
      text-decoration: none;
    }}

    /* TOAST PILL */
    .toast-pill {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: #07152B;
      color: #fff;
      padding: 12px 24px;
      border-radius: 999px;
      box-shadow: 0 8px 24px rgba(0,0,0,0.25);
      font-weight: 700;
      font-size: 0.92rem;
      display: none;
      z-index: 9999;
      border-left: 4px solid var(--saffron);
    }}

    /* PRINT SPECIFIC STYLES - PRESERVES TOP CENTERED MASTHEAD */
    @media print {{
      body {{
        background: #ffffff !important;
        color: #000000 !important;
      }}
      .top-emergency-bar, .site-header, .breadcrumb-bar, .article-actions-box,
      .related-stories-section, .site-footer, .header-nav-btn, .toast-pill {{
        display: none !important;
      }}
      .container {{
        max-width: 100% !important;
        padding: 0 !important;
        margin: 0 !important;
      }}
      .article-main-card {{
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        margin: 0 !important;
      }}
      .article-top-masthead {{
        display: block !important;
        text-align: center !important;
        border-bottom: 2px solid #000 !important;
        padding-bottom: 14px !important;
        margin-bottom: 20px !important;
      }}
      .masthead-logo-title {{
        font-size: 26pt !important;
        color: #000 !important;
      }}
      .masthead-tagline {{
        font-size: 11pt !important;
        color: #333 !important;
      }}
      .masthead-meta-bar {{
        font-size: 10pt !important;
        color: #333 !important;
      }}
      .article-headline {{
        font-size: 20pt !important;
        color: #000 !important;
        line-height: 1.3 !important;
      }}
      .article-summary-box {{
        background: #f4f4f4 !important;
        border-left: 4px solid #333 !important;
        color: #000 !important;
        font-size: 12pt !important;
      }}
      .article-body-content {{
        font-size: 11pt !important;
        line-height: 1.6 !important;
        color: #111 !important;
      }}
      .article-body-content p {{
        margin-bottom: 14pt !important;
      }}
    }}

    @media (max-width: 768px) {{
      .article-main-card {{
        padding: 24px 18px;
      }}
      .masthead-logo-title {{
        font-size: 1.8rem;
      }}
      .article-headline {{
        font-size: 1.6rem;
      }}
      .download-export-row {{
        flex-direction: column;
        align-items: stretch;
      }}
      .action-pill-btn {{
        justify-content: center;
      }}
    }}
  </style>
</head>
<body>
  <!-- TOP SCROLL PROGRESS BAR -->
  <div id="scrollProgressBar" class="scroll-progress-bar" aria-hidden="true"></div>

  <!-- TOP EMERGENCY BAR -->
  <div class="top-emergency-bar">
    <div>🚨 MEA 24×7 Emergency Helpline: <strong>1800 11 3090</strong> (Toll Free India) | <strong>+91 11 4050 3090</strong> (International)</div>
    <div><a href="index.html#emergency">Emergency Consular Guide ➔</a></div>
  </div>

  <!-- SITE HEADER -->
  <header class="site-header">
    <div class="header-container">
      <a href="index.html" class="brand-link" title="NRI.news | The Official Global Indian Diaspora Platform">
        <div class="brand-emblem-badge">
          <svg width="44" height="44" viewBox="0 0 44 44" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="emblemGradArt" x1="0" y1="0" x2="44" y2="44" gradientUnits="userSpaceOnUse">
                <stop stop-color="#0E2442"/>
                <stop offset="1" stop-color="#07152B"/>
              </linearGradient>
            </defs>
            <circle cx="22" cy="22" r="21" fill="url(#emblemGradArt)" stroke="#FF671F" stroke-width="2"/>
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
        <div class="brand-title-box">
          <h1>NRI<span>.news</span></h1>
          <p>THE GLOBAL INDIAN DIASPORA NETWORK</p>
        </div>
      </a>
      <div style="display: flex; gap: 10px; align-items: center;">
        <a href="index.html" class="header-nav-btn btn-home">🏠 Home</a>
        <a href="index.html#embassies" class="header-nav-btn btn-admin">🏛️ Indian Missions</a>
        <a href="admin.html" class="header-nav-btn btn-admin">⚙️ CMS Admin</a>
      </div>
    </div>
  </header>

  <!-- BREADCRUMB -->
  <div class="breadcrumb-bar">
    <a href="index.html">Home</a>
    <span>›</span>
    <a href="index.html#news">News Desk</a>
    <span>›</span>
    <span id="breadcrumbCategory">Category</span>
    <span>›</span>
    <span id="breadcrumbTitle" style="color: var(--text-main); font-weight: 600;">Title</span>
  </div>

  <!-- MAIN ARTICLE CONTAINER -->
  <main class="container">
    <article class="article-main-card" id="articlePrintArea">

      <!-- TOP CENTERED MASTHEAD -->
      <div class="article-top-masthead">
        <h1 class="masthead-logo-title">NRI<span>.news</span></h1>
        <div class="masthead-tagline">
          The Most Powerful & Trusted Bridge for 32 Million Global Indians Worldwide
        </div>
        <div class="masthead-meta-bar">
          <span>📅 <strong id="mastheadDate">November 16, 2026</strong></span>
          <span>📍 <strong id="mastheadLocation">New Delhi, India</strong></span>
          <span class="pill" id="mastheadCategory">Diplomacy & Governance</span>
          <span>✍️ <strong id="mastheadAuthor">NRI.news Bureau</strong></span>
        </div>
      </div>

      <!-- HEADLINE -->
      <h1 class="article-headline" id="articleHeadline">
        Loading story details...
      </h1>

      <!-- BYLINE -->
      <div class="article-byline-bar">
        <div class="byline-left">
          <span class="badge-breaking" id="articleBreakingBadge" style="display: none;">⚡ BREAKING NEWS</span>
          <span>Byline: <strong id="articleAuthor">NRI.news Bureau</strong></span>
          <span>•</span>
          <span>Published: <strong id="articleDate">November 16, 2026</strong></span>
          <span>•</span>
          <span>Location: <strong id="articleLocation">New Delhi</strong></span>
        </div>
        <div style="font-size: 0.85rem; color: var(--text-muted);">
          🌐 Official Certified Digital Edition
        </div>
      </div>

      <!-- LEAD SUMMARY BOX -->
      <div class="article-summary-box" id="articleSummary">
        Loading summary...
      </div>

      <!-- FULL BODY CONTENT -->
      <div class="article-body-content" id="articleBody">
        <p>Loading full story content...</p>
      </div>

      <!-- ACTIONS BOX (SHARE, PRINT, PDF, IMAGE) -->
      <div class="article-actions-box">
        <div class="actions-box-title">
          📢 Share & Save Full Story
        </div>

        <!-- Social Media Share Icons -->
        <div class="social-share-row">
          <button class="share-btn share-whatsapp" onclick="shareWhatsApp()">💬 WhatsApp</button>
          <button class="share-btn share-twitter" onclick="shareTwitter()">𝕏 Twitter</button>
          <button class="share-btn share-facebook" onclick="shareFacebook()">📘 Facebook</button>
          <button class="share-btn share-linkedin" onclick="shareLinkedIn()">💼 LinkedIn</button>
          <button class="share-btn share-telegram" onclick="shareTelegram()">✈️ Telegram</button>
          <button class="share-btn share-email" onclick="shareEmail()">✉️ Email</button>
          <button class="share-btn share-copy" onclick="copyArticleLink()">🔗 Copy Link</button>
        </div>

        <!-- Export Buttons -->
        <div class="download-export-row">
          <button class="action-pill-btn btn-print" onclick="printFullArticle()">
            🖨️ Print Full Story
          </button>
          <button class="action-pill-btn btn-pdf" onclick="saveAsPdf()">
            📄 Save Full Story as PDF
          </button>
          <button class="action-pill-btn btn-image" onclick="saveAsImage()">
            🖼️ Download Full Story as PNG Image
          </button>
        </div>
      </div>

    </article>

    <!-- RELATED STORIES -->
    <section class="related-stories-section">
      <h2 class="related-header">Related Global Stories</h2>
      <div class="related-grid" id="relatedStoriesGrid">
        <!-- Injected via JavaScript -->
      </div>
    </section>

  </main>

  <!-- SITE FOOTER -->
  <footer class="site-footer">
    <div style="max-width: 900px; margin: 0 auto;">
      <p style="font-weight: 700; color: #fff; font-size: 1.1rem; margin-bottom: 6px;">NRI.news</p>
      <p>The Most Powerful & Trusted Bridge for 32 Million Global Indians Worldwide</p>
      <p style="font-size: 0.82rem; margin-top: 14px;">
        © 2026 NRI.news. All Rights Reserved. | <a href="index.html#disclaimer">Legal Disclaimer</a> | <a href="admin.html">Admin CMS Console</a>
      </p>
    </div>
  </footer>

  <div class="toast-pill" id="toastPill">Notification message</div>

  <!-- NEXT STORY FLOATING SNEAK-PEEK PILL -->
  <a id="nextStoryPill" href="#" class="next-story-pill" style="display:none;" aria-label="Read next story">
    <div class="next-story-pulse-dot"></div>
    <div class="next-story-info">
      <span class="next-story-label">NEXT STORY</span>
      <span class="next-story-title" id="nextStoryPillTitle">Loading next dispatch...</span>
    </div>
    <span style="font-size:1.1rem; color:#FFDBBB; font-weight:900;">➔</span>
  </a>
  <canvas id="exportCanvas" style="display:none;"></canvas>

  <script>
    const EMBEDDED_NEWS = {news_json_str};
    const STORAGE_KEY = 'nri_news_db';

    function getNewsDatabase() {{
      const stored = localStorage.getItem(STORAGE_KEY);
      if (stored) {{
        try {{
          const parsed = JSON.parse(stored);
          if (Array.isArray(parsed) && parsed.length > 0) return parsed;
        }} catch(e) {{}}
      }}
      return EMBEDDED_NEWS;
    }}

    let currentArticle = null;
    let allNews = [];

    function getQueryParam(param) {{
      const urlParams = new URLSearchParams(window.location.search);
      if (urlParams.has(param)) return urlParams.get(param);
      if (window.location.hash) {{
        return window.location.hash.replace('#', '');
      }}
      return null;
    }}

    function renderArticleDOM(article) {{
      if (!article) return;
      document.title = `${{article.title}} | NRI.news`;

      document.getElementById('mastheadDate').innerText = article.date || 'November 16, 2026';
      document.getElementById('mastheadLocation').innerText = `${{article.city || ''}}, ${{article.country || ''}}`.replace(/^,\\s*|\\s*,$/g, '');
      document.getElementById('mastheadCategory').innerText = article.category || 'News Desk';
      document.getElementById('mastheadAuthor').innerText = article.author || 'NRI.news Bureau';

      document.getElementById('breadcrumbCategory').innerText = article.category || 'News Desk';
      document.getElementById('breadcrumbTitle').innerText = (article.title || '').substring(0, 45) + '...';

      document.getElementById('articleHeadline').innerText = article.title || '';
      document.getElementById('articleAuthor').innerText = article.author || 'NRI.news Bureau';
      document.getElementById('articleDate').innerText = article.date || 'November 16, 2026';
      document.getElementById('articleLocation').innerText = `${{article.city || ''}}, ${{article.country || ''}}`.replace(/^,\\s*|\\s*,$/g, '');

      if (article.is_breaking || article.breaking) {{
        document.getElementById('articleBreakingBadge').style.display = 'inline-flex';
      }} else {{
        document.getElementById('articleBreakingBadge').style.display = 'none';
      }}

      document.getElementById('articleSummary').innerText = article.summary || '';

      const content = article.content || article.summary || '';
      const paras = content.split('\\n\\n').filter(p => p.trim().length > 0);
      let bodyHtml = '';
      paras.forEach(p => {{
        bodyHtml += `<p>${{p.replace(/\\n/g, '<br>')}}</p>`;
      }});
      document.getElementById('articleBody').innerHTML = bodyHtml;

      renderRelatedStories();
    }}

    function loadArticle() {{
      allNews = getNewsDatabase();
      let articleId = getQueryParam('id');

      if (!articleId && allNews.length > 0) {{
        articleId = allNews[0].id;
      }}

      currentArticle = allNews.find(item => item.id === articleId);

      if (!currentArticle && allNews.length > 0) {{
        currentArticle = allNews[0];
      }}

      if (!currentArticle) {{
        document.getElementById('articleHeadline').innerText = 'Article Not Found';
        document.getElementById('articleBody').innerHTML = '<p>We are sorry, the requested story could not be found. Please return to the <a href="index.html">Home Page</a>.</p>';
        return;
      }}

      renderArticleDOM(currentArticle);
    }}

    async function syncArticleFromApi() {{
      const articleId = getQueryParam('id') || (currentArticle ? currentArticle.id : null);
      if (!articleId) return;

      try {{
        const res = await fetch('/api/news/' + encodeURIComponent(articleId));
        if (res.ok) {{
          const json = await res.json();
          const item = json.data || json.item;
          if (item && item.id) {{
            currentArticle = item;
            renderArticleDOM(currentArticle);
          }}
        }}
      }} catch (_) {{}}

      try {{
        const resRel = await fetch('/api/news?limit=12');
        if (resRel.ok) {{
          const jsonRel = await resRel.json();
          const items = jsonRel.data || jsonRel.items;
          if (Array.isArray(items) && items.length > 0) {{
            allNews = items;
            renderRelatedStories();
          }}
        }}
      }} catch (_) {{}}
    }}

    function renderRelatedStories() {{
      const relatedGrid = document.getElementById('relatedStoriesGrid');
      const related = allNews.filter(n => n.id !== currentArticle.id).slice(0, 3);

      let html = '';
      related.forEach(item => {{
        html += `
          <a href="article.html?id=${{item.id}}" class="related-card">
            <div>
              <div class="related-card-cat">${{item.category || 'News'}} • ${{item.country || 'Global'}}</div>
              <div class="related-card-title">${{item.title}}</div>
            </div>
            <div class="related-card-meta">
              <span>📅 ${{item.date}}</span>
            </div>
          </a>
        `;
      }});
      relatedGrid.innerHTML = html;

      // Next story sneak-peek interactive pill
      const nextStory = allNews.find(n => n.id !== currentArticle.id);
      const nextPill = document.getElementById('nextStoryPill');
      const nextTitle = document.getElementById('nextStoryPillTitle');
      if (nextStory && nextPill && nextTitle) {{
        nextPill.href = `article.html?id=${{nextStory.id}}`;
        nextTitle.innerText = nextStory.title;
        nextPill.style.display = 'flex';
      }}
    }}

    function getShareUrl() {{
      return window.location.href;
    }}

    function shareWhatsApp() {{
      const text = encodeURIComponent(`📰 *${{currentArticle.title}}*\\n\\n${{currentArticle.summary}}\\n\\nRead full story on NRI.news:\\n${{getShareUrl()}}`);
      window.open(`https://api.whatsapp.com/send?text=${{text}}`, '_blank');
    }}

    function shareTwitter() {{
      const text = encodeURIComponent(`${{currentArticle.title}} via @NRINewsOfficial\\n${{getShareUrl()}}`);
      window.open(`https://twitter.com/intent/tweet?text=${{text}}`, '_blank');
    }}

    function shareFacebook() {{
      const url = encodeURIComponent(getShareUrl());
      window.open(`https://www.facebook.com/sharer/sharer.php?u=${{url}}`, '_blank');
    }}

    function shareLinkedIn() {{
      const url = encodeURIComponent(getShareUrl());
      window.open(`https://www.linkedin.com/sharing/share-offsite/?url=${{url}}`, '_blank');
    }}

    function shareTelegram() {{
      const url = encodeURIComponent(getShareUrl());
      const text = encodeURIComponent(currentArticle.title);
      window.open(`https://t.me/share/url?url=${{url}}&text=${{text}}`, '_blank');
    }}

    function shareEmail() {{
      const subject = encodeURIComponent(`[NRI.news] ${{currentArticle.title}}`);
      const body = encodeURIComponent(`Hello,\\n\\nI wanted to share this significant story from NRI.news with you:\\n\\n${{currentArticle.title}}\\n\\n${{currentArticle.summary}}\\n\\nRead complete dispatch: ${{getShareUrl()}}\\n\\n— NRI.news Editorial`);
      window.location.href = `mailto:?subject=${{subject}}&body=${{body}}`;
    }}

    function copyArticleLink() {{
      navigator.clipboard.writeText(getShareUrl()).then(() => {{
        showToast('Article URL copied to clipboard!');
      }}).catch(() => {{
        showToast('URL: ' + getShareUrl());
      }});
    }}

    function printFullArticle() {{
      window.print();
    }}

    function saveAsPdf() {{
      showToast('Opening print dialog. Please choose "Save as PDF"!');
      setTimeout(() => {{ window.print(); }}, 400);
    }}

    // HTML5 CANVAS FULL ARTICLE IMAGE GENERATOR (WITH TOP CENTERED MASTHEAD)
    function saveAsImage() {{
      showToast('Generating high-resolution story image...');

      const canvas = document.getElementById('exportCanvas');
      const ctx = canvas.getContext('2d');

      const width = 1200;
      const padding = 60;
      const contentWidth = width - (padding * 2);

      function getWrappedLines(text, maxWidth, font) {{
        ctx.font = font;
        const words = text.split(' ');
        const lines = [];
        let currentLine = '';

        for (let i = 0; i < words.length; i++) {{
          const testLine = currentLine ? currentLine + ' ' + words[i] : words[i];
          const testWidth = ctx.measureText(testLine).width;
          if (testWidth > maxWidth && i > 0) {{
            lines.push(currentLine);
            currentLine = words[i];
          }} else {{
            currentLine = testLine;
          }}
        }}
        if (currentLine) lines.push(currentLine);
        return lines;
      }}

      const headlineFont = 'bold 36px "Cinzel", "Merriweather", serif';
      const headlineLines = getWrappedLines(currentArticle.title || '', contentWidth, headlineFont);
      const headlineHeight = headlineLines.length * 52;

      const summaryFont = 'bold 22px "Inter", sans-serif';
      const summaryLines = getWrappedLines(currentArticle.summary || '', contentWidth - 40, summaryFont);
      const summaryBoxHeight = (summaryLines.length * 36) + 40;

      const bodyFont = '20px "Merriweather", Georgia, serif';
      const paragraphs = (currentArticle.content || '').split('\\n\\n').filter(Boolean);
      const allParagraphLines = paragraphs.map(p => getWrappedLines(p, contentWidth, bodyFont));

      let bodyHeight = 0;
      allParagraphLines.forEach(lines => {{
        bodyHeight += (lines.length * 34) + 24;
      }});

      const mastheadHeight = 220;
      const bylineHeight = 60;
      const footerHeight = 110;
      const totalHeight = mastheadHeight + headlineHeight + bylineHeight + summaryBoxHeight + bodyHeight + footerHeight + 100;

      canvas.width = width;
      canvas.height = totalHeight;

      // Background
      ctx.fillStyle = '#ffffff';
      ctx.fillRect(0, 0, width, totalHeight);

      // Frame border
      ctx.strokeStyle = '#07152B';
      ctx.lineWidth = 8;
      ctx.strokeRect(10, 10, width - 20, totalHeight - 20);

      // Top Saffron Stripe
      ctx.fillStyle = '#FF671F';
      ctx.fillRect(10, 10, width - 20, 12);

      let curY = 70;

      // CENTERED TOP MASTHEAD
      ctx.textAlign = 'center';
      ctx.fillStyle = '#07152B';
      ctx.font = '900 46px "Cinzel", serif';
      ctx.fillText('NRI.news', width / 2, curY);

      curY += 38;
      ctx.fillStyle = '#475569';
      ctx.font = '600 20px "Inter", sans-serif';
      ctx.fillText('The Most Powerful & Trusted Bridge for 32 Million Global Indians Worldwide', width / 2, curY);

      curY += 32;
      ctx.fillStyle = '#FF671F';
      ctx.font = 'bold 18px "Inter", sans-serif';
      const metaText = `Date: ${{currentArticle.date}}  |  Location: ${{currentArticle.city || ''}}, ${{currentArticle.country || ''}}  |  Category: ${{currentArticle.category}}`;
      ctx.fillText(metaText, width / 2, curY);

      curY += 24;
      ctx.strokeStyle = '#FF671F';
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(padding, curY);
      ctx.lineTo(width - padding, curY);
      ctx.stroke();

      curY += 40;

      // HEADLINE
      ctx.textAlign = 'left';
      ctx.fillStyle = '#07152B';
      ctx.font = headlineFont;
      headlineLines.forEach(line => {{
        ctx.fillText(line, padding, curY);
        curY += 52;
      }});

      curY += 10;

      // BYLINE
      ctx.fillStyle = '#64748b';
      ctx.font = 'bold 17px "Inter", sans-serif';
      ctx.fillText(`By: ${{currentArticle.author || 'NRI.news Bureau'}}  •  Dispatch: ${{currentArticle.city || ''}}, ${{currentArticle.country || ''}}`, padding, curY);
      curY += 25;

      ctx.strokeStyle = '#e2e8f0';
      ctx.lineWidth = 1.5;
      ctx.beginPath();
      ctx.moveTo(padding, curY);
      ctx.lineTo(width - padding, curY);
      ctx.stroke();
      curY += 25;

      // SUMMARY LEAD BOX
      ctx.fillStyle = '#f8fafc';
      ctx.fillRect(padding, curY, contentWidth, summaryBoxHeight - 15);
      ctx.fillStyle = '#FF671F';
      ctx.fillRect(padding, curY, 6, summaryBoxHeight - 15);

      ctx.fillStyle = '#07152B';
      ctx.font = summaryFont;
      let sumY = curY + 34;
      summaryLines.forEach(line => {{
        ctx.fillText(line, padding + 24, sumY);
        sumY += 36;
      }});
      curY += summaryBoxHeight + 20;

      // FULL BODY PARAGRAPHS
      ctx.fillStyle = '#1e293b';
      ctx.font = bodyFont;
      allParagraphLines.forEach(lines => {{
        lines.forEach(line => {{
          ctx.fillText(line, padding, curY);
          curY += 34;
        }});
        curY += 20;
      }});

      curY += 20;

      // FOOTER WATERMARK
      ctx.strokeStyle = '#cbd5e1';
      ctx.lineWidth = 1;
      ctx.beginPath();
      ctx.moveTo(padding, curY);
      ctx.lineTo(width - padding, curY);
      ctx.stroke();

      curY += 35;
      ctx.textAlign = 'center';
      ctx.fillStyle = '#07152B';
      ctx.font = 'bold 20px "Inter", sans-serif';
      ctx.fillText('© 2026 NRI.news • Dedicated in Service of 32 Million Overseas Indians Worldwide', width / 2, curY);

      curY += 28;
      ctx.fillStyle = '#64748b';
      ctx.font = '16px "Inter", sans-serif';
      ctx.fillText('🌐 https://nri.news  |  Official Global Diaspora News & Resource Network', width / 2, curY);

      const dataUrl = canvas.toDataURL('image/png');
      const a = document.createElement('a');
      a.href = dataUrl;
      a.download = `NRI_News_Article_${{currentArticle.id}}.png`;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);

      showToast('Full story successfully exported as high-res PNG image!');
    }}

    function showToast(msg) {{
      const elem = document.getElementById('toastPill');
      elem.innerText = '🔔 ' + msg;
      elem.style.display = 'block';
      setTimeout(() => {{ elem.style.display = 'none'; }}, 3000);
    }}

    function updateArticleScrollProgress() {{
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const bar = document.getElementById('scrollProgressBar');
      if (bar && docHeight > 0) {{
        const pct = Math.min(1, Math.max(0, window.scrollY / docHeight));
        bar.style.transform = `scaleX(${{pct}})`;
      }}
    }}

    document.addEventListener('DOMContentLoaded', () => {{
      loadArticle();
      syncArticleFromApi();
      updateArticleScrollProgress();
      window.addEventListener('scroll', updateArticleScrollProgress, {{ passive: true }});
    }});
  </script>
</body>
</html>
'''

with open(ARTICLE_HTML, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"Dedicated NRI.news article.html created at: {ARTICLE_HTML} ({os.path.getsize(ARTICLE_HTML):,} bytes)")
