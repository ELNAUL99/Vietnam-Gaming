"""
Vietnam Gaming Industry — Streamlit Dashboard
File: app.py

Run: streamlit run app.py
"""

import sqlite3
from pathlib import Path
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import streamlit as st

# ── Config ────────────────────────────────────────────────
st.set_page_config(
    page_title="🎮 Vietnam Gaming Industry",
    page_icon="🎮",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DB_PATH = Path(__file__).parent / "data" / "vietnam_gaming.db"

# ── Colour Palette ─────────────────────────────────────────
NEON_GREEN  = "#00FF88"
NEON_BLUE   = "#00C8FF"
NEON_ORANGE = "#FF6B35"
GOLD        = "#FFD700"
DARK_BG     = "#0a0e1a"
CARD_BG     = "#0f1629"

PLOTLY_THEME = dict(
    paper_bgcolor=CARD_BG,
    plot_bgcolor=CARD_BG,
    font=dict(color="#ccd6f6", family="monospace"),
    xaxis=dict(gridcolor="#1e2d4a", linecolor="#1e2d4a"),
    yaxis=dict(gridcolor="#1e2d4a", linecolor="#1e2d4a"),
    legend=dict(bgcolor=CARD_BG, bordercolor="#1e2d4a"),
)

# ── Custom CSS ─────────────────────────────────────────────
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@700;900&family=Space+Mono:wght@400;700&display=swap');

    html, body, [class*="css"] {
        background-color: #0a0e1a;
        color: #ccd6f6;
        font-family: 'Space Mono', monospace;
    }
    .block-container { padding: 1.5rem 2.5rem; max-width: 1400px; }

    /* Header */
    .hero-title {
        font-family: 'Orbitron', sans-serif;
        font-size: 2.4rem;
        font-weight: 900;
        background: linear-gradient(135deg, #fff, #00FF88, #00C8FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        line-height: 1.1;
        margin-bottom: 0.25rem;
    }
    .hero-sub { color: #556080; font-size: 0.7rem; letter-spacing: 0.15em; }

    /* Metric cards */
    [data-testid="metric-container"] {
        background: #0f1629;
        border: 1px solid #1e2d4a;
        border-radius: 10px;
        padding: 1rem 1.2rem;
    }
    [data-testid="metric-container"] label { color: #8899bb !important; font-size: 0.65rem !important; letter-spacing: 0.12em; text-transform: uppercase; }
    [data-testid="metric-container"] [data-testid="stMetricValue"] { color: #00FF88 !important; font-family: 'Orbitron', sans-serif !important; }
    [data-testid="metric-container"] [data-testid="stMetricDelta"] { font-size: 0.7rem; }

    /* Tabs */
    .stTabs [data-baseweb="tab-list"] { background: #0f1629; border-bottom: 1px solid #1e2d4a; gap: 0; }
    .stTabs [data-baseweb="tab"] { color: #556080; font-family: 'Space Mono', monospace; font-size: 0.7rem; letter-spacing: 0.1em; }
    .stTabs [aria-selected="true"] { color: #00FF88 !important; border-bottom: 2px solid #00FF88 !important; }

    /* Section labels */
    .section-label {
        color: #ccd6f6;
        font-family: 'Orbitron', sans-serif;
        font-size: 0.7rem;
        letter-spacing: 0.2em;
        text-transform: uppercase;
        border-left: 3px solid #00FF88;
        padding-left: 10px;
        margin-bottom: 0.6rem;
    }
    hr { border-color: #1e2d4a; }
    .stDataFrame { background: #0f1629; }
    div[data-testid="stTable"] table { background: #0f1629; }
</style>
""", unsafe_allow_html=True)


# ── DB Helper ─────────────────────────────────────────────
@st.cache_data
def query(sql: str) -> pd.DataFrame:
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df


# ── Load data ─────────────────────────────────────────────
rev       = query("SELECT * FROM market_revenue ORDER BY year")
dl        = query("SELECT * FROM downloads ORDER BY year")
platforms = query("SELECT * FROM platforms")
genres    = query("SELECT * FROM genres ORDER BY market_share_pct DESC")
players   = query("SELECT * FROM player_stats ORDER BY stat_year")
publishers= query("SELECT * FROM publishers ORDER BY revenue_usd_m DESC")
payments  = query("SELECT * FROM payment_methods")


# ── Header ─────────────────────────────────────────────────
st.markdown('<p class="hero-title">VIETNAM GAMING<br>INDUSTRY</p>', unsafe_allow_html=True)
st.markdown('<p class="hero-sub">🇻🇳 Market Intelligence Dashboard &nbsp;·&nbsp; 2017–2029 &nbsp;·&nbsp; Sources: Statista · GameGeek · IMARC · Antom · Xsolla</p>', unsafe_allow_html=True)
st.markdown("---")

# ── KPI Row ────────────────────────────────────────────────
k1, k2, k3, k4, k5, k6 = st.columns(6)
k1.metric("Total Market 2025E",    "$1.66B",   "↑ 9.77% CAGR to 2029")
k2.metric("VN Studio Revenue",     "$315M",    "↑ 36.4% → $430M in 2025")
k3.metric("Downloads 2024",        "9.6B",     "#1 Google Play globally")
k4.metric("Active Players",        "58.5M",    ">50% of population")
k5.metric("Mobile Share",          "86.6%",    "ARPU $53.8")
k6.metric("Global DL Share",       "37.3%",    "~1 in 3 games worldwide")

st.markdown("---")

# ── Tabs ───────────────────────────────────────────────────
tab1, tab2, tab3, tab4 = st.tabs([
    "📈  Revenue & Growth",
    "📥  Downloads",
    "👥  Players & Platforms",
    "⚔️  Esports & Publishers",
])

# ────────────────────────────────────────────────────────────
# TAB 1 — Revenue & Growth
# ────────────────────────────────────────────────────────────
with tab1:
    st.markdown('<p class="section-label">Total Market vs VN Studio Revenue (USD millions)</p>', unsafe_allow_html=True)

    fig = make_subplots(specs=[[{"secondary_y": True}]])

    actual = rev[rev["is_projected"] == 0]
    proj   = rev[rev["is_projected"] == 1]

    fig.add_trace(go.Scatter(
        x=actual["year"], y=actual["total_market_usd_m"],
        mode="lines+markers", name="Total Market (Actual)",
        line=dict(color=NEON_GREEN, width=2.5),
        marker=dict(size=7)
    ))
    fig.add_trace(go.Scatter(
        x=proj["year"], y=proj["total_market_usd_m"],
        mode="lines+markers", name="Total Market (Projected)",
        line=dict(color=NEON_GREEN, width=2, dash="dash"),
        marker=dict(size=6, symbol="diamond")
    ))
    fig.add_trace(go.Scatter(
        x=actual["year"], y=actual["studio_revenue_usd_m"],
        mode="lines+markers", name="VN Studios (Actual)",
        line=dict(color=NEON_BLUE, width=2),
        marker=dict(size=6)
    ))
    fig.add_trace(go.Scatter(
        x=proj["year"], y=proj["studio_revenue_usd_m"],
        mode="lines+markers", name="VN Studios (Projected)",
        line=dict(color=NEON_BLUE, width=1.5, dash="dot"),
        marker=dict(size=5, symbol="diamond")
    ))
    fig.update_layout(**PLOTLY_THEME, height=360,
                      margin=dict(t=10, b=30),
                      yaxis_title="USD (millions)")
    st.plotly_chart(fig, use_container_width=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown('<p class="section-label">YoY Growth Rate (%)</p>', unsafe_allow_html=True)
        rev2 = rev.copy()
        rev2["yoy_pct"] = rev2["total_market_usd_m"].pct_change() * 100
        rev2 = rev2.dropna(subset=["yoy_pct"])
        fig2 = px.bar(
            rev2, x="year", y="yoy_pct",
            color="is_projected",
            color_discrete_map={0: NEON_GREEN, 1: "#226644"},
            labels={"yoy_pct": "Growth %", "is_projected": "Projected"},
        )
        fig2.update_layout(**PLOTLY_THEME, height=280, margin=dict(t=10, b=20),
                           showlegend=False)
        fig2.update_traces(marker_line_width=0)
        st.plotly_chart(fig2, use_container_width=True)

    with col2:
        st.markdown('<p class="section-label">Studio Revenue as % of Total Market</p>', unsafe_allow_html=True)
        rev3 = rev.dropna(subset=["studio_revenue_usd_m"]).copy()
        rev3["studio_share"] = rev3["studio_revenue_usd_m"] / rev3["total_market_usd_m"] * 100
        fig3 = px.area(
            rev3, x="year", y="studio_share",
            labels={"studio_share": "Studio Share (%)"},
            color_discrete_sequence=[NEON_ORANGE],
        )
        fig3.update_layout(**PLOTLY_THEME, height=280, margin=dict(t=10, b=20))
        st.plotly_chart(fig3, use_container_width=True)

    with st.expander("🗄️  Raw data — market_revenue table"):
        st.dataframe(rev, use_container_width=True)


# ────────────────────────────────────────────────────────────
# TAB 2 — Downloads
# ────────────────────────────────────────────────────────────
with tab2:
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown('<p class="section-label">Annual Downloads by VN Studios (Billions)</p>', unsafe_allow_html=True)
        fig = px.bar(
            dl, x="year", y="downloads_bn",
            color="is_projected",
            color_discrete_map={0: NEON_BLUE, 1: "#114466"},
            text="downloads_bn",
            labels={"downloads_bn": "Downloads (Bn)", "is_projected": "Projected"},
        )
        fig.update_traces(texttemplate="%{text}B", textposition="outside",
                          marker_line_width=0)
        fig.update_layout(**PLOTLY_THEME, height=340, margin=dict(t=30, b=20),
                          showlegend=False)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<p class="section-label">Global Market Share of Downloads (%)</p>', unsafe_allow_html=True)
        fig2 = go.Figure(go.Scatter(
            x=dl["year"], y=dl["global_share_pct"],
            mode="lines+markers+text",
            line=dict(color=GOLD, width=2.5),
            marker=dict(size=9, color=GOLD),
            text=dl["global_share_pct"].apply(lambda v: f"{v}%"),
            textposition="top center",
        ))
        fig2.update_layout(**PLOTLY_THEME, height=340, margin=dict(t=30, b=20),
                           yaxis_title="Global Share (%)")
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<p class="section-label">Downloads Growth Rate (YoY %)</p>', unsafe_allow_html=True)
    dl2 = dl.copy()
    dl2["growth_pct"] = dl2["downloads_bn"].pct_change() * 100
    dl2 = dl2.dropna(subset=["growth_pct"])
    fig3 = px.line(
        dl2, x="year", y="growth_pct",
        markers=True,
        labels={"growth_pct": "YoY Growth (%)"},
        color_discrete_sequence=[NEON_ORANGE],
    )
    fig3.update_layout(**PLOTLY_THEME, height=250, margin=dict(t=10, b=20))
    st.plotly_chart(fig3, use_container_width=True)

    with st.expander("🗄️  Raw data — downloads table"):
        st.dataframe(dl, use_container_width=True)


# ────────────────────────────────────────────────────────────
# TAB 3 — Players & Platforms
# ────────────────────────────────────────────────────────────
with tab3:
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown('<p class="section-label">Platform Share (%)</p>', unsafe_allow_html=True)
        fig = px.pie(
            platforms, names="platform_name", values="player_share_pct",
            hole=0.5,
            color_discrete_sequence=[NEON_GREEN, NEON_BLUE, NEON_ORANGE],
        )
        fig.update_layout(**PLOTLY_THEME, height=280, margin=dict(t=10, b=10),
                          showlegend=True)
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<p class="section-label">Platform ARPU (USD/year)</p>', unsafe_allow_html=True)
        fig2 = px.bar(
            platforms, x="platform_name", y="arpu_usd",
            color="platform_name",
            color_discrete_sequence=[NEON_GREEN, NEON_BLUE, NEON_ORANGE],
            text="arpu_usd",
            labels={"arpu_usd": "ARPU ($)"},
        )
        fig2.update_traces(texttemplate="$%{text}", textposition="outside",
                           marker_line_width=0)
        fig2.update_layout(**PLOTLY_THEME, height=280, margin=dict(t=30, b=10),
                           showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    with col3:
        st.markdown('<p class="section-label">Genre Market Share (%)</p>', unsafe_allow_html=True)
        fig3 = px.pie(
            genres, names="genre_name", values="market_share_pct",
            color_discrete_sequence=[NEON_GREEN, NEON_BLUE, NEON_ORANGE, GOLD, "#BF5FFF", "#555"],
        )
        fig3.update_layout(**PLOTLY_THEME, height=280, margin=dict(t=10, b=10))
        st.plotly_chart(fig3, use_container_width=True)

    st.markdown('<p class="section-label">Total Players & Avg Game Spend Over Time</p>', unsafe_allow_html=True)
    fig4 = make_subplots(specs=[[{"secondary_y": True}]])
    fig4.add_trace(go.Bar(
        x=players["stat_year"], y=players["total_players_m"],
        name="Total Players (M)", marker_color=NEON_BLUE, opacity=0.8
    ))
    fig4.add_trace(go.Scatter(
        x=players["stat_year"], y=players["avg_game_spend_usd"],
        mode="lines+markers", name="Avg Game Spend ($/yr)",
        line=dict(color=GOLD, width=2.5), marker=dict(size=7)
    ), secondary_y=True)
    fig4.update_layout(**PLOTLY_THEME, height=300, margin=dict(t=10, b=20),
                       yaxis_title="Players (M)",
                       yaxis2_title="Avg Spend (USD)")
    st.plotly_chart(fig4, use_container_width=True)

    with st.expander("🗄️  Raw data — platforms & genres tables"):
        c1, c2 = st.columns(2)
        c1.dataframe(platforms, use_container_width=True)
        c2.dataframe(genres, use_container_width=True)


# ────────────────────────────────────────────────────────────
# TAB 4 — Esports & Publishers
# ────────────────────────────────────────────────────────────
with tab4:
    col1, col2 = st.columns([3, 2])

    with col1:
        st.markdown('<p class="section-label">Esports Viewership Growth (Millions)</p>', unsafe_allow_html=True)
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            x=players["stat_year"], y=players["esports_viewers_m"],
            mode="lines+markers",
            fill="tozeroy",
            fillcolor=f"rgba(255,107,53,0.15)",
            line=dict(color=NEON_ORANGE, width=2.5),
            marker=dict(size=8, color=NEON_ORANGE),
            name="Esports Viewers (M)",
        ))
        fig.update_layout(**PLOTLY_THEME, height=300, margin=dict(t=10, b=20))
        st.plotly_chart(fig, use_container_width=True)

    with col2:
        st.markdown('<p class="section-label">Broadband Subscriptions (M)</p>', unsafe_allow_html=True)
        fig2 = px.bar(
            players, x="stat_year", y="broadband_subs_m",
            labels={"broadband_subs_m": "Subs (M)"},
            color_discrete_sequence=[NEON_BLUE],
            text="broadband_subs_m",
        )
        fig2.update_traces(texttemplate="%{text}M", textposition="outside",
                           marker_line_width=0)
        fig2.update_layout(**PLOTLY_THEME, height=300, margin=dict(t=30, b=20),
                           showlegend=False)
        st.plotly_chart(fig2, use_container_width=True)

    st.markdown('<p class="section-label">Top Vietnamese Game Publishers by Revenue (USD M)</p>', unsafe_allow_html=True)
    fig3 = px.bar(
        publishers, x="revenue_usd_m", y="company_name",
        orientation="h",
        color="revenue_usd_m",
        color_continuous_scale=[[0, "#1e2d4a"], [1, NEON_GREEN]],
        text="revenue_usd_m",
        labels={"revenue_usd_m": "Revenue ($M)", "company_name": ""},
    )
    fig3.update_traces(texttemplate="$%{text}M", textposition="outside",
                       marker_line_width=0)
    fig3.update_layout(**PLOTLY_THEME, height=300, margin=dict(t=10, b=20),
                       coloraxis_showscale=False)
    fig3.update_yaxes(categoryorder="total ascending")
    st.plotly_chart(fig3, use_container_width=True)

    with st.expander("🗄️  Raw data — publishers & player_stats tables"):
        c1, c2 = st.columns(2)
        c1.dataframe(publishers, use_container_width=True)
        c2.dataframe(players, use_container_width=True)

# ── Footer ─────────────────────────────────────────────────
st.markdown("---")
st.markdown("""
<div style="color:#334060; font-size:0.62rem; text-align:center; font-family:monospace; line-height:2;">
    Data Sources: Statista Market Insights · GameGeek (VnEconomy) · IMARC Group · Antom Vietnam Gaming & Payment Report · Xsolla Blog · VietnamPlus &nbsp;|&nbsp;
    Built with Python · SQLite · Pandas · Plotly · Streamlit
</div>
""", unsafe_allow_html=True)