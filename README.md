# Global Air Cargo Intelligence and Network Economics

[![Streamlit CI/CD and Automated Data Sync](https://github.com/ronaldgosso/powerBI/actions/workflows/streamlit_deploy.yml/badge.svg)](https://github.com/ronaldgosso/powerBI/actions/workflows/streamlit_deploy.yml)

An enterprise business intelligence and decision-support suite analyzing global air freight traffic, trade lane flows, carrier profitability, and twenty-year capacity forecasts. Grounded in data from the Boeing World Air Cargo Forecast (2024-2043), academic research from the Journal of Air Transport Management, and a live web scraper pulling airport cargo gateway tonnages and jet fuel price indexes.

## Architecture and Components

```
air_cargo_analysis/
├── .github/
│   └── workflows/
│       └── streamlit_deploy.yml         # CI/CD and scheduled data refresh automation
├── app.py                               # Full Streamlit analytics dashboard with Plotly
├── scraper/
│   └── cargo_data_scraper.py            # Live web scraper for hubs and jet fuel
├── scripts/
│   └── consolidate_datasets.py          # Builds master multi-sheet Excel & unified CSV
├── data/
│   ├── fact_traffic_historical.csv      # Regional CTKs (2013-2023) by scheduled/charter
│   ├── fact_trade_flow_forecast.csv     # 20-year corridor forecasts and CAGRs (2024-2043)
│   ├── fact_carrier_revenue_model.csv   # $144B revenue and yield split by business model
│   ├── fact_commodity_trade_lanes.csv   # Directional commodity percentages by corridor
│   ├── fact_freighter_fleet.csv         # 2,845 aircraft deliveries by payload class
│   ├── fact_cargo_hubs_live.csv         # Top cargo airports with tonnages & coordinates
│   ├── fact_jet_fuel_live.csv           # Regional jet fuel market pricing per barrel
│   ├── air_cargo_unified_feed.csv       # Single-table flat feed for 1-click BI ingestion
│   └── air_cargo_analytics_master.xlsx  # Multi-sheet Excel master workbook
├── docs/
│   ├── PHASE_1_REQUIREMENTS.md          # Domain requirements and literature foundation
│   ├── PHASE_2_DATA_DICTIONARY.md       # Star schema design and table specifications
│   ├── PHASE_3_DAX_MODELING.md          # Explicit DAX measures and calculation catalog
│   ├── PHASE_4_DASHBOARD_DESIGN.md      # Visual specifications and page layout blueprints
│   ├── PHASE_5_PORTFOLIO_GUIDE.md       # Resume bullet points and LinkedIn copy
│   └── STREAMLIT_CLOUD_DEPLOYMENT.md    # Streamlit Cloud deployment instructions
├── research_papers/
│   ├── Boeing-WACF-2024.pdf             # Boeing World Air Cargo Forecast 2024-2043
│   └── 1-s2.0-S0969699720304993-main.pdf # Elsevier JATM bibliometric analysis
├── requirements.txt                     # Python dependencies
└── dax_measures.txt                     # Power BI calculation reference
```

## Continuous Deployment to Streamlit Cloud

Streamlit Community Cloud natively implements GitOps continuous deployment. Any commit or merge to the `main` branch immediately triggers an automated redeployment of the live application.

The GitHub Actions workflow (.github/workflows/streamlit_deploy.yml):
1. Verifies Python dependencies against requirements.txt on every push and pull request.
2. Executes the live web scraper to ensure data pipelines and sources remain operational.
3. Tests Streamlit application syntax and data structures prior to production deployment.
4. Runs on a scheduled weekly cron (every Monday at 06:00 UTC) to refresh market data and commit updates to the repository automatically.

## Quick Start (Local)

1. Clone the repository:
   git clone git@github.com:ronaldgosso/air_cargo_analysis.git
2. Install dependencies:
   pip install -r requirements.txt
3. Run the application:
   python -m streamlit run app.py
