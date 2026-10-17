# Phase 5: Career Portfolio and Presentation Guide

## 1. Resume Impact Bullets
These bullet points demonstrate data modeling, DAX competence, and commercial domain knowledge. You can adapt them to your target role.

### For Power BI Developer / BI Engineer Roles
- Designed an enterprise Power BI reporting suite modeling global air freight networks across eight continental domiciles, synthesizing eleven years of actual flight data and twenty-year Boeing forecasts.
- Built a Kimball star schema integrating multiple fact tables with date and geographic dimensions, eliminating bi-directional filters and ensuring sub-second visual rendering.
- Authored twenty custom DAX measures for time intelligence, rolling averages, recovery indices, and dynamic What-If parameter modeling for jet fuel price sensitivity.

### For Commercial Data Analyst / Supply Chain Analyst Roles
- Analyzed 264 billion cargo tonne-kilometers of aviation trade flows, identifying directional imbalances on major transpacific routes where eastbound volumes outnumber westbound flights two to one.
- Evaluated carrier business model economics across a 144 billion dollar market, isolating why express carriers capture 48 percent of industry revenue on only 18 percent of physical traffic.
- Built executive decision-support models evaluating 2,845 projected freighter deliveries across standard, medium, and large widebody classes to support fleet planning discussions.

## 2. LinkedIn Post Copy
You can use this text alongside screenshots or screen recordings of your Power BI report:

Air cargo accounts for less than one percent of world trade tonnage, but carries thirty-five percent of its total value. High-value electronics, pharmaceuticals, and fresh produce move almost entirely by air.

I spent the past few weeks analyzing global air cargo dynamics using the Boeing World Air Cargo Forecast (2024 to 2043) and academic research from the Journal of Air Transport Management. To explore the numbers, I built an end-to-end Power BI executive model.

A few numbers stood out during the build:

First, carrier economics are heavily skewed toward express operators. Express airlines handle 18 percent of physical traffic, yet capture 48 percent of total industry revenue. Their average yield sits at $1.45 per cargo tonne-kilometer compared to $0.39 for general combination carriers, showing the massive commercial premium placed on door-to-door speed and reliability.

Second, the transpacific trade lane remains structurally imbalanced. East Asia sends twice as much tonnage to North America as it receives in return. Eastbound flows are dominated by high-density electronics and finished apparel, while westbound returns consist primarily of industrial machinery, chemicals, and perishables. Managing that imbalance requires careful payload planning and freighter fleet allocation.

Third, regional growth drivers are shifting geographically. Over the next twenty years, domestic India (7.0% CAGR), South Asia to East Asia (7.0% CAGR), and Africa to East Asia (5.7% CAGR) are forecast to expand far faster than mature transoceanic routes.

The repository includes the star schema data model, full data dictionary, and explicit DAX calculation logic.

Feedback on the model design and metrics is welcome.

## 3. Interview Walkthrough Script

### The Business Problem
Explain that air cargo operations are vulnerable to global economic shocks and fuel price swings. During passenger flight groundings, belly hold capacity vanishes overnight, forcing cargo onto dedicated freighters and expensive charter networks. You wanted to build a business intelligence system that tracks this resilience historically while projecting long-term corridor demand.

### The Architecture Choice
Explain why you selected a Kimball star schema instead of one flat wide table. You had historical flight actuals, future corridor forecasts, carrier revenue numbers, and aircraft delivery projections. By isolating these into distinct fact tables around shared date and regional dimensions, you avoided circular dependencies, kept DAX clean, and preserved drill-down flexibility.

### The Analytical Win
Discuss the What-If sensitivity parameter. Operating margins in air freight sit between six and ten percent, while fuel represents thirty to forty percent of operating expenses. Your dynamic simulation demonstrates how a fifteen percent increase in jet fuel prices without compensatory surcharges directly compresses route profitability.
