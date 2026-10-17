# Streamlit Application and Free Cloud Deployment Guide

## 1. Architecture Overview
This application replaces the manual spreadsheet workflow with an automated interactive dashboard suite. Built with Streamlit, Plotly, and BeautifulSoup, it integrates macroeconomic forecasts from the Boeing World Air Cargo Forecast (2024-2043), academic findings from the Journal of Air Transport Management, and a live web scraper pulling global hub tonnages and jet fuel price benchmarks.

## 2. Included Capabilities
1. Global Overview (2013-2023): Eleven-year historical traffic area charts, pre-crisis baseline recovery tracking, and regional domicile volume distributions.
2. Trade Corridors (2024-2043): Growth rankings sorted by compound annual growth rate, twenty-year traffic expansion columns, and directional commodity imbalance bars.
3. Carrier Economics and Fleet Mix: Revenue splits across four airline operating models, yield spreads ($1.45/CTK express versus $0.39/CTK combination), and 2,845 projected freighter deliveries.
4. Live Scraped Data Pipeline: Integrated web scraper pulling verified operational tonnage for top cargo gateways (Hong Kong HKG, Shanghai PVG, Anchorage ANC, Louisville SDF, Memphis MEM) and regional jet fuel price indexes, with a real-time refresh trigger in the interface.
5. Strategic Sensitivity Simulator: Interactive jet fuel price variance slider evaluating industry operating margin compression.

## 3. Local Execution
To run the dashboard locally on your workstation:
1. Open PowerShell in the project directory.
2. Run: python -m streamlit run app.py
3. The dashboard opens automatically in your default browser at http://localhost:8501.

## 4. Free Cloud Hosting on Streamlit Community Cloud
Streamlit Community Cloud hosts Python applications directly from GitHub for free with zero server configuration.

Deployment Steps:
1. Go to share.streamlit.io and sign in with your GitHub account.
2. Click Create app or New app.
3. Select your repository: ronaldgosso/powerBI.
4. Set Branch to main.
5. Set Main file path to app.py.
6. Click Deploy.

Streamlit automatically detects requirements.txt, installs dependencies, and deploys your application to a permanent public URL (such as https://ronaldgosso-aircargo.streamlit.app). That link is fully public and ready to embed directly into LinkedIn posts and resume project sections.
