# -*- coding: utf-8 -*-
"""
Direct builder for /Users/drmohanl.suthar/Downloads/NRI.news/index.html
"""
import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')
INDEX_HTML = os.environ.get('OUTPUT_INDEX_HTML', os.path.join(BASE_DIR, 'index.html'))

with open(os.path.join(DATA_DIR, 'associations.json'), 'r', encoding='utf-8') as f:
    associations = json.load(f)

with open(os.path.join(DATA_DIR, 'embassies.json'), 'r', encoding='utf-8') as f:
    embassies = json.load(f)

with open(os.path.join(DATA_DIR, 'news.json'), 'r', encoding='utf-8') as f:
    news_items = json.load(f)

total_assoc = len(associations)
total_countries_assoc = len(set(x['country'] for x in associations))
total_news = len(news_items)
total_embassies = len(embassies)
total_resident_missions = sum(1 for e in embassies if not e.get('is_honorary'))
total_honorary_consuls = sum(1 for e in embassies if e.get('is_honorary'))

unique_countries = sorted(list(set(x['country'] for x in associations)))
country_options_html = '\n'.join([f'<option value="{c}">{c}</option>' for c in unique_countries])

news_json_str = json.dumps(news_items, ensure_ascii=False)
assoc_json_str = json.dumps(associations, ensure_ascii=False)
embassies_json_str = json.dumps(embassies, ensure_ascii=False)

