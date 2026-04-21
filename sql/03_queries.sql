-- ============================================================
-- Vietnam Gaming Industry — Analytical Queries
-- File: 03_queries.sql
-- ============================================================

-- ── Q1: Year-over-year revenue growth rate ────────────────
SELECT
    year,
    total_market_usd_m,
    LAG(total_market_usd_m) OVER (ORDER BY year) AS prev_year,
    ROUND(
        (total_market_usd_m - LAG(total_market_usd_m) OVER (ORDER BY year))
        / LAG(total_market_usd_m) OVER (ORDER BY year) * 100, 2
    ) AS yoy_growth_pct,
    CASE WHEN is_projected = 1 THEN 'Projected' ELSE 'Actual' END AS data_type
FROM market_revenue
ORDER BY year;


-- ── Q2: Studio revenue as % of total market ──────────────
SELECT
    year,
    total_market_usd_m,
    studio_revenue_usd_m,
    ROUND(studio_revenue_usd_m / total_market_usd_m * 100, 1) AS studio_share_pct
FROM market_revenue
WHERE studio_revenue_usd_m IS NOT NULL
ORDER BY year;


-- ── Q3: Downloads growth & global share trend ────────────
SELECT
    year,
    downloads_bn,
    global_share_pct,
    LAG(downloads_bn) OVER (ORDER BY year) AS prev_downloads,
    ROUND(
        (downloads_bn - LAG(downloads_bn) OVER (ORDER BY year))
        / LAG(downloads_bn) OVER (ORDER BY year) * 100, 2
    ) AS dl_growth_pct
FROM downloads
ORDER BY year;


-- ── Q4: Platform ARPU comparison ─────────────────────────
SELECT
    platform_name,
    player_share_pct,
    arpu_usd,
    ROUND(arpu_usd / (SELECT arpu_usd FROM platforms WHERE platform_name = 'PC'), 1) AS arpu_vs_pc_ratio
FROM platforms
ORDER BY arpu_usd DESC;


-- ── Q5: Genre market share ranked ────────────────────────
SELECT
    genre_name,
    market_share_pct,
    player_segment,
    monetization,
    RANK() OVER (ORDER BY market_share_pct DESC) AS rank
FROM genres
ORDER BY market_share_pct DESC;


-- ── Q6: Esports viewership growth ─────────────────────────
SELECT
    stat_year,
    esports_viewers_m,
    total_players_m,
    ROUND(esports_viewers_m / total_players_m * 100, 1) AS esports_penetration_pct,
    LAG(esports_viewers_m) OVER (ORDER BY stat_year) AS prev_viewers,
    ROUND(
        (esports_viewers_m - LAG(esports_viewers_m) OVER (ORDER BY stat_year))
        / LAG(esports_viewers_m) OVER (ORDER BY stat_year) * 100, 2
    ) AS viewer_growth_pct
FROM player_stats
ORDER BY stat_year;


-- ── Q7: Spending gap analysis ─────────────────────────────
SELECT
    stat_year,
    avg_game_spend_usd,
    avg_recreation_spend_usd,
    ROUND(avg_game_spend_usd / avg_recreation_spend_usd * 100, 1) AS games_share_of_recreation_pct,
    total_players_m,
    ROUND(avg_game_spend_usd * total_players_m, 1) AS implied_consumer_spend_usd_m
FROM player_stats
ORDER BY stat_year;


-- ── Q8: Top publishers ranked by revenue ─────────────────
SELECT
    RANK() OVER (ORDER BY revenue_usd_m DESC) AS rank,
    company_name,
    revenue_usd_m,
    hq_city,
    global_reach,
    notable_games
FROM publishers
ORDER BY revenue_usd_m DESC;


-- ── Q9: Market size milestone summary ────────────────────
SELECT
    year,
    total_market_usd_m,
    CASE
        WHEN total_market_usd_m <  500  THEN 'Early Stage (<$500M)'
        WHEN total_market_usd_m <  1000 THEN 'Growth Stage ($500M–$1B)'
        WHEN total_market_usd_m <  2000 THEN 'Scale Stage ($1B–$2B)'
        ELSE                                 'Mature Stage ($2B+)'
    END AS market_stage,
    CASE WHEN is_projected = 1 THEN '(projected)' ELSE '(actual)' END AS note
FROM market_revenue
ORDER BY year;


-- ── Q10: Full dashboard summary view ─────────────────────
SELECT
    mr.year,
    mr.total_market_usd_m,
    mr.studio_revenue_usd_m,
    d.downloads_bn,
    d.global_share_pct,
    ps.total_players_m,
    ps.esports_viewers_m,
    ps.avg_game_spend_usd,
    mr.is_projected
FROM market_revenue mr
LEFT JOIN downloads d       ON mr.year = d.year
LEFT JOIN player_stats ps   ON mr.year = ps.stat_year
ORDER BY mr.year;
