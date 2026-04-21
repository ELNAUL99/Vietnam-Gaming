-- ============================================================
-- Vietnam Gaming Industry Database
-- Schema: 01_schema.sql
-- ============================================================

-- Market revenue by year (total market + VN studio breakdown)
CREATE TABLE IF NOT EXISTS market_revenue (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    year            INTEGER NOT NULL,
    total_market_usd_m  REAL NOT NULL,   -- Total Vietnam gaming market (USD millions)
    studio_revenue_usd_m REAL,           -- Revenue from Vietnamese studios only
    is_projected    BOOLEAN DEFAULT 0,
    source          TEXT,
    created_at      DATETIME DEFAULT CURRENT_TIMESTAMP
);

-- Game downloads by Vietnamese studios
CREATE TABLE IF NOT EXISTS downloads (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    year            INTEGER NOT NULL,
    downloads_bn    REAL NOT NULL,       -- Billions of downloads
    global_share_pct REAL,              -- % of global game downloads
    is_projected    BOOLEAN DEFAULT 0,
    source          TEXT
);

-- Platform segmentation (mobile, PC, console)
CREATE TABLE IF NOT EXISTS platforms (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    platform_name   TEXT NOT NULL,
    player_share_pct REAL NOT NULL,     -- % of total player base
    arpu_usd        REAL,               -- Average revenue per user (USD/year)
    os_android_pct  REAL,               -- % using Android (mobile only)
    os_ios_pct      REAL                -- % using iOS (mobile only)
);

-- Genre breakdown
CREATE TABLE IF NOT EXISTS genres (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    genre_name      TEXT NOT NULL,
    market_share_pct REAL NOT NULL,
    player_segment  TEXT,               -- 'casual' | 'hardcore' | 'mixed'
    monetization    TEXT                -- 'ads' | 'iap' | 'both'
);

-- Player demographics & behavior
CREATE TABLE IF NOT EXISTS player_stats (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    stat_year       INTEGER NOT NULL,
    total_players_m REAL NOT NULL,      -- Total players (millions)
    casual_pct      REAL,               -- % playing < 3hrs/week
    hardcore_pct    REAL,               -- % spending on combat/power
    esports_viewers_m REAL,             -- Esports event viewers (millions)
    broadband_subs_m  REAL,             -- Broadband subscriptions (millions)
    avg_game_spend_usd REAL,            -- Avg annual spend per person on games
    avg_recreation_spend_usd REAL       -- Avg annual recreation/culture spend
);

-- Top Vietnamese game publishers
CREATE TABLE IF NOT EXISTS publishers (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    company_name    TEXT NOT NULL,
    revenue_usd_m   REAL,
    stat_year       INTEGER,
    hq_city         TEXT,
    notable_games   TEXT,               -- comma-separated
    global_reach    BOOLEAN DEFAULT 0
);

-- Payment methods used by gamers
CREATE TABLE IF NOT EXISTS payment_methods (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    method_name     TEXT NOT NULL,
    active_users_m  REAL,               -- millions of active users
    transaction_type TEXT,              -- 'small-value' | 'large-value' | 'offline'
    category        TEXT                -- 'e-wallet' | 'bank' | 'card'
);
