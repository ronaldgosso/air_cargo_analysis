# Global Air Cargo Intelligence and Network Economics (Power BI)

An enterprise business intelligence model and decision-support system analyzing global air freight traffic, trade lane flows, carrier profitability, and twenty-year capacity forecasts. Grounded in data from the Boeing World Air Cargo Forecast (2024-2043) and academic research from the Journal of Air Transport Management.

## Repository Architecture

```
powerBI/
├── data/
│   ├── fact_traffic_historical.csv       # Regional CTKs (2013-2023) by scheduled/charter
│   ├── fact_trade_flow_forecast.csv     # 20-year corridor forecasts and CAGRs (2024-2043)
│   ├── fact_carrier_revenue_model.csv   # $144B revenue and yield split by business model
│   ├── fact_commodity_trade_lanes.csv   # Directional commodity percentages by corridor
│   ├── fact_freighter_fleet.csv         # 2,845 aircraft deliveries by payload class
│   ├── param_fuel_scenario.csv          # What-If sensitivity parameters for fuel variation
│   ├── dim_date.csv                     # Calendar dimension spanning 2013-2043
│   └── dim_region.csv                   # Geographic regions and primary hub gateways
├── docs/
│   ├── PHASE_1_REQUIREMENTS.md          # Domain requirements and literature foundation
│   ├── PHASE_2_DATA_DICTIONARY.md       # Star schema design and table specifications
│   ├── PHASE_3_DAX_MODELING.md          # Explicit DAX measures and calculation catalog
│   ├── PHASE_4_DASHBOARD_DESIGN.md      # Visual specifications and page layout blueprints
│   └── PHASE_5_PORTFOLIO_GUIDE.md       # Resume bullet points and LinkedIn copy
├── research_papers/
│   ├── Boeing-WACF-2024.pdf             # Boeing World Air Cargo Forecast 2024-2043
│   └── 1-s2.0-S0969699720304993-main.pdf # Elsevier JATM bibliometric analysis
└── dax_measures.txt                     # Copy-paste DAX script for Power BI Desktop
```

## Data Model and Schema Design

The model implements a Kimball star schema:
- fact_traffic_historical links to dim_date on Year (Many-to-One).
- fact_traffic_historical links to dim_region on Region (Many-to-One).
- fact_trade_flow_forecast links to fact_commodity_trade_lanes on Trade_Flow (One-to-Many).
- param_fuel_scenario provides disconnected slicer inputs for dynamic sensitivity analysis.

## Key DAX Measures
Explicit DAX calculations are cataloged in [dax_measures.txt](file:///C:/Users/Neptune/Documents/Projects/powerBI/dax_measures.txt). Key calculations include:
- Total_CTK_Millions: SUM of cargo tonne-kilometers.
- Charter_Share_Pct: Nonscheduled cargo share tracking network disruption spikes.
- YoY_CTK_Growth_Pct: Period-over-period percentage variance.
- Pandemic_Recovery_Index: Volume relative to the 2019 pre-disruption baseline.
- Simulated_Industry_Margin_USD_Billion: Dynamic operating margin linked to fuel shift slicers.

## Dashboard Pages
1. Global Executive Overview: 2013-2023 traffic resilience, recovery indices, and regional volume shares.
2. Trade Corridors and Forecasts: 2024-2043 growth rankings, absolute volume expansions, and directional trade lane commodity imbalances.
3. Carrier Economics and Fleet Evolution: Revenue yields across express, combination, and all-cargo business models, paired with 20-year aircraft delivery schedules.
4. Scenario Sensitivity Simulator: Interactive jet fuel price variation slider evaluating direct pressure on carrier operating margins.

## Quick Start
1. Open Power BI Desktop.
2. Select Get Data > Text/CSV and import the tables from the data folder.
3. Configure the relationships in Model View as specified in [PHASE_2_DATA_DICTIONARY.md](file:///C:/Users/Neptune/Documents/Projects/powerBI/docs/PHASE_2_DATA_DICTIONARY.md).
4. Create a new measure table and paste the measures from [dax_measures.txt](file:///C:/Users/Neptune/Documents/Projects/powerBI/dax_measures.txt).
5. Build the report pages following the blueprint in [PHASE_4_DASHBOARD_DESIGN.md](file:///C:/Users/Neptune/Documents/Projects/powerBI/docs/PHASE_4_DASHBOARD_DESIGN.md).
