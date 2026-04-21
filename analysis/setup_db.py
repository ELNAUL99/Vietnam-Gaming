"""
Vietnam Gaming Industry — Database Setup & Analysis
File: analysis/setup_db.py

Run this first to:
  1. Create the SQLite database
  2. Load schema + seed data
  3. Run all analytical queries and print results
  4. Export CSVs for further analysis
"""

import sqlite3
import pandas as pd
from pathlib import Path

# ── Paths ─────────────────────────────────────────────────
BASE = Path(__file__).parent.parent
DB_PATH   = BASE / "data" / "vietnam_gaming.db"
SQL_DIR   = BASE / "sql"
DATA_DIR  = BASE / "data"
DATA_DIR.mkdir(exist_ok=True)


def get_connection() -> sqlite3.Connection:
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn


def init_database():
    """Create schema and seed data from SQL files."""
    print("🗄️  Initialising database...")
    conn = get_connection()
    for sql_file in ["01_schema.sql", "02_seed_data.sql"]:
        sql = (SQL_DIR / sql_file).read_text()
        conn.executescript(sql)
    conn.commit()
    conn.close()
    print(f"   ✅ Database ready at: {DB_PATH}\n")


def run_query(sql: str, label: str = "") -> pd.DataFrame:
    conn = get_connection()
    df = pd.read_sql_query(sql, conn)
    conn.close()
    if label:
        print(f"\n{'─'*60}")
        print(f"  {label}")
        print(f"{'─'*60}")
        print(df.to_string(index=False))
    return df


def export_csvs():
    """Export every table as a CSV for external tools / notebooks."""
    tables = [
        "market_revenue", "downloads", "platforms",
        "genres", "player_stats", "publishers", "payment_methods"
    ]
    conn = get_connection()
    for t in tables:
        df = pd.read_sql_query(f"SELECT * FROM {t}", conn)
        path = DATA_DIR / f"{t}.csv"
        df.to_csv(path, index=False)
        print(f"   📄 Exported: {path.name}  ({len(df)} rows)")
    conn.close()


