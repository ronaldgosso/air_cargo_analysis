import os
import pandas as pd

def build_consolidated_datasets():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    data_dir = os.path.join(base_dir, 'data')

    # Load source CSVs
    hist_df = pd.read_csv(os.path.join(data_dir, 'fact_traffic_historical.csv'))
    forecast_df = pd.read_csv(os.path.join(data_dir, 'fact_trade_flow_forecast.csv'))
    carrier_df = pd.read_csv(os.path.join(data_dir, 'fact_carrier_revenue_model.csv'))
    commodity_df = pd.read_csv(os.path.join(data_dir, 'fact_commodity_trade_lanes.csv'))
    fleet_df = pd.read_csv(os.path.join(data_dir, 'fact_freighter_fleet.csv'))
    dim_date_df = pd.read_csv(os.path.join(data_dir, 'dim_date.csv'))
    dim_region_df = pd.read_csv(os.path.join(data_dir, 'dim_region.csv'))

    # 1. Generate Multi-Tab Excel Workbook
    excel_path = os.path.join(data_dir, 'air_cargo_analytics_master.xlsx')
    with pd.ExcelWriter(excel_path, engine='openpyxl') as writer:
        hist_df.to_excel(writer, sheet_name='Historical_Traffic', index=False)
        forecast_df.to_excel(writer, sheet_name='Corridor_Forecast', index=False)
        carrier_df.to_excel(writer, sheet_name='Carrier_Revenue_Yield', index=False)
        commodity_df.to_excel(writer, sheet_name='Commodity_Mix', index=False)
        fleet_df.to_excel(writer, sheet_name='Freighter_Fleet', index=False)
        dim_region_df.to_excel(writer, sheet_name='Region_Dimension', index=False)
        dim_date_df.to_excel(writer, sheet_name='Date_Dimension', index=False)

    print(f"Generated multi-sheet Excel master at: {excel_path}")

    # 2. Generate Single Unified Flat CSV Feed
    # Looker Studio and other BI tools can ingest this single file in 1 click
    rows = []

    # Process Historical Traffic
    for _, r in hist_df.iterrows():
        rows.append({
            'Record_Type': 'Historical Traffic',
            'Year': r['Year'],
            'Region': r['Region'],
            'Trade_Flow': None,
            'Cargo_Type': r['Cargo_Type'],
            'Business_Model': None,
            'CTK_Millions': r['CTK_Millions'],
            'Billion_CTK': round(r['CTK_Millions'] / 1000.0, 3),
            'CAGR_Pct': None,
            'Revenue_Billion_USD': None,
            'Avg_Yield_USD_per_CTK': None,
            'Deliveries_Count': None
        })

    # Process Corridor Forecast
    for _, r in forecast_df.iterrows():
        rows.append({
            'Record_Type': 'Corridor Forecast',
            'Year': 2043,
            'Region': None,
            'Trade_Flow': r['Trade_Flow'],
            'Cargo_Type': r['Flow_Category'],
            'Business_Model': None,
            'CTK_Millions': round(r['Traffic_2043_Billion_CTK'] * 1000.0, 1),
            'Billion_CTK': r['Traffic_2043_Billion_CTK'],
            'CAGR_Pct': r['CAGR_Pct'],
            'Revenue_Billion_USD': None,
            'Avg_Yield_USD_per_CTK': None,
            'Deliveries_Count': None
        })

    # Process Carrier Economics
    for _, r in carrier_df.iterrows():
        rows.append({
            'Record_Type': 'Carrier Economics',
            'Year': 2023,
            'Region': None,
            'Trade_Flow': None,
            'Cargo_Type': r['Primary_Cargo_Type'],
            'Business_Model': r['Business_Model'],
            'CTK_Millions': None,
            'Billion_CTK': None,
            'CAGR_Pct': None,
            'Revenue_Billion_USD': r['Revenue_Billion_USD'],
            'Avg_Yield_USD_per_CTK': r['Avg_Yield_USD_per_CTK'],
            'Deliveries_Count': None
        })

    # Process Fleet Deliveries
    for _, r in fleet_df.iterrows():
        rows.append({
            'Record_Type': 'Fleet Deliveries',
            'Year': 2043,
            'Region': None,
            'Trade_Flow': None,
            'Cargo_Type': r['Freighter_Segment'],
            'Business_Model': r['Primary_Source_Type'],
            'CTK_Millions': None,
            'Billion_CTK': None,
            'CAGR_Pct': None,
            'Revenue_Billion_USD': None,
            'Avg_Yield_USD_per_CTK': None,
            'Deliveries_Count': r['Deliveries_2024_2043']
        })

    unified_df = pd.DataFrame(rows)
    unified_csv_path = os.path.join(data_dir, 'air_cargo_unified_feed.csv')
    unified_df.to_csv(unified_csv_path, index=False)
    print(f"Generated single unified flat CSV feed at: {unified_csv_path}")

if __name__ == '__main__':
    build_consolidated_datasets()
