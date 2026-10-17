# Google Looker Studio Publishing Guide

## 1. Why Looker Studio Is Chosen
Google Looker Studio provides the cleanest, least complicated path to publishing this project online for free. It runs entirely inside any standard web browser, connects directly to our CSV files, requires no desktop installation or Microsoft tenant licenses, and generates a permanent public URL ready for LinkedIn and resume inclusion.

## 2. Automated Single-File Setup
To eliminate the friction of uploading multiple files and managing schema errors, an automated consolidation script generated a single flat dataset: [air_cargo_unified_feed.csv](file:///C:/Users/Neptune/Documents/Projects/powerBI/data/air_cargo_unified_feed.csv), alongside a multi-sheet Excel workbook: [air_cargo_analytics_master.xlsx](file:///C:/Users/Neptune/Documents/Projects/powerBI/data/air_cargo_analytics_master.xlsx).

### Step 1: Ingest the Unified Dataset
1. Go to lookerstudio.google.com and click Blank Report.
2. Select the File Upload connector.
3. Drag and drop only air_cargo_unified_feed.csv from the data folder.
4. Wait for the green status checkmark (Uploaded), then click Add to Report.

Because all records live in a single unified table with a Record_Type column, Looker Studio ingests everything in one operation without header conflicts.

### Step 2: Page 1 - Global Executive Traffic and Resilience
1. Scorecards:
   - Add a Scorecard with Metric: SUM(CTK_Millions).
   - Under Filter, click Add a filter > Name it Filter Historical > Select Record_Type = "Historical Traffic".
   - Label the scorecard Total Global Volume (CTK Millions).
2. Traffic Trajectory Chart:
   - Click Add a chart > Time series chart or Area chart.
   - Dimension: Year.
   - Breakdown Dimension: Cargo_Type.
   - Metric: SUM(CTK_Millions).
   - Filter: Record_Type = "Historical Traffic".
3. Regional Bar Chart:
   - Click Add a chart > Bar chart.
   - Dimension: Region.
   - Metric: SUM(CTK_Millions).
   - Filter: Record_Type = "Historical Traffic" AND Year = 2023.
4. Region Dropdown Filter:
   - Click Add a control > Drop-down list.
   - Control field: Region.

### Step 3: Page 2 - Trade Corridors and 20-Year Projections
1. Add a second page via Page > Add page.
2. Corridor Growth Ranking:
   - Click Add a chart > Bar chart (Horizontal).
   - Dimension: Trade_Flow.
   - Metric: MAX(CAGR_Pct).
   - Sort: CAGR_Pct descending.
   - Filter: Record_Type = "Corridor Forecast".
3. Volume Comparison:
   - Click Add a chart > Column chart.
   - Dimension: Trade_Flow.
   - Metric: SUM(Billion_CTK).
   - Filter: Record_Type = "Corridor Forecast".

### Step 4: Page 3 - Carrier Economics and Fleet
1. Add a third page.
2. Revenue Split Donut:
   - Click Add a chart > Donut chart.
   - Dimension: Business_Model.
   - Metric: SUM(Revenue_Billion_USD).
   - Filter: Record_Type = "Carrier Economics".
3. Yield Comparison:
   - Click Add a chart > Bar chart.
   - Dimension: Business_Model.
   - Metric: MAX(Avg_Yield_USD_per_CTK).
   - Filter: Record_Type = "Carrier Economics".
4. Fleet Deliveries:
   - Click Add a chart > Column chart.
   - Dimension: Cargo_Type (Segment).
   - Metric: SUM(Deliveries_Count).
   - Filter: Record_Type = "Fleet Deliveries".

## 3. Publishing and Portfolio Sharing
1. In the top right corner of Looker Studio, click the Share button.
2. Under Link settings, change Restricted to Anyone on the internet with the link can view.
3. Click Copy link.
4. Paste this live link into your LinkedIn post, GitHub repository README, and resume under your Air Cargo Analysis project entry.