def run_all_analyses():
    """Run all analytical queries from 03_queries.sql, one by one."""
    queries = {
        "Q1 · Year-over-Year Revenue Growth": """
            SELECT year,
                   total_market_usd_m,
                   ROUND(
                       (total_market_usd_m - LAG(total_market_usd_m) OVER (ORDER BY year))
                       / LAG(total_market_usd_m) OVER (ORDER BY year) * 100, 2
                   ) AS yoy_growth_pct,
                   CASE WHEN is_projected=1 THEN 'Projected' ELSE 'Actual' END AS data_type
            FROM market_revenue ORDER BY year
        """,
        "Q2 · Studio Revenue Share": """
            SELECT year, total_market_usd_m, studio_revenue_usd_m,
                   ROUND(studio_revenue_usd_m / total_market_usd_m * 100, 1) AS studio_share_pct
            FROM market_revenue WHERE studio_revenue_usd_m IS NOT NULL ORDER BY year
        """,
        "Q3 · Downloads Growth & Global Share": """
            SELECT year, downloads_bn, global_share_pct,
                   ROUND(
                       (downloads_bn - LAG(downloads_bn) OVER (ORDER BY year))
                       / LAG(downloads_bn) OVER (ORDER BY year) * 100, 2
                   ) AS dl_growth_pct
            FROM downloads ORDER BY year
        """,
        "Q4 · Platform ARPU Comparison": """
            SELECT platform_name, player_share_pct, arpu_usd,
                   ROUND(arpu_usd / (SELECT arpu_usd FROM platforms WHERE platform_name='PC'), 1)
                   AS arpu_vs_pc_ratio
            FROM platforms ORDER BY arpu_usd DESC
        """,
        "Q5 · Genre Market Share Ranked": """
            SELECT genre_name, market_share_pct, player_segment, monetization,
                   RANK() OVER (ORDER BY market_share_pct DESC) AS rank
            FROM genres ORDER BY market_share_pct DESC
        """,
        "Q6 · Esports Viewership & Penetration": """
            SELECT stat_year, esports_viewers_m, total_players_m,
                   ROUND(esports_viewers_m / total_players_m * 100, 1) AS esports_penetration_pct,
                   ROUND(
                       (esports_viewers_m - LAG(esports_viewers_m) OVER (ORDER BY stat_year))
                       / LAG(esports_viewers_m) OVER (ORDER BY stat_year) * 100, 2
                   ) AS viewer_growth_pct
            FROM player_stats ORDER BY stat_year
        """,
        "Q7 · Consumer Spending Gap Analysis": """
            SELECT stat_year, avg_game_spend_usd, avg_recreation_spend_usd,
                   ROUND(avg_game_spend_usd / avg_recreation_spend_usd * 100, 1) AS games_pct_of_recreation,
                   total_players_m,
                   ROUND(avg_game_spend_usd * total_players_m, 1) AS implied_total_spend_usd_m
            FROM player_stats ORDER BY stat_year
        """,
        "Q8 · Top Publishers by Revenue": """
            SELECT RANK() OVER (ORDER BY revenue_usd_m DESC) AS rank,
                   company_name, revenue_usd_m, hq_city, global_reach
            FROM publishers ORDER BY revenue_usd_m DESC
        """,
        "Q9 · Market Stage Classification": """
            SELECT year, total_market_usd_m,
                   CASE
                       WHEN total_market_usd_m <  500  THEN 'Early Stage'
                       WHEN total_market_usd_m <  1000 THEN 'Growth Stage'
                       WHEN total_market_usd_m <  2000 THEN 'Scale Stage'
                       ELSE                                  'Mature Stage'
                   END AS market_stage,
                   CASE WHEN is_projected=1 THEN '(projected)' ELSE '(actual)' END AS note
            FROM market_revenue ORDER BY year
        """,
        "Q10 · Full Dashboard Summary View": """
            SELECT mr.year, mr.total_market_usd_m, mr.studio_revenue_usd_m,
                   d.downloads_bn, d.global_share_pct,
                   ps.total_players_m, ps.esports_viewers_m, ps.avg_game_spend_usd,
                   mr.is_projected
            FROM market_revenue mr
            LEFT JOIN downloads d     ON mr.year = d.year
            LEFT JOIN player_stats ps ON mr.year = ps.stat_year
            ORDER BY mr.year
        """,
    }

    dfs = {}
    for label, sql in queries.items():
        dfs[label] = run_query(sql, label)
    return dfs


def key_insights():
    """Print a quick narrative summary of the most important findings."""
    conn = get_connection()

    revenue_2024 = pd.read_sql_query(
        "SELECT total_market_usd_m FROM market_revenue WHERE year=2024", conn
    ).iloc[0, 0]

    revenue_2029 = pd.read_sql_query(
        "SELECT total_market_usd_m FROM market_revenue WHERE year=2029", conn
    ).iloc[0, 0]

    top_platform = pd.read_sql_query(
        "SELECT platform_name, player_share_pct, arpu_usd FROM platforms ORDER BY arpu_usd DESC LIMIT 1", conn
    ).iloc[0]

    top_publisher = pd.read_sql_query(
        "SELECT company_name, revenue_usd_m FROM publishers ORDER BY revenue_usd_m DESC LIMIT 1", conn
    ).iloc[0]

    conn.close()

    growth = round((revenue_2029 / revenue_2024 - 1) * 100, 1)

    print("\n" + "═"*60)
    print("  🎮 KEY INSIGHTS — VIETNAM GAMING INDUSTRY")
    print("═"*60)
    print(f"  • 2024 market size        : ${revenue_2024:.0f}M")
    print(f"  • 2029 projected size     : ${revenue_2029:.0f}M  (+{growth}%)")
    print(f"  • Dominant platform       : {top_platform['platform_name']} ({top_platform['player_share_pct']}% of players, ARPU ${top_platform['arpu_usd']})")
    print(f"  • Top publisher (2023)    : {top_publisher['company_name']} (${top_publisher['revenue_usd_m']}M)")
    print(f"  • Global download rank    : #1 on Google Play (2024)")
    print(f"  • VN share of global DLs  : 37.3% — ~1 in 3 games worldwide")
    print("═"*60 + "\n")


if __name__ == "__main__":
    init_database()
    run_all_analyses()
    print("\n📦 Exporting CSVs...")
    export_csvs()
    key_insights()
    print("✅  All done! Run `streamlit run app.py` to launch the dashboard.\n")
