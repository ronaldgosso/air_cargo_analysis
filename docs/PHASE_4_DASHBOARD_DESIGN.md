# Phase 4: Dashboard Architecture and Visual Specifications

## 1. Design System and Visual Tokens
The dashboard follows international aviation reporting standards, emphasizing clean typography, high contrast, and neutral backgrounds to maintain executive readability.

### Color Tokens
- Navy Background / Headers: #0F1D38
- Secondary Container: #1B2B4C
- Accent Cyan (Traffic Volume): #00A3E0
- Accent Amber (Charter / Disruption): #F59E0B
- Neutral Gray (Gridlines and Borders): #334155
- High Contrast Text: #F8FAFC
- Subdued Label Text: #94A3B8

### Typography
- Primary Font: Segoe UI (Native Power BI standard)
- Title Header: 18 pt, Semi-Bold
- KPI Card Value: 24 pt, Bold
- Chart Titles: 12 pt, Semi-Bold
- Axis Labels and Tooltips: 9 pt, Regular

## 2. Multi-Page Report Layout

### Page 1: Global Executive Overview and Network Resilience
Canvas Size: 16:9 Standard (1280 x 720).
Purpose: Summarize long-term air cargo resilience across macroeconomic shocks from 2013 through 2023.

Visual Component Specifications:
1. Top KPI Strip:
   - Card 1: Total CTK (Current Year: 264.0 Billion).
   - Card 2: Scheduled Share (86.9%).
   - Card 3: Charter Share (13.1%).
   - Card 4: 2021 Peak Disruption Volume (284.6 Billion CTK).
2. Main Trend Visual (Top Center to Right):
   - Type: Stacked Area Chart.
   - X-Axis: dim_date[Year] (2013-2023).
   - Y-Axis: fact_traffic_historical[CTK_Millions].
   - Legend: fact_traffic_historical[Cargo_Type] (Scheduled vs Nonscheduled).
   - Annotation Callout: 2020 belly capacity reduction and 2021 nonscheduled charter peak.
3. Regional Contribution Visual (Bottom Left):
   - Type: Clustered Bar Chart.
   - Y-Axis: dim_region[Region].
   - X-Axis: [Total_CTK_Millions].
   - Data Filter: Year = 2023.
4. Resilience Benchmark Visual (Bottom Right):
   - Type: KPI Gauge.
   - Value: [Pandemic_Recovery_Index].
   - Target: 100% (2019 baseline).

### Page 2: Trade Corridors and Twenty-Year Growth Projections
Purpose: Map trade route expansion and identify emerging manufacturing clusters through 2043.

Visual Component Specifications:
1. Corridor Growth Ranking (Left Half):
   - Type: Horizontal Bar Chart sorted descending.
   - Y-Axis: fact_trade_flow_forecast[Trade_Flow].
   - X-Axis: fact_trade_flow_forecast[CAGR_Pct].
   - Visual Cue: Top growth lanes highlighted (Domestic India at 7.0%, South Asia to East Asia at 7.0%, Africa to East Asia at 5.7%).
2. Absolute Volume Expansion (Top Right):
   - Type: Clustered Column Chart.
   - X-Axis: fact_trade_flow_forecast[Trade_Flow].
   - Series 1: [Base_2023_Traffic_Billion].
   - Series 2: [Projected_2043_Traffic_Billion].
3. Directional Imbalance and Commodity Mix (Bottom Right):
   - Type: 100% Stacked Bar Chart.
   - Y-Axis: fact_commodity_trade_lanes[Trade_Flow] and Direction.
   - X-Axis: fact_commodity_trade_lanes[Share_Pct].
   - Legend: fact_commodity_trade_lanes[Commodity_Category].

### Page 3: Carrier Business Models and Fleet Evolution
Purpose: Analyze airline profitability structures, freighter revenue contribution, and future fleet composition.

Visual Component Specifications:
1. Business Model Revenue Split (Top Left):
   - Type: Donut Chart.
   - Category: fact_carrier_revenue_model[Business_Model].
   - Values: fact_carrier_revenue_model[Revenue_Billion_USD].
   - Center KPI Label: $144 Billion Total Revenue.
2. Yield Differential (Top Right):
   - Type: Column Chart.
   - X-Axis: fact_carrier_revenue_model[Business_Model].
   - Y-Axis: fact_carrier_revenue_model[Avg_Yield_USD_per_CTK].
   - Narrative: Express carriers generate $1.45/CTK compared to $0.39/CTK for combination carriers.
3. Aircraft Delivery Forecast (Bottom Full Width):
   - Type: Clustered Column Chart.
   - X-Axis: fact_freighter_fleet[Freighter_Segment].
   - Y-Axis: fact_freighter_fleet[Deliveries_2024_2043].
   - Secondary Legend: fact_freighter_fleet[Primary_Source_Type].

### Page 4: Scenario Sensitivity and Risk Simulation
Purpose: Provide interactive decision support for fuel cost variations and supply chain shocks.

Visual Component Specifications:
1. Scenario Controls (Left Panel):
   - Type: Single-Select Slicer.
   - Field: param_fuel_scenario[Fuel_Price_Shift_Pct].
   - Range: -30% to +50% in 5% increments.
2. Dynamic Impact Cards:
   - Card 1: Selected Price Shift (Selected_Fuel_Shift_Pct).
   - Card 2: Operating Margin Multiplier (Fuel_Cost_Impact_Multiplier).
   - Card 3: Simulated Industry Margin (Simulated_Industry_Margin_USD_Billion).
3. Risk Matrix Table:
   - Columns: Trade Lane, Primary Risk Factor, Growth Impact.
   - Data Source: Regional economic summaries documented from Boeing WACF.
