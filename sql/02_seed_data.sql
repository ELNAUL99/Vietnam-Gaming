-- ============================================================
-- Vietnam Gaming Industry Database
-- Seed Data: 02_seed_data.sql
-- Sources: Statista, GameGeek, IMARC Group, Antom, Xsolla
-- ============================================================

-- ── Market Revenue ────────────────────────────────────────
INSERT INTO market_revenue (year, total_market_usd_m, studio_revenue_usd_m, is_projected, source) VALUES
    (2017, 192,    60,    0, 'Statista / Xsolla'),
    (2018, 360,    95,    0, 'Statista'),
    (2019, 520,    130,   0, 'Statista'),
    (2020, 780,    175,   0, 'Statista'),
    (2021, 970,    210,   0, 'Statista'),
    (2022, 1100,   250,   0, 'Statista'),
    (2023, 1280,   285,   0, 'Statista'),
    (2024, 1500,   315,   0, 'IMARC / GameGeek'),
    (2025, 1664,   430,   1, 'Statista projection'),
    (2026, 1830,   510,   1, 'Statista projection'),
    (2027, 2010,   580,   1, 'Statista projection'),
    (2028, 2210,   650,   1, 'Statista projection'),
    (2029, 2416,   720,   1, 'Statista projection');

-- ── Downloads ─────────────────────────────────────────────
INSERT INTO downloads (year, downloads_bn, global_share_pct, is_projected, source) VALUES
    (2020, 3.8,  18.0, 0, 'GameGeek'),
    (2021, 5.2,  24.0, 0, 'GameGeek'),
    (2022, 7.1,  29.0, 0, 'GameGeek'),
    (2023, 8.4,  33.0, 0, 'GameGeek'),
    (2024, 9.6,  37.3, 0, 'GameGeek / VnEconomy'),
    (2025, 10.3, 39.0, 1, 'GameGeek projection');

-- ── Platforms ─────────────────────────────────────────────
INSERT INTO platforms (platform_name, player_share_pct, arpu_usd, os_android_pct, os_ios_pct) VALUES
    ('Mobile',  86.6, 53.8, 61.7, 37.3),
    ('PC',      10.8,  3.6, NULL, NULL),
    ('Console',  2.6, 12.0, NULL, NULL);

-- ── Genres ────────────────────────────────────────────────
INSERT INTO genres (genre_name, market_share_pct, player_segment, monetization) VALUES
    ('MMORPG / SLG',        28.0, 'hardcore', 'iap'),
    ('Hyper-Casual',         22.0, 'casual',   'ads'),
    ('Action / Battle Royale', 20.0, 'mixed', 'both'),
    ('Sports',               14.0, 'mixed',    'both'),
    ('Strategy',             10.0, 'hardcore', 'iap'),
    ('Other',                 6.0, 'casual',   'ads');

-- ── Player Stats ──────────────────────────────────────────
INSERT INTO player_stats (stat_year, total_players_m, casual_pct, hardcore_pct, esports_viewers_m, broadband_subs_m, avg_game_spend_usd, avg_recreation_spend_usd) VALUES
    (2020, 40.0, 88, 12, 5.2, 15.0, 3.5,  32.0),
    (2021, 46.0, 89, 11, 6.8, 17.0, 4.0,  36.0),
    (2022, 50.0, 89, 11, 8.3, 18.0, 4.5,  39.0),
    (2023, 54.0, 89, 11, 9.1, 19.5, 4.8,  41.0),
    (2024, 58.5, 89, 11, 10.2, 21.0, 5.0, 42.0);

-- ── Publishers ────────────────────────────────────────────
INSERT INTO publishers (company_name, revenue_usd_m, stat_year, hq_city, notable_games, global_reach) VALUES
    ('VNG Corporation',     61.7, 2023, 'Ho Chi Minh City', 'Zingplay, Legends of Kingdom Rush', 1),
    ('ABI Games Studio',    18.5, 2023, 'Ho Chi Minh City', 'Sky Patrol, Axie Infinity tools',   1),
    ('Bravestars Games',    14.2, 2023, 'Hanoi',            'Brave Stars: Gunfight',              1),
    ('iKame',               11.0, 2023, 'Ho Chi Minh City', 'Hyper-casual titles',                1),
    ('Sohagame',             9.3, 2023, 'Hanoi',            'RPG mobile titles',                  1),
    ('Topebox',              7.8, 2023, 'Ho Chi Minh City', 'City Smash, Sky Dancer',             1),
    ('Hiker Games',          6.1, 2023, 'Hanoi',            'Sky Gamblers series',                1);

-- ── Payment Methods ───────────────────────────────────────
INSERT INTO payment_methods (method_name, active_users_m, transaction_type, category) VALUES
    ('MoMo',             30.0, 'small-value', 'e-wallet'),
    ('ZaloPay',           6.0, 'small-value', 'e-wallet'),
    ('Bank Transfer',     NULL, 'large-value', 'bank'),
    ('Cash Top-Up Cards', NULL, 'offline',     'card'),
    ('Credit/Debit Card', NULL, 'large-value', 'card');
