# NRI.news Cloudflare Staging & Production Deployment Guide

This guide details the complete, verified procedure to deploy **NRI.news** to Cloudflare Workers with Cloudflare D1 SQL database and Static Assets.

---

## Architecture Overview

```
                      ┌────────────────────────────────────────┐
                      │             Cloudflare Edge            │
                      │  (nri-news-staging.workers.dev / .news)│
                      └──────────────────┬─────────────────────┘
                                         │
                 ┌───────────────────────┴───────────────────────┐
                 │                                               │
                 ▼                                               ▼
    ┌──────────────────────────┐                    ┌──────────────────────────┐
    │  Static Assets Pipeline  │                    │ Cloudflare Edge Worker   │
    │  - index.html            │                    │ (/api/* router)          │
    │  - article.html          │                    │ - WebCrypto PBKDF2 Auth  │
    │  - admin.html            │                    │ - Cookie-based Sessions  │
    │  - assets/*              │                    │ - RBAC Access Control    │
    └──────────────────────────┘                    └────────────┬─────────────┘
                                                                 │
                                                                 ▼
                                                    ┌──────────────────────────┐
                                                    │ Cloudflare D1 Database   │
                                                    │ (SQLite Edge Replicas)   │
                                                    │ - 68 News Stories        │
                                                    │ - 180 Embassies          │
                                                    │ - 137 Associations       │
                                                    │ - Users & Active Sessions│
                                                    └──────────────────────────┘
```

---

## Prerequisites

1. **Cloudflare Account**: Free or Paid plan at [cloudflare.com](https://dash.cloudflare.com).
2. **Node.js**: v18+ (tested with v24).
3. **Python**: 3.10+ (used by `build.py` for compiling HTML).

---

## Step-by-Step Deployment Procedure

### Step 1: Log In to Cloudflare via CLI

Open your terminal in the project directory (`c:\Users\saniy\Downloads\NRI.news`) and run:

```bash
npx wrangler login
```

This opens your browser. Authorize Wrangler to access your Cloudflare account.

---

### Step 2: Create Remote Cloudflare D1 Database

Run the following command to provision a production D1 database:

```bash
npx wrangler d1 create nri-news-db
```

Wrangler will output something like:

```text
✅ Successfully created DB 'nri-news-db'!

[[d1_databases]]
binding = "DB"
database_name = "nri-news-db"
database_id = "xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx"
```

Copy the generated `database_id` UUID and update `wrangler.jsonc`:

```jsonc
  "d1_databases": [
    {
      "binding": "DB",
      "database_name": "nri-news-db",
      "database_id": "YOUR_ACTUAL_DATABASE_ID_HERE",
      "migrations_dir": "migrations"
    }
  ]
```

---

### Step 3: Apply Migrations & Seed Canonical Data to Remote D1

Apply the database schema and all 385+ canonical records (68 news, 180 embassies, 137 associations, 3 initial users) to the remote Cloudflare D1 database:

```bash
npx wrangler d1 migrations apply DB --remote
```

When prompted `Are you sure you want to apply these migrations to the remote database?`, press `y`.

---

### Step 4: Compile Latest Frontend Templates

Ensure all HTML files are compiled from the Python generators:

```bash
python build.py
```

---

### Step 5: Deploy to Cloudflare Staging

Deploy the edge worker and static assets to your staging subdomain:

```bash
npm run deploy:preview
```
*(or `npx wrangler deploy`)*

Upon completion, Wrangler will provide your live staging URL:
`https://nri-news-staging.<your-subdomain>.workers.dev`

---

### Step 6: Verify Live Staging Environment

1. **Public Portal**: Visit `https://nri-news-staging.<your-subdomain>.workers.dev/`
   - Breaking news ticker slides smoothly.
   - 68 news stories render with country, category, and date tags.
   - Global Indian Directory (180 embassies, 137 associations) filters dynamically.
2. **Article Reader**: Click any article or visit `/article.html?id=news-001`
   - Story content hydrates from `/api/news/news-001`.
   - Social sharing, Print, and "Save as Image" canvas export functions work.
3. **Newsroom CMS**: Visit `/admin.html`
   - Sign in with default Super Admin credentials:
     - **Email**: `admin@nri.news`
     - **Password**: `Admin@NRI2026!`
   - Verify `HttpOnly` secure cookie session is issued.
   - Test publishing a new story and toggling breaking status.

---

## Connecting Custom Domain (`nri.news`)

When you are ready to point your custom domain `nri.news` to Cloudflare:

1. In the **Cloudflare Dashboard**, navigate to **Workers & Pages** > **nri-news-staging** (or rename worker to `nri-news`).
2. Go to **Settings** > **Domains & Routes** > **Add Custom Domain**.
3. Enter `nri.news` (and optionally `www.nri.news`).
4. Cloudflare will automatically provision the DNS records and universal SSL certificate.
5. In **SSL/TLS Settings**, select **Full (Strict)**.
6. Under **Speed** > **Optimization**, ensure **Brotli** and **Early Hints** are enabled.

---

## Security & Maintenance

- **Changing Super Admin Password**: After initial deployment, generate a new PBKDF2 hash using WebCrypto or update password via SQL query on D1:
  ```bash
  npx wrangler d1 execute DB --remote --command="UPDATE users SET password_hash = '...', salt = '...' WHERE email = 'admin@nri.news';"
  ```
- **Backup D1 Database**: Cloudflare D1 automatically creates periodic backups. You can also export:
  ```bash
  npx wrangler d1 export nri-news-db --remote --output=backups/d1_backup.sql
  ```
