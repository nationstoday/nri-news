# -*- coding: utf-8 -*-
"""
NRI.news D1 Database Seed Generator
Reads canonical datasets in data/*.json, validates every record,
and generates an idempotent SQL migration file (migrations/0002_seed_data.sql).
"""

import os
import json
import sys

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
MIGRATIONS_DIR = os.path.join(BASE_DIR, "migrations")
OUTPUT_SQL = os.path.join(MIGRATIONS_DIR, "0002_seed_data.sql")

def escape_sql(value):
    if value is None:
        return "NULL"
    if isinstance(value, bool):
        return "1" if value else "0"
    if isinstance(value, (int, float)):
        return str(value)
    if isinstance(value, (list, dict)):
        val_str = json.dumps(value, ensure_ascii=False)
    else:
        val_str = str(value)
    # Escape single quotes for SQL: ' -> ''
    escaped = val_str.replace("'", "''")
    return f"'{escaped}'"

def main():
    print("=" * 70)
    print("NRI.news D1 Seed Migration Generator")
    print("=" * 70)

    # 1. Load Datasets
    news_file = os.path.join(DATA_DIR, "news.json")
    assoc_file = os.path.join(DATA_DIR, "associations.json")
    emb_file = os.path.join(DATA_DIR, "embassies.json")

    for f_path in [news_file, assoc_file, emb_file]:
        if not os.path.exists(f_path):
            print(f"❌ Error: Required data file missing: {f_path}")
            sys.exit(1)

    with open(news_file, "r", encoding="utf-8") as f:
        news_items = json.load(f)
    with open(assoc_file, "r", encoding="utf-8") as f:
        associations = json.load(f)
    with open(emb_file, "r", encoding="utf-8") as f:
        embassies = json.load(f)

    print(f"✓ Loaded {len(news_items)} news stories from news.json")
    print(f"✓ Loaded {len(associations)} associations from associations.json")
    print(f"✓ Loaded {len(embassies)} embassies from embassies.json")

    # 2. Validation & Deduplication Checks
    news_ids = set()
    for item in news_items:
        if not item.get("id") or not item.get("title"):
            print(f"❌ Validation error in news item: {item}")
            sys.exit(1)
        if item["id"] in news_ids:
            print(f"❌ Duplicate news ID found: {item['id']}")
            sys.exit(1)
        news_ids.add(item["id"])

    assoc_ids = set()
    for item in associations:
        if not item.get("id") or not item.get("name"):
            print(f"❌ Validation error in association: {item}")
            sys.exit(1)
        if item["id"] in assoc_ids:
            print(f"❌ Duplicate association ID found: {item['id']}")
            sys.exit(1)
        assoc_ids.add(item["id"])

    emb_ids = set()
    for item in embassies:
        if not item.get("id") or not item.get("country"):
            print(f"❌ Validation error in embassy: {item}")
            sys.exit(1)
        if item["id"] in emb_ids:
            print(f"❌ Duplicate embassy ID found: {item['id']}")
            sys.exit(1)
        emb_ids.add(item["id"])

    print("✓ All records validated: 0 duplicates, all required fields verified.")

    # 3. Generate SQL statements
    lines = []
    lines.append("-- ==============================================================================")
    lines.append("-- NRI.news - D1 Database Seed Migration")
    lines.append("-- Migration: 0002_seed_data.sql")
    lines.append("-- Generated automatically by scripts/generate_d1_seed.py")
    lines.append("-- All inserts use INSERT OR IGNORE for 100% idempotent execution")
    lines.append("-- ==============================================================================\n")

    # Seed Default Users
    lines.append("-- 1. DEFAULT SEED USERS & ADMINISTRATORS")
    default_users = [
        {
            "id": "usr_admin_001",
            "email": "admin@nri.news",
            "name": "Chief Administrator (Super Admin)",
            "role": "superadmin",
            "status": "approved",
            "provider": "system",
            "password_hash": "54a5c67138074b46c7150eb4935edbde:7a26f3b838958cca4eaef67b682b80d6cb0cd658c9677b03aff214194ae992c3",  # Admin@NRI2026!
            "avatar_url": "https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=100&auto=format&fit=crop&q=80"
        },
        {
            "id": "usr_editor_001",
            "email": "editor.global@gmail.com",
            "name": "Dr. Priya Sharma",
            "role": "editor",
            "status": "approved",
            "provider": "google",
            "password_hash": "63f8fd4781bb67dea1dd9574d41dd951:55d8990f6cf3b913ec509ee20de7626d28b9b5f0cf3d3c5c2429d67f5de0204d",  # Editor@NRI2026!
            "avatar_url": "https://images.unsplash.com/photo-1573496359142-b8d87734a5a2?w=100&auto=format&fit=crop&q=80"
        },
        {
            "id": "usr_editor_002",
            "email": "vikram.reporter@gmail.com",
            "name": "Vikram Mehta",
            "role": "editor",
            "status": "pending",
            "provider": "google",
            "password_hash": "b62ff7539f5af9dedd00e9e1df609c07:4be0d2f78b4247387cfc15f9f747918be63d658c937d23b83923e47e4bc2c197",  # Reporter@NRI2026!
            "avatar_url": "https://images.unsplash.com/photo-1534528741775-53994a69daeb?w=100&auto=format&fit=crop&q=80"
        }
    ]

    for u in default_users:
        sql = f"INSERT OR REPLACE INTO users (id, email, name, role, status, provider, password_hash, avatar_url) VALUES ({escape_sql(u['id'])}, {escape_sql(u['email'])}, {escape_sql(u['name'])}, {escape_sql(u['role'])}, {escape_sql(u['status'])}, {escape_sql(u['provider'])}, {escape_sql(u['password_hash'])}, {escape_sql(u['avatar_url'])});"
        lines.append(sql)

    lines.append("\n-- 2. CANONICAL NEWS STORIES (68 ITEMS)")
    for n in news_items:
        is_breaking = 1 if (n.get("is_breaking") or n.get("breaking")) else 0
        sql = (
            f"INSERT OR IGNORE INTO news (id, title, category, country, city, author, date, is_breaking, status, views, read_time, summary, content) "
            f"VALUES ({escape_sql(n.get('id'))}, {escape_sql(n.get('title'))}, {escape_sql(n.get('category'))}, {escape_sql(n.get('country'))}, "
            f"{escape_sql(n.get('city', ''))}, {escape_sql(n.get('author', 'NRI.news Bureau'))}, {escape_sql(n.get('date'))}, {is_breaking}, "
            f"'published', {escape_sql(n.get('views', 1000))}, {escape_sql(n.get('read_time', '3 mins'))}, {escape_sql(n.get('summary', ''))}, {escape_sql(n.get('content', ''))});"
        )
        lines.append(sql)

    lines.append("\n-- 3. OVERSEAS INDIAN ASSOCIATIONS (137 ENTRIES)")
    for a in associations:
        sql = (
            f"INSERT OR IGNORE INTO associations (id, country, region, flag, city, name, category, address, phones, emails, website, office_bearers, status, verified_date, source) "
            f"VALUES ({escape_sql(a.get('id'))}, {escape_sql(a.get('country'))}, {escape_sql(a.get('region'))}, {escape_sql(a.get('flag', ''))}, "
            f"{escape_sql(a.get('city'))}, {escape_sql(a.get('name'))}, {escape_sql(a.get('category'))}, {escape_sql(a.get('address', ''))}, "
            f"{escape_sql(a.get('phones', []))}, {escape_sql(a.get('emails', []))}, {escape_sql(a.get('website', ''))}, {escape_sql(a.get('office_bearers', []))}, "
            f"{escape_sql(a.get('status', 'Verified'))}, {escape_sql(a.get('verified_date', ''))}, {escape_sql(a.get('source', ''))});"
        )
        lines.append(sql)

    lines.append("\n-- 4. INDIAN DIPLOMATIC MISSIONS & CONSULATES (180 ESTABLISHMENTS)")
    for e in embassies:
        is_hon = 1 if e.get("is_honorary") else 0
        sql = (
            f"INSERT OR IGNORE INTO embassies (id, country, flag, region, mission_name, mission_type, is_honorary, city, head_of_mission, address, emergency_helpline, phone_numbers, email, website, working_hours, services) "
            f"VALUES ({escape_sql(e.get('id'))}, {escape_sql(e.get('country'))}, {escape_sql(e.get('flag', ''))}, {escape_sql(e.get('region'))}, "
            f"{escape_sql(e.get('mission_name'))}, {escape_sql(e.get('mission_type'))}, {is_hon}, {escape_sql(e.get('city'))}, "
            f"{escape_sql(e.get('head_of_mission'))}, {escape_sql(e.get('address'))}, {escape_sql(e.get('emergency_helpline', ''))}, {escape_sql(e.get('phone_numbers', []))}, "
            f"{escape_sql(e.get('email', ''))}, {escape_sql(e.get('website', ''))}, {escape_sql(e.get('working_hours', ''))}, {escape_sql(e.get('services', []))});"
        )
        lines.append(sql)

    # 4. Write Output SQL
    os.makedirs(MIGRATIONS_DIR, exist_ok=True)
    with open(OUTPUT_SQL, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")

    size = os.path.getsize(OUTPUT_SQL)
    print(f"🎉 Generated {OUTPUT_SQL} ({size:,} bytes)")
    print(f"   • Users: {len(default_users)}")
    print(f"   • News stories: {len(news_items)}")
    print(f"   • Associations: {len(associations)}")
    print(f"   • Embassies: {len(embassies)}")
    print("=" * 70)

if __name__ == "__main__":
    main()
