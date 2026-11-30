-- ==============================================================================
-- NRI.news - D1 Database Initial Schema Migration
-- Migration: 0001_initial_schema.sql
-- Description: Establishes users, sessions, news, associations, and embassies.
-- ==============================================================================

-- 1. USERS & ROLES TABLE
CREATE TABLE IF NOT EXISTS users (
    id TEXT PRIMARY KEY,
    email TEXT NOT NULL UNIQUE COLLATE NOCASE,
    name TEXT NOT NULL,
    password_hash TEXT,                     -- Managed via PBKDF2 in Step 3
    role TEXT NOT NULL CHECK (role IN ('superadmin', 'editor')) DEFAULT 'editor',
    status TEXT NOT NULL CHECK (status IN ('approved', 'pending', 'suspended')) DEFAULT 'pending',
    provider TEXT NOT NULL DEFAULT 'email', -- 'system', 'email', 'google'
    avatar_url TEXT,
    approved_by TEXT REFERENCES users(id),
    approved_at DATETIME,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_users_email ON users(email);
CREATE INDEX IF NOT EXISTS idx_users_status ON users(status);
CREATE INDEX IF NOT EXISTS idx_users_role ON users(role);

-- 2. SESSIONS TABLE (For Secure HttpOnly Session Tokens)
CREATE TABLE IF NOT EXISTS sessions (
    id TEXT PRIMARY KEY,                    -- Cryptographic session token hash
    user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    expires_at DATETIME NOT NULL,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    user_agent TEXT,
    ip_address TEXT
);

CREATE INDEX IF NOT EXISTS idx_sessions_user ON sessions(user_id);
CREATE INDEX IF NOT EXISTS idx_sessions_expires ON sessions(expires_at);

-- 3. NEWS ARTICLES TABLE
CREATE TABLE IF NOT EXISTS news (
    id TEXT PRIMARY KEY,                    -- e.g. 'news-001'
    title TEXT NOT NULL,
    category TEXT NOT NULL,
    country TEXT NOT NULL,
    city TEXT,
    author TEXT NOT NULL,
    date TEXT NOT NULL,
    is_breaking INTEGER NOT NULL DEFAULT 0 CHECK (is_breaking IN (0, 1)),
    status TEXT NOT NULL DEFAULT 'published' CHECK (status IN ('draft', 'pending', 'published', 'archived')),
    views INTEGER NOT NULL DEFAULT 0,
    read_time TEXT DEFAULT '3 mins',
    summary TEXT NOT NULL,
    content TEXT NOT NULL,
    created_by TEXT REFERENCES users(id),
    updated_by TEXT REFERENCES users(id),
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_news_status ON news(status);
CREATE INDEX IF NOT EXISTS idx_news_category ON news(category);
CREATE INDEX IF NOT EXISTS idx_news_country ON news(country);
CREATE INDEX IF NOT EXISTS idx_news_breaking ON news(is_breaking);
CREATE INDEX IF NOT EXISTS idx_news_created_at ON news(created_at DESC);

-- 4. OVERSEAS INDIAN ASSOCIATIONS TABLE
CREATE TABLE IF NOT EXISTS associations (
    id TEXT PRIMARY KEY,                    -- e.g. 'mvd-1'
    country TEXT NOT NULL,
    region TEXT NOT NULL,
    flag TEXT,
    city TEXT NOT NULL,
    name TEXT NOT NULL,
    category TEXT NOT NULL,
    address TEXT,
    phones TEXT,                            -- JSON array: ["..."]
    emails TEXT,                            -- JSON array: ["..."]
    website TEXT,
    office_bearers TEXT,                    -- JSON array: [{"name": "...", "role": "..."}]
    status TEXT NOT NULL DEFAULT 'Verified',
    verified_date TEXT,
    source TEXT,
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_assoc_country ON associations(country);
CREATE INDEX IF NOT EXISTS idx_assoc_region ON associations(region);
CREATE INDEX IF NOT EXISTS idx_assoc_category ON associations(category);

-- 5. EMBASSIES & DIPLOMATIC MISSIONS TABLE
CREATE TABLE IF NOT EXISTS embassies (
    id TEXT PRIMARY KEY,                    -- e.g. 'embassy-001'
    country TEXT NOT NULL,
    flag TEXT,
    region TEXT NOT NULL,
    mission_name TEXT NOT NULL,
    mission_type TEXT NOT NULL,             -- 'Embassy', 'High Commission', 'Consulate General'
    is_honorary INTEGER NOT NULL DEFAULT 0 CHECK (is_honorary IN (0, 1)),
    city TEXT NOT NULL,
    head_of_mission TEXT NOT NULL,
    address TEXT NOT NULL,
    emergency_helpline TEXT,
    phone_numbers TEXT,                     -- JSON array
    email TEXT,
    website TEXT,
    working_hours TEXT,
    services TEXT,                          -- JSON array
    created_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_embassies_country ON embassies(country);
CREATE INDEX IF NOT EXISTS idx_embassies_region ON embassies(region);
CREATE INDEX IF NOT EXISTS idx_embassies_honorary ON embassies(is_honorary);