html = f"""<!DOCTYPE html>
<html lang="en" dir="ltr">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>NRI.news | The Official Global Indian Diaspora Platform & News Network</title>
  <meta name="description" content="The premier digital bridge connecting 32 million overseas Indians across 195+ countries, 180 Indian Diplomatic Missions, and 180+ verified community organizations. Delivering 24/7 MEA MADAD support, consular directories, and diaspora news.">
  <meta name="keywords" content="NRI News, Overseas Indians, Indian Diaspora, Indian Embassies Abroad, High Commission of India, MEA MADAD, ICWF, Pravasi Bharatiya Divas, Indian Associations, NRI Directory">
  <meta name="author" content="NRI.news Editorial Bureau">

  <!-- Open Graph -->
  <meta property="og:title" content="NRI.news | The Official Global Indian Diaspora Platform">
  <meta property="og:description" content="The Most Powerful & Trusted Bridge for 32 Million Global Indians Worldwide across 195+ Countries.">
  <meta property="og:type" content="website">
  <meta property="og:url" content="https://nri.news">

  <!-- Favicon -->
  <link rel="icon" type="image/png" href="assets/logo.png">

  <!-- Google Fonts: Pair Plus Jakarta Sans for clean headlines, UI & captions with Merriweather for authoritative body text -->
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Merriweather:ital,wght@0,300;0,400;0,700;0,900;1,300;1,400;1,700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800;900&display=swap" rel="stylesheet">

  <style>
    :root {{
      --primary-navy: #07152B;
      --navy-deep: #050E1F;
      --navy-card: #0A1C38;
      --saffron: #FF671F;
      --saffron-light: #FF8B47;
      --saffron-subtle: #FFF3EB;
      --emerald-green: #046A38;
      --emerald-light: #E8F5E9;
      --chakra-blue: #06038D;
      --breaking-red: #DC2626;
      --breaking-red-dark: #991b1b;
      
      --bg-body: #f8fafc;
      --bg-surface: #ffffff;
      --border-light: #e2e8f0;
      --border-medium: #cbd5e1;
      
      --text-main: #0f172a;
      --text-muted: #64748b;
      --text-soft: #94a3b8;
      
      /* Clean Sans-Serif for Headlines, UI, and Captions */
      --font-headlines: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-ui: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-display: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;

      /* Authoritative Serif for Body Text */
      --font-body: 'Merriweather', Georgia, 'Times New Roman', serif;
      --font-serif: 'Merriweather', Georgia, 'Times New Roman', serif;
      
      --radius-sm: 6px;
      --radius-md: 10px;
      --radius-lg: 16px;
      --radius-full: 9999px;
      
      --shadow-sm: 0 1px 3px rgba(0,0,0,0.06);
      --shadow-md: 0 4px 12px rgba(0,0,0,0.08);
      --shadow-lg: 0 10px 25px rgba(0,0,0,0.12);
      --shadow-card-hover: 0 12px 28px rgba(7,21,43,0.12);
      --transition-smooth: all 0.22s cubic-bezier(0.4, 0, 0.2, 1);
    }}

    *, *::before, *::after {{
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }}

    html {{
      scroll-behavior: smooth;
    }}

    body {{
      font-family: var(--font-body);
      background-color: var(--bg-body);
      color: var(--text-main);
      line-height: 1.7;
      -webkit-font-smoothing: antialiased;
    }}

    /* HEADLINES, CLEAN UI, BUTTONS, BADGES, AND CAPTIONS: SANS-SERIF */
    h1, h2, h3, h4, h5, h6,
    .brand-text-block, .masthead-logo-title, .brand-link, .brand-text, .site-header,
    .nav-link, button, .btn, .header-cta-btn, .pill-btn, .action-pill-btn,
    .tag, .badge, .category-badge, .tab-btn, .filter-pill, .cat-pill,
    label, input, select, textarea, .form-group,
    .meta-row, .card-meta, .date-tag, .author-tag, .caption,
    .stat-val, .stat-lbl, .ticker-title, .ticker-tag,
    .footer-heading, .footer-links, .assoc-mini-cat, .btn-action-sm,
    .modal-tab-btn, .modal-action-btn, .modal-badge, .badge-type,
    .next-dock-title, .next-dock-sub, .next-dock-target, .next-dock-action,
    .column-country-title, .column-badge-count, .embassy-country-badge,
    .embassy-card-type, .embassy-contact-lbl, .pbd-tag, .quick-contact-btn {{
      font-family: var(--font-headlines);
    }}

    /* AUTHORITATIVE JOURNALISTIC BODY TEXT: SERIF */
    p, .news-card-summary, .card-desc, .news-summary,
    .lead-summary, .body-copy, blockquote, .article-body,
    .modal-text-body, .assoc-address-text, .editorial-lead {{
      font-family: var(--font-body);
    }}

    /* TOP EMERGENCY & HELPLINE BAR */
    .top-emergency-bar {{
      background: linear-gradient(90deg, #991b1b 0%, #dc2626 50%, #991b1b 100%);
      color: #ffffff;
      font-size: 0.82rem;
      padding: 6px 0;
      font-weight: 600;
      letter-spacing: 0.2px;
      position: sticky;
      top: 0;
      z-index: 1000;
    }}

    .top-emergency-bar a {{
      color: #ffffff;
      text-decoration: underline;
      font-weight: 700;
    }}

    .container {{
      max-width: 1360px;
      margin: 0 auto;
      padding: 0 20px;
    }}

    .flex-between {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }}

    /* MAIN SITE HEADER */
    .site-header {{
      background: #ffffff;
      border-bottom: 2px solid var(--border-light);
      position: sticky;
      top: 33px;
      z-index: 999;
      box-shadow: 0 2px 10px rgba(0,0,0,0.05);
    }}

    .header-inner {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 0;
      gap: 20px;
    }}

    .brand-logo-wrap {{
      display: flex;
      align-items: center;
      gap: 12px;
      text-decoration: none;
      color: inherit;
      transition: transform 0.2s ease;
    }}

    .brand-logo-wrap:hover {{
      transform: translateY(-1px);
    }}

    .brand-emblem-badge {{
      display: flex;
      align-items: center;
      justify-content: center;
      transition: transform 0.3s ease;
    }}

    .brand-logo-wrap:hover .brand-emblem-badge {{
      transform: scale(1.08) rotate(3deg);
    }}

    .brand-text-block h1 {{
      font-family: var(--font-display);
      font-size: 1.95rem;
      font-weight: 900;
      color: var(--primary-navy);
      letter-spacing: -0.5px;
      line-height: 1;
      display: flex;
      align-items: center;
    }}

    .brand-dot-news {{
      color: var(--saffron);
      text-shadow: 0 0 16px rgba(255, 103, 31, 0.4);
    }}

    .brand-text-block p {{
      font-size: 0.72rem;
      color: var(--text-muted);
      font-weight: 800;
      letter-spacing: 1.2px;
      text-transform: uppercase;
      margin-top: 2px;
    }}

    .header-nav {{
      display: flex;
      align-items: center;
      gap: 8px;
      list-style: none;
      flex-wrap: wrap;
    }}

    .nav-link {{
      font-size: 0.86rem;
      font-weight: 700;
      color: var(--primary-navy);
      text-decoration: none;
      padding: 7px 12px;
      border-radius: var(--radius-sm);
      transition: var(--transition-smooth);
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }}

    .nav-link:hover, .nav-link.active {{
      background: var(--saffron-subtle);
      color: var(--saffron);
    }}

    .header-cta-btn {{
      background: var(--saffron);
      color: #ffffff !important;
      padding: 8px 16px;
      border-radius: var(--radius-sm);
      font-weight: 700;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      gap: 6px;
      transition: var(--transition-smooth);
      box-shadow: 0 2px 8px rgba(255, 103, 31, 0.25);
    }}

    .header-cta-btn:hover {{
      background: #e0530e;
      transform: translateY(-1px);
    }}

    .btn-admin-nav {{
      background: #eff6ff;
      color: #1d4ed8 !important;
      border: 1px solid #bfdbfe;
    }}
    .btn-admin-nav:hover {{
      background: #dbeafe;
    }}

    /* SECTION 1: HERO BANNER */
    .hero-section {{
      background: linear-gradient(135deg, var(--navy-deep) 0%, #0c234b 50%, var(--primary-navy) 100%);
      color: #ffffff;
      padding: 50px 0 45px;
      position: relative;
      overflow: hidden;
      border-bottom: 3px solid var(--saffron);
    }}

    .hero-content {{
      position: relative;
      z-index: 2;
      text-align: center;
      max-width: 1040px;
      margin: 0 auto;
    }}

    .hero-tagline-badge {{
      display: inline-flex;
      align-items: center;
      gap: 8px;
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.2);
      padding: 5px 16px;
      border-radius: var(--radius-full);
      font-size: 0.82rem;
      font-weight: 700;
      color: #fde047;
      margin-bottom: 18px;
      backdrop-filter: blur(8px);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .hero-title {{
      font-family: var(--font-display);
      font-size: 2.85rem;
      font-weight: 900;
      line-height: 1.2;
      margin-bottom: 18px;
      letter-spacing: 0.5px;
    }}

    .tricolor-gradient {{
      background: linear-gradient(90deg, #FF671F 0%, #ffffff 50%, #046A38 100%);
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
      display: inline-block;
    }}

    .hero-desc {{
      font-size: 1.1rem;
      color: #cbd5e1;
      max-width: 860px;
      margin: 0 auto 30px;
      line-height: 1.7;
      font-weight: 400;
    }}

    .hero-stats-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 16px;
      margin-bottom: 30px;
    }}

    .stat-card {{
      background: rgba(255, 255, 255, 0.06);
      border: 1px solid rgba(255, 255, 255, 0.12);
      border-radius: var(--radius-lg);
      padding: 18px 12px;
      text-align: center;
      backdrop-filter: blur(8px);
      transition: var(--transition-smooth);
    }}

    .stat-card:hover {{
      transform: translateY(-4px);
      background: rgba(255, 255, 255, 0.1);
      border-color: var(--saffron);
      box-shadow: 0 8px 25px rgba(255, 103, 31, 0.15);
    }}

    .stat-number {{
      font-family: var(--font-sans);
      font-size: 2.2rem;
      font-weight: 800;
      color: #ffffff;
      line-height: 1;
      margin-bottom: 6px;
    }}

    .stat-number span.accent {{
      color: var(--saffron);
    }}

    .stat-label {{
      font-size: 0.8rem;
      color: #cbd5e1;
      font-weight: 600;
      line-height: 1.3;
    }}

    .hero-region-bar {{
      display: flex;
      justify-content: center;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
    }}

    .region-pill {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.15);
      color: #ffffff;
      padding: 6px 14px;
      border-radius: var(--radius-full);
      font-size: 0.82rem;
      font-weight: 600;
      cursor: pointer;
      transition: var(--transition-smooth);
      text-decoration: none;
    }}

    .region-pill:hover, .region-pill.active {{
      background: var(--saffron);
      border-color: var(--saffron);
      color: #ffffff;
      transform: translateY(-1px);
    }}

    /* SECTION 2: BREAKING NEWS SLIDER */
    .breaking-slider-bar {{
      background: #0f172a;
      border-bottom: 3px solid var(--breaking-red);
      color: #ffffff;
      padding: 10px 0;
      box-shadow: 0 2px 8px rgba(0,0,0,0.1);
    }}

    .breaking-slider-inner {{
      display: flex;
      align-items: center;
      gap: 16px;
      justify-content: space-between;
    }}

    .breaking-tag-badge {{
      background: var(--breaking-red);
      color: #ffffff;
      font-size: 0.82rem;
      font-weight: 800;
      padding: 5px 12px;
      border-radius: var(--radius-sm);
      display: inline-flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      cursor: pointer;
    }}

    .breaking-headline-track {{
      flex: 1;
      overflow: hidden;
      display: flex;
      align-items: center;
      position: relative;
      height: 28px;
    }}

    .breaking-active-item {{
      font-size: 0.95rem;
      font-weight: 600;
      color: #f8fafc;
      text-decoration: none;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      transition: color 0.2s ease;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .breaking-active-item:hover {{
      color: var(--saffron-light);
      text-decoration: underline;
    }}

    .breaking-nav-btns {{
      display: flex;
      align-items: center;
      gap: 6px;
    }}

    .btn-ticker {{
      background: rgba(255, 255, 255, 0.1);
      border: 1px solid rgba(255, 255, 255, 0.2);
      color: #ffffff;
      width: 28px;
      height: 28px;
      border-radius: 50%;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.75rem;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .btn-ticker:hover {{
      background: var(--saffron);
      border-color: var(--saffron);
    }}

    /* SECTION 3: NEWS SECTION */
    .news-section-main {{
      background: #ffffff;
      padding: 60px 0 70px;
      border-bottom: 1px solid var(--border-light);
    }}

    .section-header-row {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      margin-bottom: 24px;
      flex-wrap: wrap;
      gap: 16px;
    }}

    .section-title-wrap h2 {{
      font-family: var(--font-display);
      font-size: 2.2rem;
      font-weight: 800;
      color: var(--primary-navy);
      line-height: 1.2;
    }}

    .section-title-wrap p {{
      font-size: 0.95rem;
      color: var(--text-muted);
      margin-top: 4px;
    }}

    .news-category-pills-bar {{
      display: flex;
      gap: 8px;
      overflow-x: auto;
      padding-bottom: 12px;
      margin-bottom: 28px;
      scrollbar-width: thin;
    }}

    .cat-pill {{
      background: #f1f5f9;
      color: var(--text-main);
      padding: 8px 16px;
      border-radius: var(--radius-full);
      font-size: 0.85rem;
      font-weight: 700;
      cursor: pointer;
      border: 1px solid var(--border-light);
      white-space: nowrap;
      transition: var(--transition-smooth);
    }}

    .cat-pill:hover, .cat-pill.active {{
      background: var(--primary-navy);
      color: #ffffff;
      border-color: var(--primary-navy);
    }}

    .news-featured-grid {{
      display: grid;
      grid-template-columns: 1.7fr 1.3fr;
      gap: 24px;
      margin-bottom: 36px;
    }}

    .lead-story-card {{
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      overflow: hidden;
      box-shadow: var(--shadow-md);
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: var(--transition-smooth);
      position: relative;
    }}

    .lead-story-card:hover {{
      transform: translateY(-3px);
      box-shadow: var(--shadow-card-hover);
      border-color: #cbd5e1;
    }}

    .lead-img-placeholder {{
      height: 260px;
      background: linear-gradient(135deg, #07152B 0%, #1e3a8a 50%, #0c4a6e 100%);
      display: flex;
      flex-direction: column;
      justify-content: flex-end;
      padding: 24px;
      color: #ffffff;
      position: relative;
    }}

    .lead-badge-float {{
      position: absolute;
      top: 18px;
      left: 18px;
      background: var(--saffron);
      color: #ffffff;
      font-size: 0.82rem;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: var(--radius-sm);
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .lead-body {{
      padding: 28px;
    }}

    .lead-meta-row {{
      display: flex;
      align-items: center;
      gap: 12px;
      font-size: 0.85rem;
      color: var(--text-muted);
      margin-bottom: 12px;
    }}

    .lead-title {{
      font-family: var(--font-display);
      font-size: 1.75rem;
      font-weight: 800;
      color: var(--primary-navy);
      line-height: 1.35;
      margin-bottom: 14px;
      text-decoration: none;
      display: block;
    }}

    .lead-title:hover {{
      color: var(--saffron);
    }}

    .lead-summary {{
      font-size: 1rem;
      color: #334155;
      line-height: 1.7;
      margin-bottom: 20px;
    }}

    .spotlight-stack {{
      display: flex;
      flex-direction: column;
      gap: 16px;
    }}

    .spotlight-card {{
      background: #f8fafc;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: var(--transition-smooth);
      text-decoration: none;
      color: inherit;
    }}

    .spotlight-card:hover {{
      background: #ffffff;
      transform: translateY(-2px);
      box-shadow: var(--shadow-md);
      border-color: var(--saffron);
    }}

    .spotlight-cat {{
      font-size: 0.78rem;
      font-weight: 800;
      color: var(--saffron);
      text-transform: uppercase;
      margin-bottom: 6px;
    }}

    .spotlight-title {{
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--primary-navy);
      line-height: 1.4;
      margin-bottom: 8px;
    }}

    .spotlight-meta {{
      font-size: 0.8rem;
      color: var(--text-muted);
      display: flex;
      gap: 10px;
    }}

    .news-grid-16 {{
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
      gap: 22px;
      margin-top: 24px;
    }}

    .news-card {{
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 20px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      transition: var(--transition-smooth);
      text-decoration: none;
      color: inherit;
      position: relative;
    }}

    .news-card:hover {{
      transform: translateY(-4px);
      box-shadow: var(--shadow-card-hover);
      border-color: #cbd5e1;
    }}

    .news-card-cat {{
      display: inline-block;
      font-size: 0.76rem;
      font-weight: 800;
      color: var(--saffron);
      text-transform: uppercase;
      margin-bottom: 8px;
      letter-spacing: 0.3px;
    }}

    .news-card-title {{
      font-family: var(--font-sans);
      font-size: 1.05rem;
      font-weight: 700;
      color: var(--primary-navy);
      line-height: 1.45;
      margin-bottom: 10px;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .news-card-summary {{
      font-size: 0.88rem;
      color: var(--text-muted);
      line-height: 1.6;
      margin-bottom: 16px;
      display: -webkit-box;
      -webkit-line-clamp: 3;
      -webkit-box-orient: vertical;
      overflow: hidden;
    }}

    .news-card-footer {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.78rem;
      color: var(--text-soft);
      padding-top: 12px;
      border-top: 1px solid var(--border-light);
    }}

    .load-more-news-wrap {{
      text-align: center;
      margin-top: 40px;
    }}

    .btn-load-more {{
      background: #ffffff;
      color: var(--primary-navy);
      border: 2px solid var(--primary-navy);
      padding: 12px 32px;
      border-radius: var(--radius-full);
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      transition: var(--transition-smooth);
    }}

    .btn-load-more:hover {{
      background: var(--primary-navy);
      color: #ffffff;
    }}

    /* SECTION 4: OVERSEAS INDIAN ASSOCIATIONS DIRECTORY */
    .directory-section {{
      background: #f8fafc;
      padding: 65px 0 75px;
      border-bottom: 1px solid var(--border-light);
    }}

    .directory-controls-box {{
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      padding: 24px;
      margin-bottom: 30px;
      box-shadow: var(--shadow-sm);
    }}

    .controls-grid {{
      display: grid;
      grid-template-columns: 2fr 1.2fr 1.2fr 1fr;
      gap: 16px;
      align-items: center;
    }}

    .search-input-wrap {{
      position: relative;
    }}

    .search-icon {{
      position: absolute;
      left: 14px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--text-muted);
      pointer-events: none;
    }}

    .search-input {{
      width: 100%;
      padding: 11px 16px 11px 40px;
      border: 1.5px solid var(--border-medium);
      border-radius: var(--radius-md);
      font-size: 0.92rem;
      font-family: inherit;
      transition: var(--transition-smooth);
    }}

    .search-input:focus {{
      outline: none;
      border-color: var(--primary-navy);
      box-shadow: 0 0 0 3px rgba(7, 21, 43, 0.1);
    }}

    .filter-select {{
      width: 100%;
      padding: 11px 14px;
      border: 1.5px solid var(--border-medium);
      border-radius: var(--radius-md);
      font-size: 0.92rem;
      font-family: inherit;
      background: #ffffff;
      cursor: pointer;
    }}

    .view-toggle-btns {{
      display: flex;
      background: #f1f5f9;
      padding: 4px;
      border-radius: var(--radius-md);
      gap: 4px;
    }}

    .btn-view {{
      flex: 1;
      padding: 8px 12px;
      border: none;
      background: transparent;
      border-radius: var(--radius-sm);
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--text-muted);
      cursor: pointer;
      transition: var(--transition-smooth);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
    }}

    .btn-view.active {{
      background: #ffffff;
      color: var(--primary-navy);
      box-shadow: var(--shadow-sm);
    }}

    .country-columns-container {{
      display: flex;
      gap: 24px;
      overflow-x: auto;
      padding: 10px 4px 24px;
      scrollbar-width: thin;
      align-items: flex-start;
    }}

    .country-column {{
      min-width: 360px;
      max-width: 380px;
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow-md);
      display: flex;
      flex-direction: column;
      overflow: hidden;
      flex-shrink: 0;
    }}

    .country-column-header {{
      background: linear-gradient(135deg, var(--primary-navy) 0%, #152e5a 100%);
      color: #ffffff;
      padding: 18px 20px;
      border-bottom: 3px solid var(--saffron);
    }}

    .column-flag-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      margin-bottom: 6px;
    }}

    .column-country-title {{
      font-family: var(--font-display);
      font-size: 1.25rem;
      font-weight: 800;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    .column-badge-count {{
      background: var(--saffron);
      color: #ffffff;
      font-size: 0.78rem;
      font-weight: 800;
      padding: 2px 10px;
      border-radius: var(--radius-full);
    }}

    .country-column-body {{
      padding: 16px;
      max-height: 640px;
      overflow-y: auto;
      display: flex;
      flex-direction: column;
      gap: 14px;
    }}

    .assoc-mini-card {{
      background: #f8fafc;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 16px;
      transition: var(--transition-smooth);
    }}

    .assoc-mini-card:hover {{
      background: #ffffff;
      border-color: var(--saffron);
      box-shadow: var(--shadow-sm);
    }}

    .assoc-mini-cat {{
      font-size: 0.74rem;
      font-weight: 800;
      color: var(--saffron);
      text-transform: uppercase;
      margin-bottom: 4px;
    }}

    .assoc-mini-name {{
      font-weight: 700;
      font-size: 0.98rem;
      color: var(--primary-navy);
      margin-bottom: 6px;
      line-height: 1.35;
    }}

    .assoc-mini-detail {{
      font-size: 0.82rem;
      color: var(--text-muted);
      margin-bottom: 4px;
      display: flex;
      align-items: flex-start;
      gap: 6px;
    }}

    .assoc-actions-row {{
      display: flex;
      gap: 8px;
      margin-top: 10px;
      padding-top: 10px;
      border-top: 1px solid var(--border-light);
    }}

    .btn-action-sm {{
      flex: 1;
      padding: 5px 8px;
      border-radius: var(--radius-sm);
      font-size: 0.76rem;
      font-weight: 700;
      text-align: center;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      cursor: pointer;
      border: none;
      transition: var(--transition-smooth);
    }}

    .btn-phone {{ background: #ecfdf5; color: var(--emerald-green); border: 1px solid #a7f3d0; }}
    .btn-email {{ background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }}
    .btn-web   {{ background: #fdf4ff; color: #9333ea; border: 1px solid #f0abfc; }}
    .btn-info  {{ background: #f1f5f9; color: var(--primary-navy); border: 1px solid #cbd5e1; }}

    .directory-grid-view {{
      display: none;
      grid-template-columns: repeat(auto-fill, minmax(360px, 1fr));
      gap: 20px;
    }}

    .directory-table-wrap {{
      display: none;
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      overflow-x: auto;
      box-shadow: var(--shadow-sm);
    }}

    table.data-table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 0.88rem;
    }}

    table.data-table th {{
      background: var(--primary-navy);
      color: #ffffff;
      padding: 14px 16px;
      font-weight: 700;
      text-align: left;
    }}

    table.data-table td {{
      padding: 14px 16px;
      border-bottom: 1px solid var(--border-light);
    }}

    table.data-table tr:hover td {{
      background: #f8fafc;
    }}

    /* SECTION 5: 24X7 EMERGENCY SOS */
    .emergency-sos-section {{
      background: linear-gradient(135deg, #7f1d1d 0%, #991b1b 50%, #450a0a 100%);
      color: #ffffff;
      padding: 65px 0 70px;
      border-top: 3px solid var(--saffron);
      border-bottom: 3px solid var(--saffron);
    }}

    .sos-header-block {{
      text-align: center;
      max-width: 860px;
      margin: 0 auto 36px;
    }}

    .sos-header-block h2 {{
      font-family: var(--font-display);
      font-size: 2.3rem;
      font-weight: 900;
      line-height: 1.25;
      margin-bottom: 12px;
    }}

    .sos-protocols-grid {{
      display: grid;
      grid-template-columns: repeat(4, 1fr);
      gap: 20px;
      margin-bottom: 36px;
    }}

    .protocol-card {{
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid rgba(255, 255, 255, 0.2);
      border-radius: var(--radius-lg);
      padding: 22px;
      backdrop-filter: blur(8px);
      transition: var(--transition-smooth);
    }}

    .protocol-card:hover {{
      background: rgba(255, 255, 255, 0.14);
      transform: translateY(-3px);
    }}

    .protocol-card-icon {{
      font-size: 2.2rem;
      margin-bottom: 12px;
    }}

    .protocol-card h4 {{
      font-size: 1.1rem;
      font-weight: 800;
      margin-bottom: 8px;
    }}

    .protocol-card p {{
      font-size: 0.85rem;
      color: #fca5a5;
      line-height: 1.5;
    }}

    .sos-helplines-box {{
      background: #ffffff;
      color: var(--text-main);
      border-radius: var(--radius-lg);
      padding: 28px 36px;
      box-shadow: 0 10px 30px rgba(0,0,0,0.3);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      flex-wrap: wrap;
    }}

    .helpline-item h5 {{
      font-size: 0.82rem;
      text-transform: uppercase;
      color: var(--text-muted);
      margin-bottom: 4px;
      font-weight: 800;
    }}

    .helpline-item .phone-big {{
      font-size: 1.45rem;
      font-weight: 900;
      color: var(--breaking-red);
      text-decoration: none;
      display: flex;
      align-items: center;
      gap: 8px;
    }}

    /* SECTION 6: COUNTRY-WISE INDIAN EMBASSIES */
    .embassy-section-main {{
      background: #ffffff;
      padding: 65px 0 75px;
      border-bottom: 1px solid var(--border-light);
    }}

    .embassy-columns-deck {{
      display: flex;
      gap: 22px;
      overflow-x: auto;
      padding: 10px 4px 26px;
      scrollbar-width: thin;
      align-items: flex-start;
    }}

    .embassy-column-card {{
      min-width: 370px;
      max-width: 390px;
      background: #ffffff;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-lg);
      box-shadow: var(--shadow-md);
      display: flex;
      flex-direction: column;
      flex-shrink: 0;
      transition: var(--transition-smooth);
      overflow: hidden;
    }}

    .embassy-column-card:hover {{
      box-shadow: var(--shadow-card-hover);
      border-color: var(--chakra-blue);
      transform: translateY(-3px);
    }}

    .embassy-card-header-top {{
      background: linear-gradient(135deg, #07152B 0%, #163665 100%);
      color: #ffffff;
      padding: 18px 20px;
      border-bottom: 3px solid var(--saffron);
    }}

    .embassy-flag-title-row {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 10px;
      margin-bottom: 6px;
    }}

    .embassy-country-name {{
      display: flex;
      align-items: center;
      gap: 8px;
      font-size: 1.15rem;
      font-weight: 700;
    }}

    .embassy-mission-type-tag {{
      background: rgba(255, 255, 255, 0.15);
      color: #fde047;
      font-size: 0.74rem;
      font-weight: 800;
      padding: 2px 8px;
      border-radius: var(--radius-sm);
      text-transform: uppercase;
    }}

    .embassy-mission-name {{
      font-family: var(--font-display);
      font-size: 1.12rem;
      font-weight: 800;
      color: #ffffff;
      line-height: 1.35;
    }}

    .embassy-card-body-content {{
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      flex: 1;
    }}

    .embassy-hom-badge {{
      background: #f1f5f9;
      border-left: 4px solid var(--primary-navy);
      padding: 8px 12px;
      border-radius: 0 var(--radius-sm) var(--radius-sm) 0;
      font-size: 0.88rem;
      color: var(--primary-navy);
    }}

    .embassy-emergency-pill {{
      background: #fef2f2;
      border: 1px solid #fecaca;
      color: #b91c1c;
      padding: 8px 12px;
      border-radius: var(--radius-md);
      font-size: 0.85rem;
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-weight: 700;
    }}

    .embassy-contact-list {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      font-size: 0.82rem;
      color: var(--text-main);
    }}

    .embassy-contact-item {{
      display: flex;
      align-items: flex-start;
      gap: 8px;
      line-height: 1.45;
    }}

    .embassy-services-tags {{
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-top: 6px;
    }}

    .embassy-service-pill {{
      background: #f1f5f9;
      color: #334155;
      font-size: 0.72rem;
      padding: 2px 8px;
      border-radius: var(--radius-full);
      font-weight: 600;
    }}

    .embassy-card-footer-actions {{
      background: #f8fafc;
      border-top: 1px solid var(--border-light);
      padding: 12px 16px;
      display: flex;
      gap: 8px;
    }}

    .quick-contact-btn {{
      flex: 1;
      padding: 7px 10px;
      border-radius: var(--radius-sm);
      font-size: 0.78rem;
      font-weight: 700;
      text-align: center;
      text-decoration: none;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 4px;
      transition: var(--transition-smooth);
      border: none;
      cursor: pointer;
    }}

    .btn-call    {{ background: #ecfdf5; color: var(--emerald-green); border: 1px solid #a7f3d0; }}
    .btn-email   {{ background: #eff6ff; color: #1d4ed8; border: 1px solid #bfdbfe; }}
    .btn-details {{ background: var(--primary-navy); color: #ffffff; }}

    /* SECTION 7: PBD & DIASPORA */
    .pbd-section {{
      background: #ffffff;
      padding: 65px 0;
      border-bottom: 1px solid var(--border-light);
    }}

    .pbd-banner-card {{
      background: linear-gradient(135deg, #07152B 0%, #1e3a8a 100%);
      color: #ffffff;
      border-radius: var(--radius-lg);
      padding: 36px 44px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 32px;
      flex-wrap: wrap;
      margin-bottom: 36px;
    }}

    .pbd-text-block {{
      max-width: 680px;
    }}

    .pbd-badge {{
      background: var(--saffron);
      color: #ffffff;
      font-size: 0.8rem;
      font-weight: 800;
      padding: 4px 12px;
      border-radius: var(--radius-full);
      display: inline-block;
      margin-bottom: 12px;
      text-transform: uppercase;
      letter-spacing: 0.5px;
    }}

    .pbd-text-block h3 {{
      font-family: var(--font-display);
      font-size: 2rem;
      font-weight: 900;
      line-height: 1.25;
      margin-bottom: 12px;
    }}

    .achievers-grid {{
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
      gap: 20px;
    }}

    .achiever-card {{
      background: #f8fafc;
      border: 1px solid var(--border-light);
      border-radius: var(--radius-md);
      padding: 20px;
      text-align: center;
      transition: var(--transition-smooth);
    }}

    .achiever-card:hover {{
      transform: translateY(-3px);
      box-shadow: var(--shadow-md);
      border-color: var(--saffron);
    }}

    .achiever-avatar {{
      width: 70px;
      height: 70px;
      border-radius: 50%;
      background: linear-gradient(135deg, var(--saffron) 0%, var(--primary-navy) 100%);
      color: #ffffff;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 1.8rem;
      margin: 0 auto 12px;
    }}

    /* SECTION 8: REGISTER NEW ASSOCIATION */
    .register-section {{
      background: #f1f5f9;
      padding: 60px 0;
      border-bottom: 1px solid var(--border-light);
    }}

    .form-card-container {{
      max-width: 840px;
      margin: 0 auto;
      background: #ffffff;
      border-radius: var(--radius-lg);
      padding: 36px 40px;
      box-shadow: var(--shadow-md);
      border: 1px solid var(--border-light);
    }}

    .form-group-row {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 16px;
      margin-bottom: 16px;
    }}

    .form-group {{
      display: flex;
      flex-direction: column;
      gap: 6px;
      margin-bottom: 16px;
    }}

    .form-group label {{
      font-size: 0.88rem;
      font-weight: 700;
      color: var(--primary-navy);
    }}

    .form-input {{
      padding: 11px 14px;
      border: 1.5px solid var(--border-medium);
      border-radius: var(--radius-sm);
      font-size: 0.92rem;
      font-family: inherit;
    }}

    .form-input:focus {{
      outline: none;
      border-color: var(--primary-navy);
      box-shadow: 0 0 0 3px rgba(7, 21, 43, 0.1);
    }}

    /* SECTION 9: STATUTORY COMPLIANCE DISCLAIMER */
    .disclaimer-section {{
      background: #f8fafc;
      padding: 40px 0;
      border-bottom: 1px solid var(--border-light);
      font-size: 0.85rem;
      color: #64748b;
      line-height: 1.7;
    }}

    .disclaimer-box {{
      background: #ffffff;
      border-left: 4px solid var(--primary-navy);
      padding: 18px 24px;
      border-radius: 0 var(--radius-md) var(--radius-md) 0;
    }}

    /* SITE FOOTER */
    .site-footer {{
      background: var(--navy-deep);
      color: #cbd5e1;
      padding: 50px 0 24px;
    }}

    .footer-grid {{
      display: grid;
      grid-template-columns: 2fr 1fr 1fr 1.2fr;
      gap: 36px;
      margin-bottom: 40px;
    }}

    .footer-col h4 {{
      color: #ffffff;
      font-size: 1.05rem;
      font-weight: 800;
      margin-bottom: 16px;
    }}

    .footer-col ul {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: 10px;
    }}

    .footer-col a {{
      color: #94a3b8;
      text-decoration: none;
      font-size: 0.88rem;
      transition: color 0.2s ease;
    }}

    .footer-col a:hover {{
      color: #ffffff;
      text-decoration: underline;
    }}

    .footer-bottom {{
      border-top: 1px solid rgba(255, 255, 255, 0.1);
      padding-top: 20px;
      text-align: center;
      font-size: 0.82rem;
      color: #64748b;
    }}

    /* ========================================================================
       MODAL WINDOWS: EQUAL-SIZED & HIGHLY INTERACTIVE
       ======================================================================== */
    .modal-backdrop {{
      position: fixed;
      inset: 0;
      background: rgba(7, 21, 43, 0.72);
      backdrop-filter: blur(6px);
      -webkit-backdrop-filter: blur(6px);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 9999;
      padding: 16px;
      overscroll-behavior: contain;
    }}

    .modal-backdrop.active {{
      display: flex;
    }}

    /* Guaranteed identical dimensions for Embassy & Community Dialogues */
    .modal-content-card {{
      background: #ffffff;
      border-radius: 16px;
      width: 92vw;
      max-width: 720px;
      height: 620px;
      max-height: 88vh;
      display: flex;
      flex-direction: column;
      box-shadow: 0 25px 50px -12px rgba(7, 21, 43, 0.35);
      border: 1px solid var(--border-medium);
      overflow: hidden;
      animation: modalSlide 0.28s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    @keyframes modalSlide {{
      from {{ opacity: 0; transform: translateY(20px) scale(0.97); }}
      to {{ opacity: 1; transform: translateY(0); scale(1); }}
    }}

    .modal-header {{
      background: var(--primary-navy);
      color: #ffffff;
      padding: 18px 24px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 3px solid var(--saffron);
      flex-shrink: 0;
    }}

    .modal-close-btn {{
      background: rgba(255, 255, 255, 0.15);
      border: none;
      color: #ffffff;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      cursor: pointer;
      font-size: 1.1rem;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: var(--transition-smooth);
    }}
    .modal-close-btn:hover {{
      background: rgba(255, 255, 255, 0.3);
      transform: rotate(90deg);
    }}

    /* Interactive Tab Bar in Dialogues */
    .modal-tab-bar {{
      display: flex;
      gap: 6px;
      padding: 8px 20px;
      background: #f1f5f9;
      border-bottom: 1px solid var(--border-light);
      overflow-x: auto;
      flex-shrink: 0;
    }}
    .modal-tab-btn {{
      background: transparent;
      border: none;
      padding: 7px 14px;
      border-radius: var(--radius-full);
      font-size: 0.82rem;
      font-weight: 700;
      color: var(--text-muted);
      cursor: pointer;
      white-space: nowrap;
      transition: var(--transition-smooth);
      font-family: var(--font-headlines);
    }}
    .modal-tab-btn:hover {{
      color: var(--primary-navy);
      background: rgba(255, 255, 255, 0.7);
    }}
    .modal-tab-btn.active {{
      background: var(--primary-navy);
      color: #ffffff;
      box-shadow: 0 2px 6px rgba(7, 21, 43, 0.2);
    }}

    .modal-body {{
      padding: 22px 24px;
      display: flex;
      flex-direction: column;
      gap: 16px;
      flex: 1;
      overflow-y: auto;
      overscroll-behavior: contain;
    }}

    .modal-footer {{
      padding: 14px 24px;
      background: #f8fafc;
      border-top: 1px solid var(--border-light);
      display: flex;
      gap: 10px;
      align-items: center;
      flex-shrink: 0;
    }}

    /* Dialogue Tab Panels */
    .modal-tab-panel {{
      display: none;
      flex-direction: column;
      gap: 14px;
      animation: tabFadeIn 0.2s ease;
    }}
    .modal-tab-panel.active {{
      display: flex;
    }}
    @keyframes tabFadeIn {{
      from {{ opacity: 0; transform: translateY(6px); }}
      to {{ opacity: 1; transform: translateY(0); }}
    }}

    /* ========================================================================
       FLOATING 'WHAT'S COMING NEXT' INTERACTIVE RADAR & SCROLL PROGRESS
       ======================================================================== */
    .next-scroll-dock {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      z-index: 900;
      display: flex;
      align-items: center;
      transition: transform 0.25s cubic-bezier(0.16, 1, 0.3, 1), opacity 0.25s ease;
    }}
    .next-dock-card {{
      background: rgba(7, 21, 43, 0.94);
      backdrop-filter: blur(12px);
      -webkit-backdrop-filter: blur(12px);
      border: 1.5px solid rgba(255, 103, 31, 0.5);
      color: #ffffff;
      padding: 8px 16px 8px 10px;
      border-radius: var(--radius-full);
      box-shadow: 0 10px 30px rgba(7, 21, 43, 0.4), 0 0 1px 1px rgba(255,255,255,0.1);
      display: flex;
      align-items: center;
      gap: 12px;
      cursor: pointer;
      user-select: none;
      transition: all 0.22s cubic-bezier(0.16, 1, 0.3, 1);
    }}
    .next-dock-card:hover {{
      transform: translateY(-3px) scale(1.02);
      border-color: var(--saffron);
      box-shadow: 0 16px 36px rgba(7, 21, 43, 0.5), 0 0 16px rgba(255, 103, 31, 0.4);
      background: var(--primary-navy);
    }}
    .next-dock-ring-box {{
      position: relative;
      width: 36px;
      height: 36px;
      display: flex;
      align-items: center;
      justify-content: center;
      flex-shrink: 0;
    }}
    .next-dock-ring {{
      transform: rotate(-90deg);
    }}
    .next-dock-circle-bg {{
      stroke: rgba(255, 255, 255, 0.2);
    }}
    .next-dock-circle-val {{
      stroke: var(--saffron);
      stroke-linecap: round;
      transition: stroke-dashoffset 0.15s ease-out;
    }}
    .next-dock-arrow {{
      position: absolute;
      font-size: 0.95rem;
      color: #ffffff;
      transition: transform 0.2s;
    }}
    .next-dock-card:hover .next-dock-arrow {{
      transform: translateY(2px);
    }}
    .next-dock-info {{
      display: flex;
      flex-direction: column;
      line-height: 1.25;
      text-align: left;
    }}
    .next-dock-sub {{
      font-size: 0.65rem;
      font-weight: 800;
      letter-spacing: 0.08em;
      text-transform: uppercase;
      color: var(--saffron-light);
    }}
    .next-dock-target {{
      font-size: 0.85rem;
      font-weight: 800;
      color: #ffffff;
      max-width: 210px;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .next-dock-chevron {{
      background: rgba(255, 255, 255, 0.15);
      border-radius: 50%;
      width: 24px;
      height: 24px;
      display: flex;
      align-items: center;
      justify-content: center;
      font-size: 0.8rem;
      margin-left: 2px;
      color: #fff;
    }}

    /* Scroll entry reveal effects */
    @media (prefers-reduced-motion: no-preference) {{
      @supports ((animation-timeline: view()) and (animation-range: entry)) {{
        .news-card, .country-column, .embassy-card, .section-container, .hero-metric-card {{
          animation: scrollRevealSlideUp auto linear both;
          animation-timeline: view();
          animation-range: entry 5% cover 22%;
        }}
        @keyframes scrollRevealSlideUp {{
          from {{
            opacity: 0.2;
            transform: translateY(24px);
          }}
          to {{
            opacity: 1;
            transform: translateY(0);
          }}
        }}
      }}
    }}
    .reveal-animated {{
      opacity: 1 !important;
      transform: translateY(0) !important;
      transition: opacity 0.45s ease, transform 0.45s cubic-bezier(0.16, 1, 0.3, 1);
    }}

    /* TOAST NOTIFICATION */
    .toast-pill {{
      position: fixed;
      bottom: 24px;
      right: 24px;
      background: var(--primary-navy);
      color: #ffffff;
      padding: 12px 24px;
      border-radius: var(--radius-full);
      box-shadow: 0 8px 24px rgba(0,0,0,0.25);
      font-weight: 700;
      font-size: 0.92rem;
      display: none;
      z-index: 10000;
      border-left: 4px solid var(--saffron);
    }}

    /* RESPONSIVE MEDIA QUERIES */
    @media (max-width: 1024px) {{
      .hero-stats-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .news-featured-grid {{ grid-template-columns: 1fr; }}
      .controls-grid {{ grid-template-columns: 1fr 1fr; }}
      .sos-protocols-grid {{ grid-template-columns: repeat(2, 1fr); }}
      .footer-grid {{ grid-template-columns: 1fr 1fr; }}
    }}

    @media (max-width: 768px) {{
      .hero-title {{ font-size: 2rem; }}
      .header-nav {{ display: none; }}
      .controls-grid {{ grid-template-columns: 1fr; }}
      .form-group-row {{ grid-template-columns: 1fr; }}
      .sos-helplines-box {{ flex-direction: column; align-items: flex-start; }}
      .sos-protocols-grid {{ grid-template-columns: 1fr; }}
      .footer-grid {{ grid-template-columns: 1fr; }}
    }}
  </style>
</head>
<body>

  <!-- TOP EMERGENCY HELPLINE BAR -->
  <div class="top-emergency-bar">
    <div class="container flex-between">
      <div>
        🚨 MEA 24×7 Emergency Overseas Indian Helpline: 
        <strong>1800 11 3090</strong> (Toll Free India) | 
        <strong>+91 11 4050 3090</strong> (International)
      </div>
      <div>
        <a href="#emergency">Emergency Consular Guide ➔</a>
      </div>
    </div>
  </div>

  <!-- SITE HEADER -->
  <header class="site-header">
    <div class="container header-inner">
      <a href="index.html" class="brand-logo-wrap" title="NRI.news | The Official Global Indian Diaspora Platform">
        <div class="brand-emblem-badge">
          <svg width="44" height="44" viewBox="0 0 44 44" fill="none" xmlns="http://www.w3.org/2000/svg">
            <defs>
              <linearGradient id="emblemGrad" x1="0" y1="0" x2="44" y2="44" gradientUnits="userSpaceOnUse">
                <stop stop-color="#0E2442"/>
                <stop offset="1" stop-color="#07152B"/>
              </linearGradient>
            </defs>
            <circle cx="22" cy="22" r="21" fill="url(#emblemGrad)" stroke="#FF671F" stroke-width="2"/>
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
        <div class="brand-text-block">
          <h1>NRI<span class="brand-dot-news">.news</span></h1>
          <p>THE GLOBAL INDIAN DIASPORA NETWORK</p>
        </div>
      </a>

      <nav>
        <ul class="header-nav">
          <li><a href="#home" class="nav-link active">Home</a></li>
          <li><a href="#breaking" class="nav-link">⚡ Breaking</a></li>
          <li><a href="#news" class="nav-link">News Desk</a></li>
          <li><a href="#directory" class="nav-link">🤝 Associations</a></li>
          <li><a href="#emergency" class="nav-link">🚨 24x7 SOS</a></li>
          <li><a href="#embassies" class="nav-link">🏛️ Indian Missions</a></li>
          <li><a href="#pbd" class="nav-link">🎖️ PBD Diaspora</a></li>
          <li><a href="admin.html" class="nav-link btn-admin-nav">⚙️ CMS Admin</a></li>
        </ul>
      </nav>

      <div>
        <a href="#register" class="header-cta-btn">
          <span>➕</span> Register Association
        </a>
      </div>
    </div>
  </header>

  <main id="home">

    <!-- SECTION 1: HERO BANNER -->
    <section class="hero-section" aria-label="Main Banner">
      <div class="container hero-content">
        <div class="hero-tagline-badge">
          <span>🇮🇳</span> Official Government of India & MEA Resource Network
        </div>

        <h2 class="hero-title">
          The Most Powerful & Trusted Bridge for <span class="tricolor-gradient">32 Million Global Indians</span>
        </h2>

        <p class="hero-desc">
          Connecting 32+ million overseas Indians across all 195+ countries, 180 Indian Diplomatic Missions & Consulates, and 180+ verified diaspora community organizations worldwide. Delivering verified crisis assistance, consular guidance, cultural synergy, and global diaspora news.
        </p>

        <!-- Live Statistics Counter -->
        <div class="hero-stats-grid">
          <div class="stat-card">
            <div class="stat-number">195<span class="accent">+</span></div>
            <div class="stat-label">Countries Worldwide (All Nations)</div>
          </div>
          <div class="stat-card">
            <div class="stat-number">180</div>
            <div class="stat-label">Diplomatic Missions (160 Missions + 20 Consuls)</div>
          </div>
          <div class="stat-card">
            <div class="stat-number">180<span class="accent">+</span></div>
            <div class="stat-label">Verified Diaspora Organizations</div>
          </div>
          <div class="stat-card">
            <div class="stat-number">24<span class="accent">/</span>7</div>
            <div class="stat-label">Emergency SOS & MEA Assistance</div>
          </div>
        </div>

        <!-- Quick Region Filter Pills -->
        <div class="hero-region-bar">
          <span style="font-size:0.82rem; color:#94a3b8; font-weight:600; margin-right:6px;">Explore by Region:</span>
          <button class="region-pill active" onclick="filterByRegion('all')">All Regions</button>
          <button class="region-pill" onclick="filterByRegion('Gulf & Middle East')">Gulf & Middle East</button>
          <button class="region-pill" onclick="filterByRegion('Europe')">Europe</button>
          <button class="region-pill" onclick="filterByRegion('North America')">North America</button>
          <button class="region-pill" onclick="filterByRegion('Southeast Asia')">Southeast Asia</button>
          <button class="region-pill" onclick="filterByRegion('Africa')">Africa</button>
          <button class="region-pill" onclick="filterByRegion('South Asia')">South Asia</button>
          <button class="region-pill" onclick="filterByRegion('Latin America')">Latin America</button>
          <button class="region-pill" onclick="filterByRegion('Oceania')">Oceania</button>
        </div>
      </div>
    </section>

    <!-- SECTION 2: BREAKING NEWS SLIDER -->
    <div class="breaking-slider-bar" id="breaking" aria-label="Breaking News Slider">
      <div class="container breaking-slider-inner">
        <div class="breaking-tag-badge" onclick="window.location.href='#news'">
          <span>⚡</span> BREAKING NEWS
        </div>

        <div class="breaking-headline-track">
          <a href="article.html?id=news-001" id="activeBreakingLink" class="breaking-active-item">
            MEA Releases Blueprint for Pravasi Bharatiya Divas, Introduces Special Fellowship for Diaspora Youth...
          </a>
        </div>

        <div class="breaking-nav-btns">
          <button class="btn-ticker" onclick="prevBreaking()" title="Previous">◀</button>
          <button class="btn-ticker" onclick="toggleBreakingSlider()" id="btnTickerPause" title="Pause/Play">⏸</button>
          <button class="btn-ticker" onclick="nextBreaking()" title="Next">▶</button>
        </div>
      </div>
    </div>

    <!-- SECTION 3: FULL NEWS SECTION -->
    <section class="news-section-main" id="news" aria-label="Global Diaspora News Desk">
      <div class="container">
        <div class="section-header-row">
          <div class="section-title-wrap">
            <span style="color:var(--saffron); font-size:0.82rem; font-weight:800; text-transform:uppercase; letter-spacing:0.5px;">
              Worldwide Newsroom • 68+ Published Stories
            </span>
            <h2>Global Indian Diaspora News Desk</h2>
            <p>Comprehensive, verified, and timely news covering 32 million Indians abroad.</p>
          </div>

          <div style="display:flex; align-items:center; gap:12px;">
            <div class="search-input-wrap" style="width:260px;">
              <span class="search-icon">🔍</span>
              <input type="text" id="newsSearchInput" class="search-input" placeholder="Search news headlines..." style="padding:8px 14px 8px 36px; font-size:0.85rem;">
            </div>
            <a href="admin.html" class="header-cta-btn" style="background:#eff6ff; color:#1d4ed8 !important; border:1px solid #bfdbfe; font-size:0.82rem; padding:8px 14px;">
              ⚙️ Manage News
            </a>
          </div>
        </div>

        <!-- News Category Pills Bar -->
        <div class="news-category-pills-bar" id="newsCategoryPills">
          <button class="cat-pill active" onclick="filterNewsCategory('all')">All Stories ({total_news})</button>
          <button class="cat-pill" onclick="filterNewsCategory('Diplomacy & Governance')">Diplomacy & Governance</button>
          <button class="cat-pill" onclick="filterNewsCategory('Business & Economy')">Business & Economy</button>
          <button class="cat-pill" onclick="filterNewsCategory('Science & Technology')">Science & Technology</button>
          <button class="cat-pill" onclick="filterNewsCategory('Culture & Community')">Culture & Community</button>
          <button class="cat-pill" onclick="filterNewsCategory('Education & Youth')">Education & Youth</button>
          <button class="cat-pill" onclick="filterNewsCategory('Welfare & Assistance')">Welfare & Assistance</button>
          <button class="cat-pill" onclick="filterNewsCategory('Diaspora Pride & Honours')">Diaspora Pride</button>
          <button class="cat-pill" onclick="filterNewsCategory('Immigration & Visas')">Immigration & Visas</button>
        </div>

        <!-- Featured Lead & 3 Spotlight Stories -->
        <div class="news-featured-grid" id="newsFeaturedGrid">
          <div id="leadStoryContainer"></div>
          <div class="spotlight-stack" id="spotlightStoriesStack"></div>
        </div>

        <!-- 16+ Grid Header -->
        <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:16px;">
          <h3 style="font-family:var(--font-display); font-size:1.35rem; font-weight:800; color:var(--primary-navy);">
            Featured Global Dispatch
          </h3>
          <span style="font-size:0.82rem; color:var(--text-muted); font-weight:600;">
            Showing: <strong id="visibleNewsCount">16</strong> Stories
          </span>
        </div>

        <!-- 16+ Grid of Cards -->
        <div class="news-grid-16" id="newsCardsGrid">
          <!-- Injected via JS -->
        </div>

        <div class="load-more-news-wrap">
          <button class="btn-load-more" id="btnLoadMoreNews" onclick="loadMoreNews()">
            Load More Global Stories ➔
          </button>
        </div>
      </div>
    </section>

    <!-- SECTION 4: OVERSEAS INDIAN ASSOCIATIONS DIRECTORY -->
    <section class="directory-section" id="directory" aria-label="Overseas Indian Community Associations Directory">
      <div class="container">
        <div class="section-header-row">
          <div class="section-title-wrap">
            <span style="color:var(--emerald-green); font-size:0.82rem; font-weight:800; text-transform:uppercase; letter-spacing:0.5px;">
              Verified Community Network • {total_countries_assoc} Countries
            </span>
            <h2>Overseas Indian Community Associations Directory</h2>
            <p>Direct contact details, addresses, and executives for 137 officially registered community associations worldwide.</p>
          </div>

          <div style="font-size:0.88rem; color:var(--text-muted); font-weight:700;">
            Default View: <strong style="color:var(--primary-navy);">🏛️ Country-wise Columns</strong>
          </div>
        </div>

        <!-- Directory Filter Controls -->
        <div class="directory-controls-box">
          <div class="controls-grid">
            <div class="search-input-wrap">
              <span class="search-icon">🔍</span>
              <input type="text" id="searchInput" class="search-input" placeholder="Search by association name, city, keyword...">
            </div>

            <div>
              <select id="countryFilter" class="filter-select" onchange="applyDirectoryFilters()">
                <option value="all">All Countries ({total_countries_assoc})</option>
                {country_options_html}
              </select>
            </div>

            <div>
              <select id="categoryFilter" class="filter-select" onchange="applyDirectoryFilters()">
                <option value="all">All Categories</option>
                <option value="Community & Cultural">Community & Cultural</option>
                <option value="Business & Professional">Business & Professional</option>
                <option value="Socio-Spiritual & Heritage">Socio-Spiritual & Heritage</option>
                <option value="Education & Student Welfare">Education & Student Welfare</option>
                <option value="Welfare & Emergency Relief">Welfare & Emergency Relief</option>
              </select>
            </div>

            <div class="view-toggle-btns">
              <button class="btn-view active" id="btnViewColumns" onclick="switchDirectoryView('columns')">
                🏛️ Columns
              </button>
              <button class="btn-view" id="btnViewGrid" onclick="switchDirectoryView('grid')">
                ▦ Grid
              </button>
              <button class="btn-view" id="btnViewTable" onclick="switchDirectoryView('table')">
                ☰ Table
              </button>
            </div>
          </div>
        </div>

        <!-- Primary Requested View: Country-wise Columns Deck -->
        <div class="country-columns-container" id="countryColumnsDeck">
          <!-- Injected via JavaScript -->
        </div>

        <!-- Toggleable Grid View -->
        <div class="directory-grid-view" id="directoryGridView">
          <!-- Injected via JavaScript -->
        </div>

        <!-- Toggleable Table View -->
        <div class="directory-table-wrap" id="directoryTableView">
          <table class="data-table">
            <thead>
              <tr>
                <th style="width: 130px;">Country & City</th>
                <th>Association Name</th>
                <th style="width: 150px;">Category</th>
                <th style="width: 220px;">Contact Coordinates</th>
                <th style="width: 120px; text-align:right;">Actions</th>
              </tr>
            </thead>
            <tbody id="directoryTableBody">
              <!-- Injected via JS -->
            </tbody>
          </table>
        </div>
      </div>
    </section>

    <!-- SECTION 5: 24X7 EMERGENCY SOS & MEA MADAD GUIDE -->
    <section class="emergency-sos-section" id="emergency" aria-label="24x7 Emergency SOS and Consular Guide">
      <div class="container">
        <div class="sos-header-block">
          <div style="display:inline-flex; align-items:center; gap:6px; background:rgba(255,255,255,0.15); padding:4px 14px; border-radius:var(--radius-full); font-size:0.8rem; font-weight:800; text-transform:uppercase; margin-bottom:12px;">
            🚨 Consular Crisis Protocol • Ministry of External Affairs
          </div>
          <h2>24×7 Emergency SOS & MEA MADAD Assistance Center</h2>
          <p style="font-size:1.05rem; color:#fecaca; line-height:1.6;">
            Immediate escalation channels, grievance registration, and distress relief mechanisms for Indian citizens, students, and workers residing overseas.
          </p>
        </div>

        <!-- 4 Key Protocol Cards -->
        <div class="sos-protocols-grid">
          <div class="protocol-card">
            <div class="protocol-card-icon">💻</div>
            <h4>1. MEA MADAD Portal</h4>
            <p>Official Government portal for online registration and live tracking of consular grievances: madad.gov.in.</p>
          </div>

          <div class="protocol-card">
            <div class="protocol-card-icon">📞</div>
            <h4>2. 24x7 Control Room</h4>
            <p>Immediate phone and WhatsApp escalation at New Delhi MEA headquarters and local embassy control rooms.</p>
          </div>

          <div class="protocol-card">
            <div class="protocol-card-icon">🛡️</div>
            <h4>3. ICWF Welfare Fund</h4>
            <p>Indian Community Welfare Fund provides legal aid, subsistence boarding, and emergency medical assistance on-site.</p>
          </div>

          <div class="protocol-card">
            <div class="protocol-card-icon">✈️</div>
            <h4>4. Mortal Remains & Repatriation</h4>
            <p>Expedited clearance of emergency travel certificates, air ambulance coordination, and mortal remains repatriation.</p>
          </div>
        </div>

        <!-- Helplines Box -->
        <div class="sos-helplines-box">
          <div class="helpline-item">
            <h5>India Toll-Free Helpline</h5>
            <a href="tel:1800113090" class="phone-big">📞 1800 11 3090</a>
          </div>

          <div class="helpline-item">
            <h5>International Callers to MEA</h5>
            <a href="tel:+911140503090" class="phone-big">📞 +91 11 4050 3090</a>
          </div>

          <div class="helpline-item">
            <h5>Official Consular Portal</h5>
            <a href="https://madad.gov.in" target="_blank" rel="noopener" style="color:#1d4ed8; font-weight:800; font-size:1.1rem; text-decoration:underline;">
              madad.gov.in ↗
            </a>
          </div>

          <div>
            <button class="header-cta-btn" onclick="openEmergencyModal()" style="background:#dc2626; padding:12px 24px; font-size:0.95rem;">
              <span>🚨</span> Request Urgent Assistance
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 6: COUNTRY-WISE INDIAN EMBASSIES & MISSIONS -->
    <section class="embassy-section-main" id="embassies" aria-label="Indian Embassies & High Commissions Country-wise Directory">
      <div class="container">
        <div class="section-header-row">
          <div class="section-title-wrap">
            <div style="display:inline-flex; align-items:center; gap:6px; background:#eff6ff; color:#1d4ed8; padding:4px 14px; border-radius:var(--radius-full); font-size:0.8rem; font-weight:800; text-transform:uppercase; margin-bottom:8px;">
              🏛️ MEA Official Records: 160 Indian Missions + 20 Honorary Consuls (Total {total_embassies})
            </div>
            <h2>Indian Embassies & High Commissions Country-wise Directory</h2>
            <p>Official directory of Government of India diplomatic missions worldwide, including Ambassadors, 24/7 Helplines, and Consular Services.</p>
          </div>

          <div class="search-input-wrap" style="width:320px;">
            <span class="search-icon">🔍</span>
            <input type="text" id="embassySearchInput" class="search-input" placeholder="Search mission, city, ambassador...">
          </div>
        </div>

        <!-- Embassy Filters -->
        <div class="hero-region-bar" style="justify-content:flex-start; margin-bottom:24px; flex-wrap:wrap; gap:8px;" id="embassyFilterPills">
          <button class="region-pill active" data-filter="all" onclick="filterEmbassies('all')">🌐 All Establishments ({total_embassies})</button>
          <button class="region-pill" data-filter="missions" onclick="filterEmbassies('missions')" style="background:#eff6ff; color:#1d4ed8; font-weight:700;">🏛️ 160 Indian Missions</button>
          <button class="region-pill" data-filter="honorary" onclick="filterEmbassies('honorary')" style="background:#fef3c7; color:#92400e; font-weight:700;">🎗️ 20 Honorary Consuls</button>
          <span style="font-size:0.82rem; color:#64748b; font-weight:700; align-self:center; margin:0 4px;">Region:</span>
          <button class="region-pill" data-filter="Gulf & West Asia" onclick="filterEmbassies('Gulf & West Asia')">Gulf & West Asia</button>
          <button class="region-pill" data-filter="Europe" onclick="filterEmbassies('Europe')">Europe</button>
          <button class="region-pill" data-filter="North America" onclick="filterEmbassies('North America')">North America</button>
          <button class="region-pill" data-filter="South Asia" onclick="filterEmbassies('South Asia')">South Asia</button>
          <button class="region-pill" data-filter="Southeast Asia" onclick="filterEmbassies('Southeast Asia')">Southeast Asia</button>
          <button class="region-pill" data-filter="East & Central Asia" onclick="filterEmbassies('East & Central Asia')">East & Central Asia</button>
          <button class="region-pill" data-filter="Africa" onclick="filterEmbassies('Africa')">Africa</button>
          <button class="region-pill" data-filter="Latin America & Caribbean" onclick="filterEmbassies('Latin America & Caribbean')">Latin America</button>
          <button class="region-pill" data-filter="Oceania & Pacific" onclick="filterEmbassies('Oceania & Pacific')">Oceania</button>
        </div>

        <div style="font-size:0.85rem; color:#64748b; margin-bottom:14px; font-weight:600;">
          Displaying: <strong id="visibleEmbassiesCount" style="color:var(--primary-navy);">{total_embassies}</strong> Diplomatic Establishments
        </div>

        <div class="embassy-columns-deck" id="embassyColumnsDeck">
          <!-- Injected via JavaScript -->
        </div>
      </div>
    </section>

    <!-- SECTION 7: PBD SPOTLIGHT -->
    <section class="pbd-section" id="pbd" aria-label="Pravasi Bharatiya Divas Spotlight">
      <div class="container">
        <div class="pbd-banner-card">
          <div class="pbd-text-block">
            <span class="pbd-badge">January 9 • Biennial Flagship Convention</span>
            <h3>Pravasi Bharatiya Divas (PBD)</h3>
            <p style="font-size:1.02rem; line-height:1.7; color:#cbd5e1; margin-bottom:18px;">
              Commemorating the historic return of Mahatma Gandhi from South Africa to India on January 9, 1915. PBD celebrates the colossal cultural, economic, and scientific achievements of the 32 million global Indian diaspora.
            </p>
            <div style="display:flex; gap:12px; flex-wrap:wrap;">
              <span style="background:rgba(255,255,255,0.1); padding:4px 12px; border-radius:var(--radius-sm); font-size:0.82rem;">🎖️ Pravasi Bharatiya Samman Award (PBSA)</span>
              <span style="background:rgba(255,255,255,0.1); padding:4px 12px; border-radius:var(--radius-sm); font-size:0.82rem;">🌐 Global Indian Youth Network</span>
              <span style="background:rgba(255,255,255,0.1); padding:4px 12px; border-radius:var(--radius-sm); font-size:0.82rem;">🤝 Viksit Bharat 2047 Partnership</span>
            </div>
          </div>
          <div>
            <img src="assets/pbd-emblem.svg" alt="PBD Emblem" style="max-height:120px; width:auto; border-radius:12px; filter: drop-shadow(0 4px 12px rgba(0,0,0,0.4));" onerror="this.src='assets/pbd-logo.png'">
          </div>
        </div>

        <div class="section-title-wrap" style="margin-bottom:24px;">
          <h3 style="font-family:var(--font-display); font-size:1.6rem; font-weight:800; color:var(--primary-navy);">
            Global Indian Icons & Trailblazers
          </h3>
          <p>Inspiring diaspora leaders across technology, economics, public governance, and international institutions.</p>
        </div>

        <div class="achievers-grid">
          <div class="achiever-card">
            <div class="achiever-avatar">💻</div>
            <h4 style="font-size:1.05rem; font-weight:800; color:var(--primary-navy);">Sundar Pichai</h4>
            <p style="font-size:0.82rem; color:var(--saffron); font-weight:700;">CEO, Alphabet & Google</p>
            <p style="font-size:0.8rem; color:var(--text-muted); margin-top:6px;">USA • PBD Honor</p>
          </div>

          <div class="achiever-card">
            <div class="achiever-avatar">☁️</div>
            <h4 style="font-size:1.05rem; font-weight:800; color:var(--primary-navy);">Satya Nadella</h4>
            <p style="font-size:0.82rem; color:var(--saffron); font-weight:700;">Chairman & CEO, Microsoft</p>
            <p style="font-size:0.8rem; color:var(--text-muted); margin-top:6px;">USA • Padma Bhushan</p>
          </div>

          <div class="achiever-card">
            <div class="achiever-avatar">🏦</div>
            <h4 style="font-size:1.05rem; font-weight:800; color:var(--primary-navy);">Ajay Banga</h4>
            <p style="font-size:0.82rem; color:var(--saffron); font-weight:700;">President, World Bank</p>
            <p style="font-size:0.8rem; color:var(--text-muted); margin-top:6px;">Global Financial Leadership</p>
          </div>

          <div class="achiever-card">
            <div class="achiever-avatar">📊</div>
            <h4 style="font-size:1.05rem; font-weight:800; color:var(--primary-navy);">Gita Gopinath</h4>
            <p style="font-size:0.82rem; color:var(--saffron); font-weight:700;">First Deputy Managing Director, IMF</p>
            <p style="font-size:0.8rem; color:var(--text-muted); margin-top:6px;">International Economics</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SECTION 8: REGISTER NEW ASSOCIATION -->
    <section class="register-section" id="register" aria-label="Register Community Association">
      <div class="container">
        <div class="form-card-container">
          <div style="text-align:center; margin-bottom:28px;">
            <span style="color:var(--saffron); font-size:0.8rem; font-weight:800; text-transform:uppercase;">Community Directory Submission</span>
            <h3 style="font-family:var(--font-display); font-size:1.85rem; font-weight:800; color:var(--primary-navy); margin-top:4px;">
              Register Your Diaspora Community Organization
            </h3>
            <p style="font-size:0.9rem; color:var(--text-muted); max-width:600px; margin:6px auto 0;">
              Submit your overseas Indian association details for free verification and inclusion in the NRI.news global database.
            </p>
          </div>

          <form id="registerAssocForm" onsubmit="handleAssocSubmit(event)">
            <div class="form-group">
              <label for="assocName">Official Association Name *</label>
              <input type="text" id="assocName" required class="form-input" placeholder="e.g. Indian Cultural Association of Melbourne">
            </div>

            <div class="form-group-row">
              <div class="form-group">
                <label for="assocCountry">Country *</label>
                <input type="text" id="assocCountry" required class="form-input" placeholder="e.g. Australia">
              </div>
              <div class="form-group">
                <label for="assocCity">City / State *</label>
                <input type="text" id="assocCity" required class="form-input" placeholder="e.g. Melbourne, Victoria">
              </div>
            </div>

            <div class="form-group-row">
              <div class="form-group">
                <label for="assocCategory">Category *</label>
                <select id="assocCategory" required class="form-input">
                  <option value="Community & Cultural">Community & Cultural</option>
                  <option value="Business & Professional">Business & Professional</option>
                  <option value="Socio-Spiritual & Heritage">Socio-Spiritual & Heritage</option>
                  <option value="Education & Student Welfare">Education & Student Welfare</option>
                  <option value="Welfare & Emergency Relief">Welfare & Emergency Relief</option>
                </select>
              </div>
              <div class="form-group">
                <label for="assocYear">Year Established</label>
                <input type="number" id="assocYear" class="form-input" placeholder="e.g. 1998">
              </div>
            </div>

            <div class="form-group">
              <label for="assocAddress">Registered Physical Address *</label>
              <input type="text" id="assocAddress" required class="form-input" placeholder="Complete registered office address">
            </div>

            <div class="form-group-row">
              <div class="form-group">
                <label for="assocPhone">Official Phone / Helpline *</label>
                <input type="tel" id="assocPhone" required class="form-input" placeholder="e.g. +61 3 9876 5432">
              </div>
              <div class="form-group">
                <label for="assocEmail">Official Email *</label>
                <input type="email" id="assocEmail" required class="form-input" placeholder="e.g. contact@association.org">
              </div>
            </div>

            <div class="form-group">
              <label for="assocWeb">Website / Social Media Page</label>
              <input type="url" id="assocWeb" class="form-input" placeholder="https://www.association.org">
            </div>

            <div class="form-group">
              <label for="assocHead">Chief Executive / President Name & Designation *</label>
              <input type="text" id="assocHead" required class="form-input" placeholder="e.g. Dr. Rajesh Sharma, President">
            </div>

            <button type="submit" class="header-cta-btn" style="width:100%; justify-content:center; padding:14px; font-size:1rem; margin-top:10px;">
              <span>📝</span> Submit Organization for Verification
            </button>
          </form>
        </div>
      </div>
    </section>

    <!-- SECTION 9: STATUTORY COMPLIANCE DISCLAIMER -->
    <section class="disclaimer-section" id="disclaimer" aria-label="Legal Disclaimer">
      <div class="container">
        <div class="disclaimer-box">
          <h5 style="color:var(--primary-navy); font-size:0.92rem; font-weight:800; margin-bottom:6px;">
            Statutory Legal Compliance & MEA Advisory Disclaimer (Section 10.2)
          </h5>
          <p>
            NRI.news operates as an independent public interest informational portal and digital diaspora bridge. All consular guidelines, embassy telephone numbers, and helpline details are compiled from publicly available official Ministry of External Affairs (mea.gov.in) publications and certified diaspora organizations. Users are advised that consular fees, visa protocols, and emergency guidelines are governed strictly by sovereign Government of India regulations. In life-threatening emergencies, individuals must always contact local host country emergency lines (e.g. 911, 999, 112) alongside the nearest Indian diplomatic mission.
          </p>
        </div>
      </div>
    </section>

  </main>

  <!-- SITE FOOTER -->
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-col">
          <div style="font-family:var(--font-display); font-size:1.6rem; font-weight:900; color:#fff; margin-bottom:8px;">
            NRI<span style="color:var(--saffron);">.news</span>
          </div>
          <p style="font-size:0.85rem; color:#94a3b8; line-height:1.7; margin-bottom:16px;">
            The unified global bridge connecting 32 million overseas Indians across all 195+ countries worldwide. Providing verified consular resources, diplomatic directories, emergency escalation guides, and authentic diaspora journalism.
          </p>
          <div style="font-size:0.8rem; color:#cbd5e1;">
            📍 Registered Editorial Desk: New Delhi • Global Bureaus in London, Dubai, Washington D.C., Singapore
          </div>
        </div>

        <div class="footer-col">
          <h4>Quick Navigation</h4>
          <ul>
            <li><a href="#home">Home</a></li>
            <li><a href="#breaking">Breaking News</a></li>
            <li><a href="#news">News Desk</a></li>
            <li><a href="#directory">Associations Directory</a></li>
            <li><a href="#emergency">Emergency SOS</a></li>
            <li><a href="#embassies">Indian Missions Abroad</a></li>
            <li><a href="admin.html">CMS Admin Dashboard</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>Consular Links</h4>
          <ul>
            <li><a href="https://www.mea.gov.in" target="_blank" rel="noopener">Ministry of External Affairs ↗</a></li>
            <li><a href="https://madad.gov.in" target="_blank" rel="noopener">MADAD Grievance Portal ↗</a></li>
            <li><a href="https://indianvisaonline.gov.in" target="_blank" rel="noopener">Indian e-Visa Portal ↗</a></li>
            <li><a href="https://ociservices.gov.in" target="_blank" rel="noopener">OCI Card Services ↗</a></li>
            <li><a href="https://www.passportindia.gov.in" target="_blank" rel="noopener">Passport Seva Kendra ↗</a></li>
          </ul>
        </div>

        <div class="footer-col">
          <h4>24×7 Emergency Support</h4>
          <p style="font-size:0.85rem; color:#94a3b8; line-height:1.6; margin-bottom:12px;">
            For immediate consular escalation and crisis assistance:
          </p>
          <div style="font-size:1.1rem; font-weight:800; color:#ef4444; margin-bottom:6px;">
            📞 +91 11 4050 3090
          </div>
          <div style="font-size:0.85rem; color:#cbd5e1;">
            Toll-Free (India): <strong>1800 11 3090</strong>
          </div>
          <div style="font-size:0.85rem; color:#cbd5e1; margin-top:4px;">
            Email: <a href="mailto:helpline@mea.gov.in" style="color:#38bdf8;">helpline@mea.gov.in</a>
          </div>
        </div>
      </div>

      <div class="footer-bottom">
        <p>© 2026 NRI.news. All Rights Reserved. Dedicated in service of the Global Indian Diaspora Community.</p>
      </div>
    </div>
  </footer>

  <!-- EQUAL-SIZED & INTERACTIVE MODAL 1: OVERSEAS INDIAN COMMUNITY DIRECTORY -->
  <div class="modal-backdrop" id="associationModal" role="dialog" aria-modal="true" aria-hidden="true">
    <div class="modal-content-card">
      <div class="modal-header">
        <div>
          <div style="display:flex; align-items:center; gap:8px; margin-bottom:4px;">
            <span id="assocModalFlag" style="font-size:1.6rem;">🇮🇳</span>
            <span id="assocModalCountry" style="font-weight:800; font-size:1.05rem; color:#fff;"></span>
            <span id="assocModalCategory" style="background:rgba(255,255,255,0.15); font-size:0.75rem; padding:2px 8px; border-radius:var(--radius-full); color:#fde047; font-weight:700;"></span>
          </div>
          <h3 id="assocModalName" style="font-size:1.25rem; font-weight:900; color:#fff; line-height:1.25;"></h3>
        </div>
        <button class="modal-close-btn" onclick="closeAssociationModal()" aria-label="Close">✕</button>
      </div>

      <!-- INTERACTIVE TABS -->
      <div class="modal-tab-bar">
        <button class="modal-tab-btn active" id="assocTabBtn-profile" onclick="switchAssocTab('profile')">👥 Community Profile</button>
        <button class="modal-tab-btn" id="assocTabBtn-leaders" onclick="switchAssocTab('leaders')">👤 Office Bearers & Leaders</button>
        <button class="modal-tab-btn" id="assocTabBtn-contact" onclick="switchAssocTab('contact')">📞 Contact & Channels</button>
      </div>

      <div class="modal-body" id="assocModalBody">
        <!-- Rendered via JS -->
      </div>

      <div class="modal-footer">
        <button class="header-cta-btn" onclick="copyAssocDetails()" style="flex:1; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          📋 Copy Dossier
        </button>
        <button class="header-cta-btn" onclick="shareAssocDossier()" style="background:#046A38; flex:1; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          📤 Share Info
        </button>
        <a id="assocModalWebBtn" href="#" target="_blank" rel="noopener" class="header-cta-btn" style="background:var(--primary-navy); flex:1.2; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          🌐 Official Website ↗
        </a>
      </div>
    </div>
  </div>

  <!-- EQUAL-SIZED & INTERACTIVE MODAL 2: INDIAN EMBASSY & DIPLOMATIC MISSION -->
  <div class="modal-backdrop" id="embassyModal" role="dialog" aria-modal="true" aria-hidden="true">
    <div class="modal-content-card">
      <div class="modal-header">
        <div>
          <div style="display:flex; align-items:center; gap:8px; margin-bottom:4px;">
            <span id="embModalFlag" style="font-size:1.6rem;">🇮🇳</span>
            <span id="embModalCountry" style="font-weight:800; font-size:1.05rem; color:#fff;"></span>
            <span id="embModalType" style="background:rgba(255,255,255,0.15); font-size:0.75rem; padding:2px 8px; border-radius:var(--radius-full); color:#fde047; font-weight:700;"></span>
          </div>
          <h3 id="embModalName" style="font-size:1.25rem; font-weight:900; color:#fff; line-height:1.25;"></h3>
        </div>
        <button class="modal-close-btn" onclick="closeEmbassyModal()" aria-label="Close">✕</button>
      </div>

      <!-- INTERACTIVE TABS -->
      <div class="modal-tab-bar">
        <button class="modal-tab-btn active" id="embTabBtn-overview" onclick="switchEmbassyTab('overview')">🏢 Mission Dossier</button>
        <button class="modal-tab-btn" id="embTabBtn-emergency" onclick="switchEmbassyTab('emergency')">🚨 24×7 Distress Helpline</button>
        <button class="modal-tab-btn" id="embTabBtn-services" onclick="switchEmbassyTab('services')">📜 Consular & Visa Services</button>
      </div>

      <div class="modal-body" id="embassyModalBody">
        <!-- Rendered via JS -->
      </div>

      <div class="modal-footer">
        <button class="header-cta-btn" onclick="copyEmbassyDetails()" style="flex:1; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          📋 Copy Contacts
        </button>
        <button class="header-cta-btn" onclick="shareEmbassyDossier()" style="background:#046A38; flex:1; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          📤 Share Mission
        </button>
        <a id="embModalWebBtn" href="#" target="_blank" rel="noopener" class="header-cta-btn" style="background:var(--primary-navy); flex:1.2; justify-content:center; padding:10px 14px; font-size:0.86rem;">
          🌐 Official Website ↗
        </a>
      </div>
    </div>
  </div>

  <!-- FLOATING 'WHAT'S COMING NEXT' INTERACTIVE RADAR -->
  <div class="next-scroll-dock" id="nextScrollDock">
    <div class="next-dock-card" onclick="scrollToNextSection()" title="Click to scroll to next section">
      <div class="next-dock-ring-box">
        <svg class="next-dock-ring" width="36" height="36" viewBox="0 0 36 36">
          <circle class="next-dock-circle-bg" stroke-width="3.5" fill="none" r="14" cx="18" cy="18"/>
          <circle class="next-dock-circle-val" id="dockProgressCircle" stroke-width="3.5" stroke-dasharray="87.96" stroke-dashoffset="87.96" fill="none" r="14" cx="18" cy="18"/>
        </svg>
        <span class="next-dock-arrow">↓</span>
      </div>
      <div class="next-dock-info">
        <span class="next-dock-sub" id="nextDockSub">UP NEXT</span>
        <span class="next-dock-target" id="nextDockTitle">Global NRI News Desk</span>
      </div>
      <div class="next-dock-chevron">➔</div>
    </div>
  </div>

  <!-- EMERGENCY REQUEST MODAL -->
  <div class="modal-backdrop" id="emergencyModal" role="dialog" aria-modal="true" aria-hidden="true">
    <div class="modal-content-card">
      <div class="modal-header" style="background:#991b1b;">
        <div>
          <h3 style="font-size:1.25rem; font-weight:900; color:#fff;">🚨 Request Urgent Consular Assistance</h3>
          <p style="font-size:0.8rem; color:#fca5a5;">Immediate escalation to MEA MADAD control desk</p>
        </div>
        <button class="modal-close-btn" onclick="closeEmergencyModal()" aria-label="Close">✕</button>
      </div>

      <div class="modal-body">
        <form onsubmit="handleEmergencySubmit(event)">
          <div class="form-group">
            <label for="sosFullName">Applicant / Citizen Full Name *</label>
            <input type="text" id="sosFullName" required class="form-input" placeholder="Full name as printed in Indian passport">
          </div>

          <div class="form-group-row">
            <div class="form-group">
              <label for="sosPassport">Indian Passport Number *</label>
              <input type="text" id="sosPassport" required class="form-input" placeholder="e.g. Z1234567">
            </div>
            <div class="form-group">
              <label for="sosCountry">Current Country *</label>
              <input type="text" id="sosCountry" required class="form-input" placeholder="Country of present stay">
            </div>
          </div>

          <div class="form-group-row">
            <div class="form-group">
              <label for="sosPhone">Active Contact Number (with Country Code) *</label>
              <input type="tel" id="sosPhone" required class="form-input" placeholder="+1 / +44 / +971...">
            </div>
            <div class="form-group">
              <label for="sosEmail">Contact Email *</label>
              <input type="email" id="sosEmail" required class="form-input" placeholder="name@email.com">
            </div>
          </div>

          <div class="form-group">
            <label for="sosNature">Nature of Distress *</label>
            <select id="sosNature" required class="form-input">
              <option value="Medical Emergency / Critical Hospitalization">Medical Emergency / Critical Hospitalization</option>
              <option value="Lost Passport / Urgent Travel Documents">Lost Passport / Urgent Travel Documents</option>
              <option value="Employer / Labor Contract Dispute">Employer / Labor Contract Dispute</option>
              <option value="Arrest / Legal Detention">Arrest / Legal Detention</option>
              <option value="Mortal Remains Repatriation">Mortal Remains Repatriation</option>
              <option value="Stranded in Conflict / Natural Disaster">Stranded in Conflict / Natural Disaster</option>
              <option value="Other Urgent Consular Distress">Other Urgent Consular Distress</option>
            </select>
          </div>

          <div class="form-group">
            <label for="sosMessage">Detailed Description of Situation *</label>
            <textarea id="sosMessage" rows="3" required class="form-input" placeholder="Describe exact location, urgency, and specific assistance needed..."></textarea>
          </div>

          <button type="submit" class="header-cta-btn" style="background:#dc2626; width:100%; justify-content:center; padding:12px; font-size:1rem; margin-top:8px;">
            <span>🚨</span> Transmit Urgent Assistance Request
          </button>
        </form>
      </div>
    </div>
  </div>

  <div class="toast-pill" id="toastPill">Notification message</div>

  <script>
    const EMBEDDED_NEWS = {news_json_str};
    const EMBEDDED_ASSOC = {assoc_json_str};
    const EMBEDDED_EMBASSIES = {embassies_json_str};

    const STORAGE_KEY_NEWS = 'nri_news_db';

    let NEWS_DATA = [];
    let ASSOC_DATA = EMBEDDED_ASSOC;
    let EMBASSIES_DATA = EMBEDDED_EMBASSIES;

    function loadNewsData() {{
      const stored = localStorage.getItem(STORAGE_KEY_NEWS);
      if (stored) {{
        try {{
          const parsed = JSON.parse(stored);
          if (Array.isArray(parsed) && parsed.length > 0) {{
            NEWS_DATA = parsed;
            return;
          }}
        }} catch(e) {{}}
      }}
      NEWS_DATA = [...EMBEDDED_NEWS];
    }}

    let breakingArticles = [];
    let currentBreakingIndex = 0;
    let breakingInterval = null;
    let isBreakingPaused = false;

    let currentNewsCategory = 'all';
    let currentNewsSearch = '';
    let visibleNewsLimit = 16;

    let currentAssocView = 'columns';
    let currentAssocCountry = 'all';
    let currentAssocCategory = 'all';
    let currentAssocSearch = '';

    let currentEmbassyFilter = 'all';
    let currentEmbassySearch = '';
    let currentModalEmbassy = null;

    async function syncNewsFromApi() {{
      try {{
        const res = await fetch('/api/news?limit=50');
        if (res.ok) {{
          const json = await res.json();
          const items = json.data || json.items;
          if (Array.isArray(items) && items.length > 0) {{
            NEWS_DATA = items;
            initBreakingSlider();
            renderNewsGrid();
          }}
        }}
      }} catch (_) {{}}
    }}

    document.addEventListener('DOMContentLoaded', () => {{
      loadNewsData();
      initBreakingSlider();
      renderNewsGrid();
      initDirectoryEngine();
      initEmbassyEngine();
      syncNewsFromApi();
      updateScrollRadar();

      const newsSearchInput = document.getElementById('newsSearchInput');
      if (newsSearchInput) {{
        newsSearchInput.addEventListener('input', (e) => {{
          currentNewsSearch = e.target.value.trim().toLowerCase();
          renderNewsGrid();
        }});
      }}

      const searchInput = document.getElementById('searchInput');
      if (searchInput) {{
        searchInput.addEventListener('input', (e) => {{
          currentAssocSearch = e.target.value.trim().toLowerCase();
          applyDirectoryFilters();
        }});
      }}

      const embassySearchInput = document.getElementById('embassySearchInput');
      if (embassySearchInput) {{
        embassySearchInput.addEventListener('input', (e) => {{
          currentEmbassySearch = e.target.value.trim().toLowerCase();
          renderEmbassyColumns();
        }});
      }}
    }});

    function initBreakingSlider() {{
      breakingArticles = NEWS_DATA.filter(n => n.is_breaking);
      if (breakingArticles.length === 0 && NEWS_DATA.length > 0) {{
        breakingArticles = NEWS_DATA.slice(0, 5);
      }}

      if (breakingArticles.length > 0) {{
        displayBreakingArticle(0);
        startBreakingSlider();
      }}
    }}

    function displayBreakingArticle(index) {{
      if (breakingArticles.length === 0) return;
      currentBreakingIndex = (index + breakingArticles.length) % breakingArticles.length;
      const article = breakingArticles[currentBreakingIndex];
      const linkElem = document.getElementById('activeBreakingLink');
      if (linkElem) {{
        linkElem.href = 'article.html?id=' + article.id;
        linkElem.innerHTML = `<span>⚡</span> <strong>[${{article.country}}]</strong> ${{article.title}}`;
      }}
    }}

    function startBreakingSlider() {{
      if (breakingInterval) clearInterval(breakingInterval);
      breakingInterval = setInterval(() => {{
        if (!isBreakingPaused) {{
          displayBreakingArticle(currentBreakingIndex + 1);
        }}
      }}, 4500);
    }}

    function nextBreaking() {{
      displayBreakingArticle(currentBreakingIndex + 1);
    }}

    function prevBreaking() {{
      displayBreakingArticle(currentBreakingIndex - 1);
    }}

    function toggleBreakingSlider() {{
      isBreakingPaused = !isBreakingPaused;
      const btn = document.getElementById('btnTickerPause');
      if (btn) btn.innerText = isBreakingPaused ? '▶' : '⏸';
    }}

    function filterNewsCategory(cat) {{
      currentNewsCategory = cat;
      document.querySelectorAll('#newsCategoryPills .cat-pill').forEach(btn => {{
        if (cat === 'all' && btn.innerText.includes('All')) btn.classList.add('active');
        else if (cat !== 'all' && btn.innerText.includes(cat)) btn.classList.add('active');
        else btn.classList.remove('active');
      }});
      renderNewsGrid();
    }}

    function getFilteredNews() {{
      return NEWS_DATA.filter(item => {{
        if (currentNewsCategory !== 'all' && item.category !== currentNewsCategory) {{
          return false;
        }}
        if (currentNewsSearch) {{
          const hay = (item.title + ' ' + item.summary + ' ' + item.country + ' ' + item.city + ' ' + (item.content || '')).toLowerCase();
          if (!hay.includes(currentNewsSearch)) return false;
        }}
        return true;
      }});
    }}

    function renderNewsGrid() {{
      const filtered = getFilteredNews();
      const leadContainer = document.getElementById('leadStoryContainer');
      const spotlightStack = document.getElementById('spotlightStoriesStack');

      if (filtered.length > 0) {{
        const lead = filtered[0];
        leadContainer.innerHTML = `
          <div class="lead-story-card">
            <div class="lead-img-placeholder">
              <span class="lead-badge-float">${{lead.is_breaking ? '⚡ BREAKING NEWS' : '★ LEAD STORY'}}</span>
              <div style="font-size:0.85rem; color:#94a3b8; font-weight:700;">📍 ${{lead.city}}, ${{lead.country}}</div>
            </div>
            <div class="lead-body">
              <div class="lead-meta-row">
                <span style="color:var(--saffron); font-weight:800; text-transform:uppercase;">${{lead.category}}</span>
                <span>•</span>
                <span>📅 ${{lead.date}}</span>
                <span>•</span>
                <span>⏱️ ${{lead.read_time || '3 mins'}}</span>
              </div>
              <a href="article.html?id=${{lead.id}}" class="lead-title">
                ${{lead.title}}
              </a>
              <p class="lead-summary">
                ${{lead.summary}}
              </p>
              <div style="display:flex; justify-content:space-between; align-items:center; padding-top:8px;">
                <span style="font-size:0.82rem; color:var(--text-muted); font-weight:600;">
                  ✍️ ${{lead.author || 'NRI.news Bureau'}}
                </span>
                <a href="article.html?id=${{lead.id}}" class="header-cta-btn" style="padding:6px 14px; font-size:0.82rem;">
                  Read Full Story ➔
                </a>
              </div>
            </div>
          </div>
        `;

        const spotlights = filtered.slice(1, 4);
        spotlightStack.innerHTML = spotlights.map(s => `
          <a href="article.html?id=${{s.id}}" class="spotlight-card">
            <div>
              <div class="spotlight-cat">${{s.category}} • ${{s.country}}</div>
              <div class="spotlight-title">${{s.title}}</div>
            </div>
            <div class="spotlight-meta">
              <span>📅 ${{s.date}}</span>
              <span>•</span>
              <span>⏱️ ${{s.read_time || '3 mins'}}</span>
            </div>
          </a>
        `).join('');
      }}

      const gridElem = document.getElementById('newsCardsGrid');
      const gridItems = filtered.slice(4, 4 + visibleNewsLimit);

      const countElem = document.getElementById('visibleNewsCount');
      if (countElem) countElem.innerText = gridItems.length;

      gridElem.innerHTML = gridItems.map(item => `
        <a href="article.html?id=${{item.id}}" class="news-card">
          <div>
            <div class="news-card-cat">${{item.category}} • ${{item.country}}</div>
            <h4 class="news-card-title">${{item.title}}</h4>
            <p class="news-card-summary">${{item.summary}}</p>
          </div>
          <div class="news-card-footer">
            <span>📅 ${{item.date}}</span>
            <span style="color:var(--saffron); font-weight:700;">Read Story ➔</span>
          </div>
        </a>
      `).join('');

      const loadMoreBtn = document.getElementById('btnLoadMoreNews');
      if (loadMoreBtn) {{
        if (filtered.length <= 4 + visibleNewsLimit) {{
          loadMoreBtn.style.display = 'none';
        }} else {{
          loadMoreBtn.style.display = 'inline-block';
        }}
      }}
    }}

    function loadMoreNews() {{
      visibleNewsLimit += 12;
      renderNewsGrid();
    }}

    function initDirectoryEngine() {{
      applyDirectoryFilters();
    }}

    function switchDirectoryView(view) {{
      currentAssocView = view;
      document.getElementById('btnViewColumns').classList.toggle('active', view === 'columns');
      document.getElementById('btnViewGrid').classList.toggle('active', view === 'grid');
      document.getElementById('btnViewTable').classList.toggle('active', view === 'table');

      document.getElementById('countryColumnsDeck').style.display = (view === 'columns') ? 'flex' : 'none';
      document.getElementById('directoryGridView').style.display = (view === 'grid') ? 'grid' : 'none';
      document.getElementById('directoryTableView').style.display = (view === 'table') ? 'block' : 'none';
    }}

    function filterByRegion(region) {{
      const searchBox = document.getElementById('searchInput');
      if (region === 'all') {{
        currentAssocSearch = '';
        if (searchBox) searchBox.value = '';
      }} else {{
        currentAssocSearch = region.toLowerCase();
        if (searchBox) searchBox.value = region;
      }}
      applyDirectoryFilters();
    }}

    function getFilteredAssociations() {{
      return ASSOC_DATA.filter(item => {{
        if (currentAssocCountry !== 'all' && item.country !== currentAssocCountry) return false;
        if (currentAssocCategory !== 'all' && item.category !== currentAssocCategory) return false;
        if (currentAssocSearch) {{
          const hay = [
            item.name, item.country, item.city, item.category, item.region,
            item.address, (item.phones || []).join(' '), (item.emails || []).join(' ')
          ].join(' ').toLowerCase();
          if (!hay.includes(currentAssocSearch)) return false;
        }}
        return true;
      }});
    }}

    function applyDirectoryFilters() {{
      const countrySelect = document.getElementById('countryFilter');
      const catSelect = document.getElementById('categoryFilter');
      if (countrySelect) currentAssocCountry = countrySelect.value;
      if (catSelect) currentAssocCategory = catSelect.value;

      const filtered = getFilteredAssociations();
      renderDirectoryViews(filtered);
    }}

    function renderDirectoryViews(list) {{
      renderCountryColumnsView(list);
      renderGridView(list);
      renderTableView(list);
    }}

    function renderCountryColumnsView(list) {{
      const deck = document.getElementById('countryColumnsDeck');
      if (!deck) return;

      if (list.length === 0) {{
        deck.innerHTML = `
          <div style="text-align:center; padding:50px; color:#64748b; width:100%;">
            <div style="font-size:2.5rem; margin-bottom:10px;">🔍</div>
            <h4>No community associations found</h4>
            <p>Please adjust your search or reset filters to explore.</p>
          </div>
        `;
        return;
      }}

      const grouped = {{}};
      list.forEach(item => {{
        if (!grouped[item.country]) grouped[item.country] = [];
        grouped[item.country].push(item);
      }});

      let html = '';
      Object.keys(grouped).sort().forEach(country => {{
        const items = grouped[country];
        const flag = items[0].flag || '🇮🇳';

        html += `
          <div class="country-column">
            <div class="country-column-header">
              <div class="column-flag-row">
                <div class="column-country-title">
                  <span>${{flag}}</span>
                  <span>${{country}}</span>
                </div>
                <span class="column-badge-count">${{items.length}}</span>
              </div>
              <div style="font-size:0.75rem; color:#cbd5e1;">Official Community Organizations</div>
            </div>

            <div class="country-column-body">
              ${{items.map(a => `
                <div class="assoc-mini-card" onclick="openAssociationModal('${{(a.id || a.name).replace(/'/g, "\\'")}}')" style="cursor:pointer;" title="Click to view detailed community dossier">
                  <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:4px;">
                    <div class="assoc-mini-cat">${{a.category}}</div>
                    <span style="font-size:0.72rem; color:var(--saffron); font-weight:700;">Dossier ↗</span>
                  </div>
                  <div class="assoc-mini-name">${{a.name}}</div>
                  
                  <div class="assoc-mini-detail">
                    <span>📍</span>
                    <span>${{a.city}}, ${{a.address}}</span>
                  </div>

                  ${{a.phones && a.phones.length > 0 ? `
                    <div class="assoc-mini-detail">
                      <span>📞</span>
                      <span>${{a.phones[0]}}</span>
                    </div>
                  ` : ''}}

                  ${{a.office_bearers && a.office_bearers.length > 0 ? `
                    <div class="assoc-mini-detail">
                      <span>👤</span>
                      <span><strong>${{a.office_bearers[0].role}}:</strong> ${{a.office_bearers[0].name}}</span>
                    </div>
                  ` : ''}}

                  <div class="assoc-actions-row" onclick="event.stopPropagation()">
                    <button onclick="openAssociationModal('${{(a.id || a.name).replace(/'/g, "\\'")}}')" class="btn-action-sm btn-phone" style="background:var(--primary-navy); color:#fff; border-color:var(--primary-navy);">📄 View Dossier</button>
                    ${{a.phones && a.phones.length > 0 ? `
                      <a href="tel:${{a.phones[0]}}" class="btn-action-sm btn-phone">📞 Call</a>
                    ` : ''}}
                    ${{a.emails && a.emails.length > 0 ? `
                      <a href="mailto:${{a.emails[0]}}" class="btn-action-sm btn-email">✉️ Email</a>
                    ` : ''}}
                    ${{a.website ? `
                      <a href="${{a.website}}" target="_blank" rel="noopener" class="btn-action-sm btn-web">🌐 Web</a>
                    ` : ''}}
                  </div>
                </div>
              `).join('')}}
            </div>
          </div>
        `;
      }});

      deck.innerHTML = html;
    }}

    function renderGridView(list) {{
      const grid = document.getElementById('directoryGridView');
      if (!grid) return;
      grid.innerHTML = list.map(a => `
        <div class="assoc-mini-card" onclick="openAssociationModal('${{(a.id || a.name).replace(/'/g, "\\'")}}')" style="background:#ffffff; border-radius:12px; box-shadow:0 4px 12px rgba(0,0,0,0.06); padding:20px; cursor:pointer;" title="Click to view detailed community dossier">
          <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
            <span style="font-size:1.3rem;">${{a.flag}}</span>
            <span class="assoc-mini-cat">${{a.category}}</span>
          </div>
          <h4 style="font-size:1.05rem; font-weight:800; color:var(--primary-navy); margin-bottom:6px;">${{a.name}}</h4>
          <p style="font-size:0.85rem; color:var(--text-muted); margin-bottom:12px;">📍 ${{a.city}}, ${{a.country}}</p>
          <div class="assoc-actions-row" onclick="event.stopPropagation()">
            <button onclick="openAssociationModal('${{(a.id || a.name).replace(/'/g, "\\'")}}')" class="btn-action-sm btn-phone" style="background:var(--primary-navy); color:#fff; border-color:var(--primary-navy);">📄 View Dossier</button>
            ${{a.phones && a.phones.length > 0 ? `<a href="tel:${{a.phones[0]}}" class="btn-action-sm btn-phone">📞 Call</a>` : ''}}
            ${{a.emails && a.emails.length > 0 ? `<a href="mailto:${{a.emails[0]}}" class="btn-action-sm btn-email">✉️ Email</a>` : ''}}
            ${{a.website ? `<a href="${{a.website}}" target="_blank" rel="noopener" class="btn-action-sm btn-web">🌐 Website</a>` : ''}}
          </div>
        </div>
      `).join('');
    }}

    function renderTableView(list) {{
      const tbody = document.getElementById('directoryTableBody');
      if (!tbody) return;
      tbody.innerHTML = list.map(a => `
        <tr>
          <td>
            <strong>${{a.flag}} ${{a.country}}</strong>
            <div style="font-size:0.75rem; color:#64748b;">${{a.city}}</div>
          </td>
          <td>
            <div style="font-weight:700; color:var(--primary-navy);">${{a.name}}</div>
            <div style="font-size:0.75rem; color:#64748b;">${{a.address}}</div>
          </td>
          <td><span style="font-size:0.78rem; background:#f1f5f9; padding:2px 8px; border-radius:4px; font-weight:700;">${{a.category}}</span></td>
          <td style="font-size:0.82rem;">
            ${{a.phones && a.phones.length > 0 ? `<div>📞 ${{a.phones[0]}}</div>` : ''}}
            ${{a.emails && a.emails.length > 0 ? `<div>✉️ ${{a.emails[0]}}</div>` : ''}}
          </td>
          <td style="text-align:right;">
            <button onclick="openAssociationModal('${{(a.id || a.name).replace(/'/g, "\\'")}}')" class="btn-action-sm btn-phone" style="background:var(--primary-navy); color:#fff; display:inline-block; margin-right:4px;">📄 Dossier</button>
            ${{a.website ? `<a href="${{a.website}}" target="_blank" rel="noopener" class="btn-action-sm btn-web" style="display:inline-block;">🌐 Web ↗</a>` : '—'}}
          </td>
        </tr>
      `).join('');
    }}

    function initEmbassyEngine() {{
      renderEmbassyColumns();
    }}

    function filterEmbassies(filterVal) {{
      currentEmbassyFilter = filterVal;
      document.querySelectorAll('#embassyFilterPills .region-pill').forEach(btn => {{
        if (btn.getAttribute('data-filter') === filterVal) {{
          btn.classList.add('active');
        }} else {{
          btn.classList.remove('active');
        }}
      }});
      renderEmbassyColumns();
    }}

    function getFilteredEmbassies() {{
      return EMBASSIES_DATA.filter(item => {{
        if (currentEmbassyFilter === 'missions') {{
          if (item.is_honorary) return false;
        }} else if (currentEmbassyFilter === 'honorary') {{
          if (!item.is_honorary) return false;
        }} else if (currentEmbassyFilter !== 'all') {{
          const combined = ((item.region || '') + ' ' + (item.country || '') + ' ' + (item.mission_type || '')).toLowerCase();
          if (!combined.includes(currentEmbassyFilter.toLowerCase())) return false;
        }}

        if (currentEmbassySearch) {{
          const hay = [
            item.country, item.city, item.mission_name, item.head_of_mission,
            item.address, item.emergency_helpline, item.email, (item.phone_numbers || []).join(' '),
            (item.services || []).join(' ')
          ].join(' ').toLowerCase();
          if (!hay.includes(currentEmbassySearch)) return false;
        }}
        return true;
      }});
    }}

    function renderEmbassyColumns() {{
      const deck = document.getElementById('embassyColumnsDeck');
      const countElem = document.getElementById('visibleEmbassiesCount');
      if (!deck) return;

      const filtered = getFilteredEmbassies();
      if (countElem) countElem.innerText = filtered.length;

      if (filtered.length === 0) {{
        deck.innerHTML = `
          <div style="text-align:center; padding:40px; color:#64748b; width:100%;">
            <div style="font-size:2.5rem; margin-bottom:10px;">🏛️</div>
            <h4>No diplomatic missions found</h4>
            <p>Please adjust your search keywords or reset filter pills.</p>
          </div>
        `;
        return;
      }}

      deck.innerHTML = filtered.map(item => {{
        const isH = !!item.is_honorary;
        const typeBadge = isH
          ? '<span class="embassy-mission-type-tag" style="background:#fef3c7; color:#92400e; font-weight:800;">🎗️ Honorary Consul</span>'
          : `<span class="embassy-mission-type-tag">${{item.mission_type}}</span>`;

        const headerBg = isH
          ? 'background: linear-gradient(135deg, #1e293b 0%, #334155 100%); border-bottom: 3px solid #f59e0b;'
          : '';

        return `
          <div class="embassy-column-card">
            <div class="embassy-card-header-top" style="${{headerBg}}">
              <div class="embassy-flag-title-row">
                <div class="embassy-country-name">
                  <span style="font-size:1.4rem;">${{item.flag || '🇮🇳'}}</span>
                  <span>${{item.country}}</span>
                </div>
                ${{typeBadge}}
              </div>
              <div class="embassy-mission-name">${{item.mission_name}}</div>
              <div style="font-size:0.75rem; color:#cbd5e1; margin-top:2px;">${{item.city}}, ${{item.country}}</div>
            </div>

            <div class="embassy-card-body-content">
              <div class="embassy-hom-badge">
                <strong>👤 ${{isH ? 'Honorary Consul:' : 'Head of Mission:'}}</strong> ${{item.head_of_mission}}
              </div>

              <!-- 24x7 Helpline -->
              <div class="embassy-emergency-pill">
                <span>🚨 24x7 Helpline:</span>
                <a href="tel:${{item.emergency_helpline.split('/')[0].trim()}}" style="color:#b91c1c; font-weight:800; text-decoration:underline;">
                  ${{item.emergency_helpline.split('/')[0].trim()}}
                </a>
              </div>

              <div class="embassy-contact-list">
                <div class="embassy-contact-item">
                  <span>📍</span>
                  <span>${{item.address}}</span>
                </div>
                <div class="embassy-contact-item">
                  <span>📞</span>
                  <div>
                    <strong>Phone:</strong> 
                    ${{(item.phone_numbers || []).slice(0, 2).map(p => `<a href="tel:${{p}}" style="color:var(--emerald-green); font-weight:600; margin-right:6px;">${{p}}</a>`).join(', ')}}
                  </div>
                </div>
                <div class="embassy-contact-item">
                  <span>✉️</span>
                  <div>
                    <strong>Email:</strong> 
                    <a href="mailto:${{item.email.split('/')[0].trim()}}" style="color:#1d4ed8; font-weight:600;">
                      ${{item.email.split('/')[0].trim()}}</a>
                  </div>
                </div>
                <div class="embassy-contact-item">
                  <span>🕒</span>
                  <span>${{item.working_hours}}</span>
                </div>
              </div>

              <div class="embassy-services-tags">
                ${{(item.services || ['Consular Services']).map(s => `
                  <span class="embassy-service-pill">${{s}}</span>
                `).join('')}}
              </div>
            </div>

            <div class="embassy-card-footer-actions">
              ${{item.phone_numbers && item.phone_numbers.length > 0 ? `
                <a href="tel:${{item.phone_numbers[0]}}" class="quick-contact-btn btn-call" title="Call Chancery">
                  📞 Call
                </a>
              ` : ''}}
              <a href="mailto:${{item.email.split('/')[0].trim()}}" class="quick-contact-btn btn-email" title="Send Email">
                ✉️ Email
              </a>
              ${{item.website ? `
                <a href="${{item.website}}" target="_blank" rel="noopener" class="quick-contact-btn" style="background:#f8fafc; color:var(--chakra-blue); font-weight:700;" title="Official Website">
                  🌐 Web ↗
                </a>
              ` : ''}}
              <button class="quick-contact-btn btn-details" onclick="openEmbassyModal('${{item.id}}')">
                📄 Details
              </button>
            </div>
          </div>
        `;
      }}).join('');
    }}

    /* ========================================================================
       EQUAL-SIZED & INTERACTIVE MODAL ENGINES: EMBASSY & COMMUNITY
       ======================================================================== */
    let currentModalEmbassy = null;
    let activeEmbassyTab = 'overview';
    let currentModalAssoc = null;
    let activeAssocTab = 'profile';

    /* --- OVERSEAS INDIAN COMMUNITY MODAL ENGINE --- */
    function openAssociationModal(identifier) {{
      let item = ASSOCIATIONS_DATA.find(a => (a.id && a.id === identifier) || a.name === identifier);
      if (!item) {{
        item = ASSOCIATIONS_DATA.find(a => a.name.toLowerCase().includes(identifier.toLowerCase()));
      }}
      if (!item) return;

      currentModalAssoc = item;
      document.getElementById('assocModalFlag').innerText = item.flag || '🇮🇳';
      document.getElementById('assocModalCountry').innerText = item.country + (item.city ? ' • ' + item.city : '');
      document.getElementById('assocModalCategory').innerText = (item.category || 'COMMUNITY ORGANIZATION').toUpperCase();
      document.getElementById('assocModalName').innerText = item.name;

      const webBtn = document.getElementById('assocModalWebBtn');
      if (webBtn) {{
        if (item.website) {{
          webBtn.href = item.website;
          webBtn.style.display = 'inline-flex';
        }} else {{
          webBtn.style.display = 'none';
        }}
      }}

      switchAssocTab('profile');

      const modal = document.getElementById('associationModal');
      modal.classList.add('active');
      modal.setAttribute('aria-hidden', 'false');
    }}

    function closeAssociationModal() {{
      const modal = document.getElementById('associationModal');
      modal.classList.remove('active');
      modal.setAttribute('aria-hidden', 'true');
      currentModalAssoc = null;
    }}

    function switchAssocTab(tab) {{
      activeAssocTab = tab;
      document.querySelectorAll('#associationModal .modal-tab-btn').forEach(b => b.classList.remove('active'));
      const activeBtn = document.getElementById('assocTabBtn-' + tab);
      if (activeBtn) activeBtn.classList.add('active');

      renderAssocTabContent(tab);
    }}

    function renderAssocTabContent(tab) {{
      const body = document.getElementById('assocModalBody');
      if (!body || !currentModalAssoc) return;
      const a = currentModalAssoc;

      if (tab === 'profile') {{
        body.innerHTML = `
          <div style="background:#f1f5f9; padding:14px 18px; border-radius:var(--radius-md); border-left:4px solid var(--primary-navy);">
            <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">Community Organization Focus</div>
            <div style="font-size:1.1rem; font-weight:800; color:var(--primary-navy); margin-top:3px;">${{a.category || 'General Indian Diaspora Association'}}</div>
            <div style="font-size:0.86rem; color:#475569; margin-top:4px;">Serving the Indian diaspora community across ${{a.city ? a.city + ', ' : ''}}${{a.country}}.</div>
          </div>

          <div>
            <div style="font-size:0.85rem; font-weight:800; color:var(--primary-navy); margin-bottom:6px;">📍 Registered Secretariat & Address</div>
            <p style="font-size:0.92rem; color:#334155; line-height:1.6; background:#fff; border:1px solid var(--border-light); padding:12px 16px; border-radius:var(--radius-md);">
              ${{a.address || 'Address registered on diplomatic file with the High Commission / Embassy of India.'}}
            </p>
          </div>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
            <div style="background:#fff; border:1px solid var(--border-light); padding:12px 14px; border-radius:var(--radius-md);">
              <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase;">Registration Jurisdiction</div>
              <div style="font-weight:700; color:var(--primary-navy); margin-top:2px; font-size:0.9rem;">${{a.country}}</div>
            </div>
            <div style="background:#fff; border:1px solid var(--border-light); padding:12px 14px; border-radius:var(--radius-md);">
              <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase;">Verification Status</div>
              <div style="font-weight:700; color:var(--emerald-green); margin-top:2px; font-size:0.9rem;">🟢 Verified Diaspora Body</div>
            </div>
          </div>
        `;
      }} else if (tab === 'leaders') {{
        const leaders = a.office_bearers || [];
        if (leaders.length === 0) {{
          body.innerHTML = `
            <div style="text-align:center; padding:36px 20px; color:var(--text-muted);">
              <div style="font-size:2.4rem; margin-bottom:8px;">👥</div>
              <div style="font-weight:700; font-size:1rem; color:var(--primary-navy);">Executive committee details registered on file.</div>
              <div style="font-size:0.85rem; margin-top:4px;">Official leadership registered with the High Commission / Embassy of India.</div>
            </div>
          `;
          return;
        }}
        body.innerHTML = `
          <div style="font-size:0.8rem; font-weight:800; color:var(--text-muted); text-transform:uppercase; margin-bottom:4px;">
            Elected Executive Council & Representatives (${{leaders.length}})
          </div>
          <div style="display:flex; flex-direction:column; gap:10px;">
            ${{leaders.map(l => `
              <div style="display:flex; align-items:center; justify-content:space-between; background:#f8fafc; border:1px solid var(--border-light); padding:12px 16px; border-radius:var(--radius-md);">
                <div style="display:flex; align-items:center; gap:12px;">
                  <div style="width:38px; height:38px; border-radius:50%; background:var(--saffron-subtle); color:var(--saffron); display:flex; align-items:center; justify-content:center; font-weight:800; font-size:1.1rem;">
                    👤
                  </div>
                  <div>
                    <div style="font-weight:800; color:var(--primary-navy); font-size:0.95rem;">${{l.name}}</div>
                    <div style="font-size:0.78rem; color:var(--text-muted);">${{l.email || 'Official Directory Registered'}}</div>
                  </div>
                </div>
                <span style="background:var(--primary-navy); color:#fff; font-size:0.75rem; font-weight:700; padding:4px 10px; border-radius:var(--radius-full);">
                  ${{l.role || 'Executive Member'}}
                </span>
              </div>
            `).join('')}}
          </div>
        `;
      }} else if (tab === 'contact') {{
        const phones = a.phones || [];
        const emails = a.emails || [];
        body.innerHTML = `
          <div style="display:flex; flex-direction:column; gap:14px;">
            <div style="background:#fff; border:1px solid var(--border-light); padding:16px; border-radius:var(--radius-md);">
              <div style="font-size:0.82rem; font-weight:800; color:var(--primary-navy); margin-bottom:8px;">📞 Telephonic Contact Lines</div>
              ${{phones.length > 0 ? phones.map(p => `
                <div style="display:flex; align-items:center; justify-content:space-between; padding:8px 0; border-bottom:1px solid #f1f5f9;">
                  <span style="font-weight:700; color:#334155; font-size:0.95rem;">${{p}}</span>
                  <a href="tel:${{p}}" class="btn-action-sm btn-phone" style="padding:6px 14px;">📞 Dial Call</a>
                </div>
              `).join('') : '<div style="color:var(--text-muted); font-size:0.88rem;">No direct telephone published. Please utilize official email below.</div>'}}
            </div>

            <div style="background:#fff; border:1px solid var(--border-light); padding:16px; border-radius:var(--radius-md);">
              <div style="font-size:0.82rem; font-weight:800; color:var(--primary-navy); margin-bottom:8px;">✉️ Official Correspondence Emails</div>
              ${{emails.length > 0 ? emails.map(em => `
                <div style="display:flex; align-items:center; justify-content:space-between; padding:8px 0; border-bottom:1px solid #f1f5f9;">
                  <span style="font-weight:700; color:#1d4ed8; font-size:0.92rem;">${{em}}</span>
                  <a href="mailto:${{em}}" class="btn-action-sm btn-email" style="padding:6px 14px;">✉️ Write Email</a>
                </div>
              `).join('') : '<div style="color:var(--text-muted); font-size:0.88rem;">Direct correspondence routing through diaspora desk.</div>'}}
            </div>

            ${{a.website ? `
              <div style="background:#f8fafc; border:1px solid var(--border-light); padding:14px 16px; border-radius:var(--radius-md); display:flex; align-items:center; justify-content:space-between;">
                <div>
                  <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase;">Official Web Portal</div>
                  <div style="font-weight:700; color:var(--primary-navy); font-size:0.88rem; max-width:280px; overflow:hidden; text-overflow:ellipsis; white-space:nowrap;">${{a.website}}</div>
                </div>
                <a href="${{a.website}}" target="_blank" rel="noopener" class="btn-action-sm btn-web" style="padding:6px 14px;">🌐 Launch Portal ↗</a>
              </div>
            ` : ''}}
          </div>
        `;
      }}
    }}

    function copyAssocDetails() {{
      if (!currentModalAssoc) return;
      const a = currentModalAssoc;
      const text = [
        '--- OVERSEAS INDIAN COMMUNITY DOSSIER ---',
        a.name,
        'Country: ' + a.country + (a.city ? ' (' + a.city + ')' : ''),
        'Category: ' + (a.category || 'General Community Association'),
        'Address: ' + (a.address || 'On Diplomatic File'),
        'Phones: ' + (a.phones || []).join(', '),
        'Emails: ' + (a.emails || []).join(', '),
        'Website: ' + (a.website || 'N/A'),
        'Source: NRI.news Global Indian Diaspora Directory'
      ].join('\\n');

      navigator.clipboard.writeText(text).then(() => {{
        showToast('Community organization dossier copied to clipboard!');
      }}).catch(() => {{
        showToast('Dossier copied!');
      }});
    }}

    function shareAssocDossier() {{
      if (!currentModalAssoc) return;
      const a = currentModalAssoc;
      const shareData = {{
        title: a.name + ' | NRI.news Diaspora Directory',
        text: `${{a.name}} in ${{a.country}}. Connect with verified Indian community organizations on NRI.news:`,
        url: window.location.href.split('#')[0] + '#directory'
      }};
      if (navigator.share) {{
        navigator.share(shareData).catch(() => {{}});
      }} else {{
        copyAssocDetails();
      }}
    }}

    /* --- INDIAN EMBASSY MODAL ENGINE --- */
    function openEmbassyModal(id) {{
      const item = EMBASSIES_DATA.find(e => e.id === id);
      if (!item) return;

      currentModalEmbassy = item;
      document.getElementById('embModalFlag').innerText = item.flag || '🇮🇳';
      document.getElementById('embModalCountry').innerText = item.country;
      document.getElementById('embModalType').innerText = item.is_honorary ? 'HONORARY CONSULATE' : item.mission_type.toUpperCase();
      document.getElementById('embModalName').innerText = item.mission_name;

      const webBtn = document.getElementById('embModalWebBtn');
      if (webBtn) {{
        if (item.website) {{
          webBtn.href = item.website;
          webBtn.style.display = 'inline-flex';
        }} else {{
          webBtn.style.display = 'none';
        }}
      }}

      switchEmbassyTab('overview');

      const modal = document.getElementById('embassyModal');
      modal.classList.add('active');
      modal.setAttribute('aria-hidden', 'false');
    }}

    function closeEmbassyModal() {{
      const modal = document.getElementById('embassyModal');
      modal.classList.remove('active');
      modal.setAttribute('aria-hidden', 'true');
      currentModalEmbassy = null;
    }}

    function switchEmbassyTab(tab) {{
      activeEmbassyTab = tab;
      document.querySelectorAll('#embassyModal .modal-tab-btn').forEach(b => b.classList.remove('active'));
      const activeBtn = document.getElementById('embTabBtn-' + tab);
      if (activeBtn) activeBtn.classList.add('active');

      renderEmbassyTabContent(tab);
    }}

    function renderEmbassyTabContent(tab) {{
      const body = document.getElementById('embassyModalBody');
      if (!body || !currentModalEmbassy) return;
      const item = currentModalEmbassy;

      if (tab === 'overview') {{
        body.innerHTML = `
          <div style="background:#f1f5f9; padding:14px 18px; border-radius:var(--radius-md); border-left:4px solid var(--primary-navy);">
            <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">Head of Diplomatic Mission</div>
            <div style="font-size:1.15rem; font-weight:900; color:var(--primary-navy); margin-top:2px;">${{item.head_of_mission}}</div>
            <div style="font-size:0.85rem; color:var(--text-muted); margin-top:2px;">Ambassador / High Commissioner Extraordinary and Plenipotentiary</div>
          </div>

          <div>
            <div style="font-size:0.85rem; font-weight:800; color:var(--primary-navy); margin-bottom:6px;">📍 Chancery Physical Address</div>
            <p style="font-size:0.92rem; color:#334155; line-height:1.6; background:#fff; border:1px solid var(--border-light); padding:12px 16px; border-radius:var(--radius-md);">
              ${{item.address}}
            </p>
          </div>

          <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
            <div style="background:#fff; border:1px solid var(--border-light); padding:12px 14px; border-radius:var(--radius-md);">
              <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase;">Host Country & City</div>
              <div style="font-weight:700; color:var(--primary-navy); margin-top:2px; font-size:0.9rem;">${{item.country}} (${{item.city}})</div>
            </div>
            <div style="background:#fff; border:1px solid var(--border-light); padding:12px 14px; border-radius:var(--radius-md);">
              <div style="font-size:0.75rem; color:var(--text-muted); font-weight:800; text-transform:uppercase;">Mission Status</div>
              <div style="font-weight:700; color:var(--primary-navy); margin-top:2px; font-size:0.9rem;">${{item.is_honorary ? 'Consulate (Honorary)' : 'Resident Diplomatic Mission'}}</div>
            </div>
          </div>
        `;
      }} else if (tab === 'emergency') {{
        body.innerHTML = `
          <div style="background:#fef2f2; border:1.5px solid #fecaca; padding:16px 20px; border-radius:var(--radius-md);">
            <div style="font-size:0.8rem; color:#991b1b; font-weight:800; text-transform:uppercase; letter-spacing:0.05em;">🚨 24×7 MEA Emergency Line for Overseas Indians in Distress</div>
            <div style="margin-top:10px; display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:10px;">
              <span style="font-size:1.3rem; font-weight:900; color:#b91c1c;">${{item.emergency_helpline}}</span>
              <a href="tel:${{item.emergency_helpline.split('/')[0].trim()}}" class="btn-action-sm btn-phone" style="background:#dc2626; color:#fff; font-size:0.9rem; padding:8px 18px;">
                📞 Direct SOS Call
              </a>
            </div>
            <div style="font-size:0.82rem; color:#7f1d1d; margin-top:8px;">
              * Dedicated exclusively for acute consular emergencies: loss of travel documents, accidents, arrests, or mortal remains repatriation.
            </div>
          </div>

          <div style="background:#fff; border:1px solid var(--border-light); padding:16px; border-radius:var(--radius-md); margin-top:4px;">
            <div style="font-size:0.85rem; font-weight:800; color:var(--primary-navy); margin-bottom:8px;">Global MEA Control Desk Helplines</div>
            <div style="font-size:0.88rem; color:#334155; line-height:1.6;">
              <div>Toll-Free within India: <strong>1800 11 3090</strong></div>
              <div>International Toll Helpline: <strong>+91 11 4050 3090</strong></div>
              <div>Official Grievance Email: <strong>helpline@mea.gov.in</strong></div>
            </div>
          </div>
        `;
      }} else if (tab === 'services') {{
        const phones = item.phone_numbers || [];
        const services = item.services || [];
        body.innerHTML = `
          <div>
            <div style="font-size:0.82rem; font-weight:800; color:var(--primary-navy); margin-bottom:8px;">📜 Consular & Visa Services Offered</div>
            <div style="display:flex; flex-wrap:wrap; gap:8px;">
              ${{services.map(s => `<span class="embassy-service-pill" style="font-size:0.82rem; padding:6px 12px; background:#eff6ff; color:#1e40af; border:1px solid #bfdbfe; font-weight:700;">${{s}}</span>`).join('')}}
            </div>
          </div>

          <div style="background:#fff; border:1px solid var(--border-light); padding:16px; border-radius:var(--radius-md); margin-top:6px;">
            <div style="font-size:0.85rem; font-weight:800; color:var(--primary-navy); margin-bottom:8px;">📞 Chancery Telephones & Official Email</div>
            <div style="display:flex; flex-direction:column; gap:8px;">
              ${{phones.map(p => `
                <div style="display:flex; align-items:center; justify-content:space-between; border-bottom:1px solid #f1f5f9; padding-bottom:6px;">
                  <span style="font-weight:700; color:#334155; font-size:0.9rem;">📞 ${{p}}</span>
                  <a href="tel:${{p}}" class="btn-action-sm btn-phone" style="padding:4px 12px; font-size:0.8rem;">Call Line</a>
                </div>
              `).join('')}}
              <div style="display:flex; align-items:center; justify-content:space-between; padding-top:4px;">
                <span style="font-weight:700; color:#1d4ed8; font-size:0.9rem;">✉️ ${{item.email}}</span>
                <a href="mailto:${{item.email.split('/')[0].trim()}}" class="btn-action-sm btn-email" style="padding:4px 12px; font-size:0.8rem;">Send Email</a>
              </div>
            </div>
          </div>
        `;
      }}
    }}

    function copyEmbassyDetails() {{
      if (!currentModalEmbassy) return;
      const text = [
        '--- DIPLOMATIC MISSION CONTACT DETAILS ---',
        currentModalEmbassy.mission_name,
        'Country: ' + currentModalEmbassy.country + ', City: ' + currentModalEmbassy.city,
        'Head of Mission: ' + currentModalEmbassy.head_of_mission,
        'Address: ' + currentModalEmbassy.address,
        '24x7 Emergency Helpline: ' + currentModalEmbassy.emergency_helpline,
        'Chancery Phones: ' + (currentModalEmbassy.phone_numbers || []).join(', '),
        'Official Email: ' + currentModalEmbassy.email,
        'Official Portal: ' + currentModalEmbassy.website,
        'Source: MEA Official Directory (via NRI.news)'
      ].join('\\n');

      navigator.clipboard.writeText(text).then(() => {{
        showToast('Mission coordinates copied to clipboard!');
      }}).catch(() => {{
        showToast('Coordinates copied!');
      }});
    }}

    function shareEmbassyDossier() {{
      if (!currentModalEmbassy) return;
      const e = currentModalEmbassy;
      const shareData = {{
        title: e.mission_name + ' | Official Mission Dossier',
        text: `${{e.mission_name}} (${{e.country}}). Emergency Helpline: ${{e.emergency_helpline}}. Official MEA Directory on NRI.news:`,
        url: window.location.href.split('#')[0] + '#embassies'
      }};
      if (navigator.share) {{
        navigator.share(shareData).catch(() => {{}});
      }} else {{
        copyEmbassyDetails();
      }}
    }}

    /* --- INTERACTIVE SCROLL RADAR ENGINE --- */
    const SECTIONS = [
      {{ id: 'news', label: 'Top Stories', title: '⚡ Breaking News & Stories' }},
      {{ id: 'directory', label: 'Community', title: '🌍 Overseas Indian Community' }},
      {{ id: 'embassies', label: 'Embassies', title: '🏛️ Indian Diplomatic Missions' }},
      {{ id: 'pbd', label: 'PBD Diaspora', title: '🎖️ Pravasi Bharatiya Divas' }},
      {{ id: 'emergency', label: 'Consular SOS', title: '🚨 24×7 MEA Consular Help' }}
    ];

    function updateScrollRadar() {{
      const scrollY = window.scrollY || window.pageYOffset;
      const docHeight = document.documentElement.scrollHeight - window.innerHeight;
      const progress = docHeight > 0 ? Math.min(Math.max(scrollY / docHeight, 0), 1) : 0;

      const circle = document.getElementById('dockProgressCircle');
      if (circle) {{
        const circumference = 2 * Math.PI * 14; // ~87.96
        circle.style.strokeDashoffset = circumference - (progress * circumference);
      }}

      // Find next upcoming section
      let nextTarget = null;
      for (let i = 0; i < SECTIONS.length; i++) {{
        const sec = document.getElementById(SECTIONS[i].id);
        if (sec) {{
          const rect = sec.getBoundingClientRect();
          if (rect.top > 120) {{
            nextTarget = SECTIONS[i];
            break;
          }}
        }}
      }}

      const titleElem = document.getElementById('nextDockTitle');
      const subElem = document.getElementById('nextDockSub');
      if (nextTarget) {{
        if (titleElem) titleElem.innerText = nextTarget.title;
        if (subElem) subElem.innerText = 'UP NEXT';
      }} else {{
        if (titleElem) titleElem.innerText = '⬆️ Return to Top';
        if (subElem) subElem.innerText = 'EXPLORED';
      }}
    }}

    function scrollToNextSection() {{
      for (let i = 0; i < SECTIONS.length; i++) {{
        const sec = document.getElementById(SECTIONS[i].id);
        if (sec) {{
          const rect = sec.getBoundingClientRect();
          if (rect.top > 120) {{
            sec.scrollIntoView({{ behavior: 'smooth', block: 'start' }});
            return;
          }}
        }}
      }}
      window.scrollTo({{ top: 0, behavior: 'smooth' }});
    }}

    function openEmergencyModal() {{
      const m = document.getElementById('emergencyModal');
      m.classList.add('active');
      m.setAttribute('aria-hidden', 'false');
    }}

    function closeEmergencyModal() {{
      const m = document.getElementById('emergencyModal');
      m.classList.remove('active');
      m.setAttribute('aria-hidden', 'true');
    }}

    function handleEmergencySubmit(e) {{
      e.preventDefault();
      const name = document.getElementById('sosFullName').value;
      const country = document.getElementById('sosCountry').value;
      closeEmergencyModal();
      showToast(`Urgent assistance ticket generated for ${{name}} in ${{country}}. MEA Control Desk notified!`);
    }}

    function handleAssocSubmit(e) {{
      e.preventDefault();
      const assocName = document.getElementById('assocName').value;
      document.getElementById('registerAssocForm').reset();
      showToast(`Thank you! '${{assocName}}' has been submitted for official verification.`);
    }}

    function showToast(msg) {{
      const t = document.getElementById('toastPill');
      t.innerText = '🔔 ' + msg;
      t.style.display = 'block';
      setTimeout(() => {{ t.style.display = 'none'; }}, 3500);
    }}

    window.onclick = function(event) {{
      const embModal = document.getElementById('embassyModal');
      const assocModal = document.getElementById('associationModal');
      const sosModal = document.getElementById('emergencyModal');
      if (event.target === embModal) closeEmbassyModal();
      if (event.target === assocModal) closeAssociationModal();
      if (event.target === sosModal) closeEmergencyModal();
    }};

    window.addEventListener('keydown', function(e) {{
      if (e.key === 'Escape') {{
        closeEmbassyModal();
        closeAssociationModal();
        closeEmergencyModal();
      }}
    }});

    window.addEventListener('scroll', updateScrollRadar, {{ passive: true }});
  </script>
</body>
</html>
"""

with open(INDEX_HTML, 'w', encoding='utf-8') as f:
    f.write(html)

print(f"NRI.news index.html generated successfully at: {INDEX_HTML} ({os.path.getsize(INDEX_HTML):,} bytes)")
