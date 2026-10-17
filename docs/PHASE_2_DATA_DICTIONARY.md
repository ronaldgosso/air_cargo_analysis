# Phase 2: Star Schema Data Architecture and Data Dictionary

## 1. Schema Overview
The analytical model follows a Kimball dimensional design. The central transactional observations reflect global air cargo traffic volumes, trade lane flows, and revenue economics, connected to date and regional geographic dimensions.

### Model Relationships
1. fact_traffic_historical (Year) to dim_date (Year), Many-to-One
2. fact_traffic_historical (Region) to dim_region (Region), Many-to-One
3. fact_trade_flow_forecast (Trade_Flow) to fact_commodity_trade_lanes (Trade_Flow), One-to-Many

## 2. Table Specifications

### fact_traffic_historical.csv
Grain: One row per Region, Calendar Year, and Cargo Type.
Source: Boeing World Air Cargo Forecast 2024 Traffic Database (Appendix, pp. 25-26).
- Year: Integer. Calendar year from 2013 to 2023.
- Region: String. Geographic operating domicile (Africa, Asia Pacific, Europe, Latin America, Middle East, North America, Russia and Central Asia, South Asia).
- Cargo_Type: String. Scheduled Cargo or Nonscheduled Cargo (Charter).
- CTK_Millions: Decimal. Cargo Tonne-Kilometers flown in millions.

### fact_trade_flow_forecast.csv
Grain: One row per Major Air Trade Flow Corridor.
Source: Boeing World Air Cargo Forecast 2024 (Executive Summary and Flow Forecasts, pp. 2, 7-20).
- Trade_Flow: String. Corridor name (e.g., East Asia - North America).
- Flow_Category: String. Inter-regional or Regional.
- Traffic_2023_Billion_CTK: Decimal. Base year volume in billion CTKs.
- Added_Traffic_thru_2043_Billion_CTK: Decimal. Projected incremental volume through 2043.
- Traffic_2043_Billion_CTK: Decimal. Total projected volume in 2043.
- CAGR_Pct: Decimal. Twenty-year compound annual growth rate percentage.

### fact_carrier_revenue_model.csv
Grain: One row per Airline Operating Model.
Source: Boeing World Air Cargo Forecast 2024 (Industry Overview, p. 4).
- Business_Model: String. Express Carriers, Combination Carriers, All-Cargo Carriers, Passenger Belly Only.
- Revenue_Billion_USD: Decimal. 2023 global revenue in billions USD.
- Revenue_Share_Pct: Decimal. Percentage of global air cargo revenue.
- Traffic_Share_Pct: Decimal. Percentage of global cargo volume transported.
- Avg_Yield_USD_per_CTK: Decimal. Average revenue yield per CTK.
- Primary_Cargo_Type: String. Core freight operational focus.

### fact_commodity_trade_lanes.csv
Grain: One row per Trade Corridor, Direction, and Commodity Group.
Source: Boeing World Air Cargo Forecast 2024 (Corridor Analysis, pp. 7-15).
- Trade_Flow: String. Corridor identifier.
- Origin_Region: String. Source territory.
- Destination_Region: String. Destination territory.
- Commodity_Category: String. Industrial sector (e.g., Machinery and Electrical, Perishables, Chemicals).
- Share_Pct: Decimal. Percentage of directional trade volume.

### fact_freighter_fleet.csv
Grain: One row per Aircraft Payload Class.
Source: Boeing World Air Cargo Forecast 2024 (Fleet Forecast, pp. 21-22).
- Freighter_Segment: String. Standard Body, Medium Widebody, Large Widebody.
- Payload_Tonnes_Range: String. Operational capacity classification.
- Typical_Aircraft_Models: String. Common aircraft types.
- Deliveries_2024_2043: Integer. Expected delivery count over twenty years.
- Share_of_Deliveries_Pct: Decimal. Percentage share of new deliveries.
- Primary_Source_Type: String. Factory production versus passenger conversion share.

### dim_date.csv
Grain: One row per Calendar Year.
- Year: Integer. 2013 to 2043.
- Decade: String. 2010s, 2020s, 2030s, 2040s.
- Era: String. Historical (2013-2023) or Forecast (2024-2043).

### dim_region.csv
Grain: One row per Geographic Region.
- Region: String. Region name matching fact tables.
- Geographic_Tier: String. Market classification (Dominant, Mature, High Growth, Emerging, Hub Transit, Transition).
- Major_Cargo_Gateways: String. Primary airport codes and hub locations.
