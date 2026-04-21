# 🎮 Vietnam Gaming Industry — Data Analysis Project

A full data analysis pet project on Vietnam's gaming market using **Python**, **SQLite**, and **Streamlit**.

---

## 📁 Project Structure

```
vietnam_gaming/
├── app.py                        # Streamlit dashboard
├── requirements.txt
├── README.md
├── data/
│   ├── vietnam_gaming.db         # SQLite database (auto-generated)
│   ├── market_revenue.csv        # Exported CSVs for notebooks
│   ├── downloads.csv
│   ├── platforms.csv
│   ├── genres.csv
│   ├── player_stats.csv
│   ├── publishers.csv
│   └── payment_methods.csv
├── sql/
│   ├── 01_schema.sql             # Table definitions
│   ├── 02_seed_data.sql          # All data rows
│   └── 03_queries.sql            # 10 analytical queries
└── analysis/
    └── setup_db.py               # DB initialiser + query runner
```

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Set up the database & run all SQL queries
```bash
cd vietnam_gaming
python analysis/setup_db.py
```
This will:
- Create `data/vietnam_gaming.db` (SQLite)
- Run all 10 analytical SQL queries and print results
- Export each table as a CSV to `data/`

### 3. Launch the Streamlit dashboard
```bash
streamlit run app.py
```
Open http://localhost:8501 in your browser.

---

## 📊 What's Inside

### Database Tables (SQL)
| Table | Description |
|---|---|
| `market_revenue` | Total market + VN studio revenue 2017–2029 |
| `downloads` | Annual downloads + global market share |
| `platforms` | Mobile / PC / Console split + ARPU |
| `genres` | Game genre breakdown + monetization type |
| `player_stats` | Players, esports viewers, spend per year |
| `publishers` | Top VN publishers + revenue |
| `payment_methods` | MoMo, ZaloPay, bank, cards |

### Analytical SQL Queries
1. Year-over-year revenue growth rate
2. Studio revenue as % of total market
3. Downloads growth & global share trend
4. Platform ARPU comparison (mobile is 15× higher than PC)
5. Genre market share ranked
6. Esports viewership & penetration %
7. Consumer spending gap analysis
8. Top publishers by revenue
9. Market stage classification (Early → Growth → Scale → Mature)
10. Full dashboard summary JOIN across all tables

### Dashboard Tabs (Streamlit)
- **📈 Revenue & Growth** — line chart, YoY bar chart, studio share area
- **📥 Downloads** — bar chart, global share line, growth rate
- **👥 Players & Platforms** — donut charts, ARPU bars, player trend
- **⚔️ Esports & Publishers** — viewership area, broadband bar, publisher ranking

---

## 🌍 Key Findings

| Metric | Value |
|---|---|
| Market size 2024 | $1.50B |
| Market size 2029E | $2.42B (CAGR 9.77%) |
| VN studio revenue 2024 | $315M → $430M+ in 2025 |
| Downloads 2024 | 9.6B (#1 on Google Play globally) |
| Active players | 58.5M (>50% of population) |
| Mobile dominance | 86.6% of players, ARPU $53.8 |
| Global DL share | 37.3% — ~1 in 3 games worldwide |
| Avg spend per gamer | ~$5/year (market driven by volume) |
| User acquisition cost | $0.10 (vs $2–$5 in US/Japan) |

---

## 📤 Where to Publish

| Platform | What to post |
|---|---|
| **Kaggle** | Upload the Jupyter notebook version with SQL + pandas analysis |
| **GitHub Pages** | Host the full repo — great for portfolio |
| **Streamlit Community Cloud** | Deploy `app.py` free at share.streamlit.io |
| **Medium / Hashnode** | Write a data story article with charts |
| **LinkedIn** | Post as a case study with 3–4 key charts |
| **Tableau Public** | Import the CSVs and build a no-code viz |

---

## 🔧 Tech Stack
- **Python 3.10+** — pandas, plotly, streamlit
- **SQLite** — via Python's built-in `sqlite3` module
- **Plotly Express** — interactive charts
- **Streamlit** — dashboard UI

---

*Data sources: Statista, GameGeek/VnEconomy, IMARC Group, Antom, Xsolla (2024–2025)*
