# Phase 3: DAX Calculation Architecture and Scenario Modeling

## 1. Overview
This layer provides analytical computations for Power BI Desktop. Rather than relying on implicit aggregations, all business metrics use explicit DAX measures organized into functional categories: volume, time intelligence, trade lane forecasting, carrier business models, and sensitivity modeling.

## 2. Calculation Catalog

### Group 1: Core Volume Metrics

```dax
Total_CTK_Millions = 
SUM(fact_traffic_historical[CTK_Millions])

Scheduled_CTK_Millions = 
CALCULATE(
    [Total_CTK_Millions],
    fact_traffic_historical[Cargo_Type] = "Scheduled Cargo"
)

Charter_CTK_Millions = 
CALCULATE(
    [Total_CTK_Millions],
    fact_traffic_historical[Cargo_Type] = "Nonscheduled Cargo"
)

Charter_Share_Pct = 
DIVIDE([Charter_CTK_Millions], [Total_CTK_Millions], 0) * 100
```

### Group 2: Time Intelligence and Disruption Analysis

```dax
Prior_Year_CTK = 
CALCULATE(
    [Total_CTK_Millions],
    SAMEPERIODLASTYEAR(dim_date[Date_Value])
)

YoY_CTK_Growth_Pct = 
DIVIDE([Total_CTK_Millions] - [Prior_Year_CTK], [Prior_Year_CTK], 0) * 100

CTK_2019_Baseline = 
CALCULATE(
    [Total_CTK_Millions],
    dim_date[Year] = 2019,
    ALL(dim_date)
)

Pandemic_Recovery_Index = 
DIVIDE([Total_CTK_Millions], [CTK_2019_Baseline], 0) * 100

Rolling_3Year_Avg_CTK = 
AVERAGEX(
    DATESINPERIOD(dim_date[Date_Value], MAX(dim_date[Date_Value]), -3, YEAR),
    [Total_CTK_Millions]
)
```

### Group 3: Trade Corridor Projections

```dax
Base_2023_Traffic_Billion = 
SUM(fact_trade_flow_forecast[Traffic_2023_Billion_CTK])

Projected_2043_Traffic_Billion = 
SUM(fact_trade_flow_forecast[Traffic_2043_Billion_CTK])

Added_Traffic_Billion = 
SUM(fact_trade_flow_forecast[Added_Traffic_thru_2043_Billion_CTK])

Traffic_Expansion_Ratio = 
DIVIDE([Projected_2043_Traffic_Billion], [Base_2023_Traffic_Billion], 0)

Top_Corridor_By_CAGR = 
CALCULATE(
    SELECTEDVALUE(fact_trade_flow_forecast[Trade_Flow]),
    TOPN(1, ALL(fact_trade_flow_forecast), fact_trade_flow_forecast[CAGR_Pct], DESC)
)
```

### Group 4: Carrier Economics

```dax
Total_Industry_Revenue_Billion = 
SUM(fact_carrier_revenue_model[Revenue_Billion_USD])

Freighter_Dependent_Revenue_Billion = 
CALCULATE(
    [Total_Industry_Revenue_Billion],
    fact_carrier_revenue_model[Business_Model] IN {
        "Express Carriers",
        "Combination Carriers",
        "All-Cargo Carriers"
    }
)

Freighter_Revenue_Contribution_Pct = 
DIVIDE([Freighter_Dependent_Revenue_Billion], [Total_Industry_Revenue_Billion], 0) * 100

Express_Yield_Premium_Ratio = 
VAR ExpressYield = 
    CALCULATE(
        MAX(fact_carrier_revenue_model[Avg_Yield_USD_per_CTK]),
        fact_carrier_revenue_model[Business_Model] = "Express Carriers"
    )
VAR CombinationYield = 
    CALCULATE(
        MAX(fact_carrier_revenue_model[Avg_Yield_USD_per_CTK]),
        fact_carrier_revenue_model[Business_Model] = "Combination Carriers"
    )
RETURN
    DIVIDE(ExpressYield, CombinationYield, 0)
```

### Group 5: What-If Fuel Price Sensitivity

```dax
Selected_Fuel_Shift_Pct = 
SELECTEDVALUE(param_fuel_scenario[Fuel_Price_Shift_Pct], 0)

Fuel_Cost_Impact_Multiplier = 
SELECTEDVALUE(param_fuel_scenario[Margin_Impact_Multiplier], 1.0)

Simulated_Industry_Margin_USD_Billion = 
VAR BaseEstimatedMargin = [Total_Industry_Revenue_Billion] * 0.08
RETURN
BaseEstimatedMargin * [Fuel_Cost_Impact_Multiplier]
```
