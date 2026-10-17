# Phase 1: Air Cargo Analytics Domain Architecture

## 1. Project Background
Air freight transports less than one percent of global trade volume by weight, yet accounts for thirty-five percent of world trade value. Highly perishable products, electronics, pharmaceuticals, and time-sensitive industrial inputs move almost exclusively through air networks. 

Despite this economic importance, cargo operations have historically been treated as secondary by airlines. Academic research in the Journal of Air Transport Management (Merkert et al., 2017) demonstrated that airlines lack integrated analytical systems to optimize lower-deck belly holds and dedicated freighter capacity simultaneously.

This project constructs an end-to-end Power BI business intelligence model using data from the Boeing World Air Cargo Forecast (2024-2043) and commercial aviation benchmarks.

## 2. Research Foundation
The project draws upon two primary research documents located in the repository:

1. Boeing World Air Cargo Forecast 2024-2043 (Boeing Commercial Airplanes, October 2024).
   Key evidence extracted:
   - Historical traffic development from 2013 to 2023 across eight geographic domiciles.
   - Twenty-year traffic forecasts across fourteen inter-regional and regional corridors.
   - Commodity flow mixes and directional imbalances.
   - Carrier revenue models and freighter fleet composition through 2043.

2. Journal of Air Transport Management, Vol. 89 (Tanriverdi, Bakir, and Merkert, 2020).
   Key evidence extracted:
   - Theoretical framework on airline resilience during demand disruptions.
   - Identification of freighter operations as counter-cyclical revenue drivers during passenger network suspensions.

## 3. Core Industry Metrics
The analytical model standardizes the following aviation logistics measures:

- Cargo Tonne-Kilometers (CTK): Revenue metric measuring tons of cargo carried multiplied by kilometers flown.
- Available Cargo Tonne-Kilometers (ACTK): Total weight capacity offered multiplied by distance.
- Cargo Load Factor (CLF): Ratio of CTK to ACTK.
- Yield: Revenue per CTK or revenue per kilogram.
- Scheduled vs. Nonscheduled Split: Proportion of base-load cargo versus ad-hoc charter flights.
