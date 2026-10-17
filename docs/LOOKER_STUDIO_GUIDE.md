# Google Looker Studio Publishing Guide

## 1. Why Looker Studio Is Chosen
Google Looker Studio provides the cleanest, least complicated path to publishing this project online for free. It runs entirely inside any standard web browser, connects directly to our CSV files, requires no desktop installation or Microsoft tenant licenses, and generates a permanent public URL ready for LinkedIn and resume inclusion.

## 2. Step-by-Step Setup

### Step 1: Access and Data Ingestion
Looker Studio treats all files dropped into a single upload box as pieces of the same table. Because our CSV tables have different column structures, you must add each table as its own distinct data source rather than dragging them all together.

1. Go to lookerstudio.google.com and sign in with any standard Google account.
2. Click Blank Report.
3. In the Add data to report panel, choose the File Upload connector.
4. Drag and drop only fact_traffic_historical.csv. Wait for the status indicator to turn green (Uploaded), then click Add.
5. In the report canvas, go to the top menu bar and click Add data (or Resource > Manage added data sources > Add a data source).
6. Select File Upload again and upload fact_trade_flow_forecast.csv. Click Add.
7. Repeat the Add data step for fact_carrier_revenue_model.csv.

Your report now contains three independent data sources available in the Data panel on the right.

### Step 2: Page 1 - Global Executive Traffic and Resilience
1. Scorecards (Top Row):
   - Make sure fact_traffic_historical is selected as the data source.
   - Add a Scorecard with Metric set to SUM(CTK_Millions). Label it Total Volume (CTK Millions).
   - Add a second Scorecard filtering Cargo_Type = "Scheduled Cargo". Label it Scheduled Cargo.
   - Add a third Scorecard filtering Cargo_Type = "Nonscheduled Cargo". Label it Nonscheduled Charter.
2. Time Series Area Chart:
   - Click Add a chart > Time series chart or Area chart.
   - Dimension: Year.
   - Breakdown Dimension: Cargo_Type.
   - Metric: SUM(CTK_Millions).
   - This visual displays the baseline expansion from 2013, the 2020 passenger belly drop, and the 2021 charter peak.
3. Regional Bar Chart:
   - Click Add a chart > Bar chart.
   - Dimension: Region.
   - Metric: SUM(CTK_Millions).
   - Sort: CTK_Millions descending.
4. Region Dropdown Filter:
   - Click Add a control > Drop-down list.
   - Control field: Region.
   - This allows any visitor to click and isolate specific operating domiciles like Asia Pacific or North America.

### Step 3: Page 2 - Trade Corridors and 20-Year Projections
1. Add a new page using Page > Add page.
2. Corridor Growth Ranking:
   - Click Add a chart > Bar chart (Horizontal).
   - Data Source: Switch data source to fact_trade_flow_forecast in the right-hand Setup panel.
   - Dimension: Trade_Flow.
   - Metric: CAGR_Pct.
   - Sort: CAGR_Pct descending.
   - This cleanly highlights high-growth emerging routes like Domestic India and South Asia to East Asia.
3. Volume Comparison:
   - Click Add a chart > Column chart.
   - Data Source: fact_trade_flow_forecast.
   - Dimension: Trade_Flow.
   - Metrics: Traffic_2023_Billion_CTK and Traffic_2043_Billion_CTK.

### Step 4: Page 3 - Carrier Economics and Revenue
1. Add a third page.
2. Revenue Split Donut:
   - Click Add a chart > Donut chart.
   - Data Source: Switch data source to fact_carrier_revenue_model in the right-hand Setup panel.
   - Dimension: Business_Model.
   - Metric: Revenue_Billion_USD.
   - This shows how express carriers capture 48 percent of industry revenue on only 18 percent of traffic volume.
3. Yield Comparison:
   - Click Add a chart > Bar chart.
   - Data Source: fact_carrier_revenue_model.
   - Dimension: Business_Model.
   - Metric: Avg_Yield_USD_per_CTK.

## 3. Publishing and Portfolio Sharing
1. In the top right corner of Looker Studio, click the Share button.
2. Under Link settings, change Restricted to Anyone on the internet with the link can view.
3. Click Copy link.
4. Paste this live link into your LinkedIn post, GitHub repository README, and resume under your Air Cargo Analysis project entry.
