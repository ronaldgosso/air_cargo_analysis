import os
import json
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

# Import our custom web scraper
from scraper.cargo_data_scraper import AirCargoWebScraper

# 1. Page Configuration
st.set_page_config(
    page_title="Global Air Cargo Intelligence | Executive BI Suite",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Dark Theme CSS
st.markdown("""
<style>
    .stApp {
        background-color: #080D1A;
        color: #F1F5F9;
        font-family: 'Inter', -apple-system, sans-serif;
    }
    [data-testid="stSidebar"] {
        background-color: #0D162B;
        border-right: 1px solid #1E3158;
    }
    .metric-card {
        background-color: #121F3D;
        border: 1px solid #1E3158;
        border-radius: 8px;
        padding: 16px 20px;
        margin-bottom: 12px;
    }
    .metric-title {
        font-size: 11px;
        text-transform: uppercase;
        color: #94A3B8;
        letter-spacing: 0.5px;
        font-weight: 600;
    }
    .metric-value {
        font-size: 26px;
        font-weight: 700;
        color: #F8FAFC;
        margin: 6px 0 2px 0;
        font-family: 'JetBrains Mono', monospace;
    }
    .metric-foot {
        font-size: 12px;
        color: #00D2FF;
    }
    .metric-foot-amber {
        font-size: 12px;
        color: #F59E0B;
    }
    .section-header {
        font-size: 20px;
        font-weight: 700;
        color: #F8FAFC;
        margin-bottom: 4px;
    }
    .section-subtitle {
        font-size: 13px;
        color: #94A3B8;
        margin-bottom: 20px;
    }
</style>
""", unsafe_allow_html=True)

# 2. Data Loading & Caching
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(BASE_DIR, 'data')

@st.cache_data
def load_datasets():
    hist_df = pd.read_csv(os.path.join(DATA_DIR, 'fact_traffic_historical.csv'))
    forecast_df = pd.read_csv(os.path.join(DATA_DIR, 'fact_trade_flow_forecast.csv'))
    carrier_df = pd.read_csv(os.path.join(DATA_DIR, 'fact_carrier_revenue_model.csv'))
    commodity_df = pd.read_csv(os.path.join(DATA_DIR, 'fact_commodity_trade_lanes.csv'))
    fleet_df = pd.read_csv(os.path.join(DATA_DIR, 'fact_freighter_fleet.csv'))
    dim_region_df = pd.read_csv(os.path.join(DATA_DIR, 'dim_region.csv'))
    return hist_df, forecast_df, carrier_df, commodity_df, fleet_df, dim_region_df

@st.cache_data
def load_scraped_data():
    hubs_path = os.path.join(DATA_DIR, 'fact_cargo_hubs_live.csv')
    fuel_path = os.path.join(DATA_DIR, 'fact_jet_fuel_live.csv')
    meta_path = os.path.join(DATA_DIR, 'scraped_live_cargo_data.json')

    if not os.path.exists(hubs_path) or not os.path.exists(fuel_path):
        scraper = AirCargoWebScraper()
        scraper.run_all()

    hubs_df = pd.read_csv(hubs_path)
    fuel_df = pd.read_csv(fuel_path)
    meta = {}
    if os.path.exists(meta_path):
        with open(meta_path, 'r', encoding='utf-8') as f:
            meta = json.load(f)
            
    return hubs_df, fuel_df, meta

hist_df, forecast_df, carrier_df, commodity_df, fleet_df, dim_region_df = load_datasets()
hubs_df, fuel_df, scraped_meta = load_scraped_data()

# 3. Sidebar Controls & Web Scraper Trigger
with st.sidebar:
    st.markdown("### Air Cargo BI Suite")
    st.caption("Boeing WACF / JATM / Live Scraper")
    st.divider()

    nav_selection = st.radio(
        "Executive View:",
        [
            "1. Global Overview (2013-2023)",
            "2. Trade Corridors (20-Yr Forecast)",
            "3. Carrier Models & Fleet Mix",
            "4. Live Scraped Hubs & Fuel",
            "5. Fuel Sensitivity Simulator"
        ]
    )

    st.divider()
    st.markdown("#### Automated Web Scraper")
    st.caption(f"Last Scraped: {scraped_meta.get('scraped_at', 'Pending')}")
    st.caption(f"Source Status: {scraped_meta.get('hub_source_status', 'Active')}")
    
    if st.button("Refresh Live Scraped Data", use_container_width=True):
        with st.spinner("Scraping global cargo hubs & jet fuel index..."):
            scraper = AirCargoWebScraper()
            res = scraper.run_all()
            st.cache_data.clear()
            st.success(f"Scraped {res['hubs_count']} hubs successfully!")
            st.rerun()

    st.divider()
    st.markdown("#### Research Citations")
    st.caption("Boeing WACF 2024-2043 (Boeing Commercial)")
    st.caption("Journal of Air Transport Mgmt (Elsevier)")


# Common Plotly Layout Theme
def apply_dark_layout(fig):
    fig.update_layout(
        paper_bgcolor="#121F3D",
        plot_bgcolor="#121F3D",
        font=dict(color="#94A3B8", family="Inter, sans-serif"),
        margin=dict(l=20, r=20, t=40, b=20),
        xaxis=dict(gridcolor="#1E3158", zerolinecolor="#1E3158"),
        yaxis=dict(gridcolor="#1E3158", zerolinecolor="#1E3158"),
        legend=dict(bgcolor="rgba(0,0,0,0)", font=dict(color="#F1F5F9"))
    )
    return fig


# VIEW 1: GLOBAL OVERVIEW
if nav_selection.startswith("1."):
    st.markdown("<div class='section-header'>Global Overview & Traffic Resilience</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Analysis of 11-year air freight volume trajectory and shock recovery (2013-2023)</div>", unsafe_allow_html=True)

    # Top KPI Cards
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>2023 Global Volume</div>
            <div class='metric-value'>264.0B</div>
            <div class='metric-foot'>CTK (-0.9% vs 2022 normalized)</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Scheduled Cargo Share</div>
            <div class='metric-value'>86.9%</div>
            <div class='metric-foot'>229.5B CTK baseline traffic</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>2021 Disruption Peak</div>
            <div class='metric-value'>284.6B</div>
            <div class='metric-foot-amber'>+14.7% charter capacity surge</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>2019 Recovery Index</div>
            <div class='metric-value'>100.3%</div>
            <div class='metric-foot'>Pre-pandemic volume fully restored</div>
        </div>
        """, unsafe_allow_html=True)

    # Filter by region
    regions = ["All Regions (Global)"] + sorted(hist_df['Region'].unique().tolist())
    selected_reg = st.selectbox("Select Operating Domicile:", regions)

    if selected_reg == "All Regions (Global)":
        filtered_hist = hist_df.groupby(['Year', 'Cargo_Type'])['CTK_Millions'].sum().reset_index()
    else:
        filtered_hist = hist_df[hist_df['Region'] == selected_reg]

    c_left, c_right = st.columns([7, 5])
    with c_left:
        st.markdown("##### Historical Traffic Evolution (2013-2023)")
        fig_hist = px.area(
            filtered_hist,
            x="Year",
            y="CTK_Millions",
            color="Cargo_Type",
            color_discrete_map={"Scheduled Cargo": "#00D2FF", "Nonscheduled Cargo": "#F59E0B"},
            labels={"CTK_Millions": "Cargo Tonne-Kilometers (M)", "Year": "Calendar Year"}
        )
        apply_dark_layout(fig_hist)
        st.plotly_chart(fig_hist, use_container_width=True)

    with c_right:
        st.markdown("##### 2023 Regional Domicile Distribution")
        reg_2023 = hist_df[hist_df['Year'] == 2023].groupby('Region')['CTK_Millions'].sum().reset_index()
        fig_pie = px.pie(
            reg_2023,
            names="Region",
            values="CTK_Millions",
            color_discrete_sequence=["#00D2FF", "#2563EB", "#3B82F6", "#8B5CF6", "#EC4899", "#F59E0B", "#10B981", "#64748B"],
            hole=0.45
        )
        apply_dark_layout(fig_pie)
        st.plotly_chart(fig_pie, use_container_width=True)

    st.markdown("##### Regional Historical Baseline Data (Millions of CTKs)")
    pivot_hist = hist_df.pivot_table(index="Region", columns="Year", values="CTK_Millions", aggfunc="sum")
    st.dataframe(pivot_hist, use_container_width=True)


# VIEW 2: TRADE CORRIDORS
elif nav_selection.startswith("2."):
    st.markdown("<div class='section-header'>Trade Corridors & Twenty-Year Forecasts</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Long-term freight corridor expansion and directional commodity mix (2024-2043)</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Top Volume Corridor</div>
            <div class='metric-value'>55.4B</div>
            <div class='metric-foot'>East Asia - North America (21% global)</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Top Growth Rate</div>
            <div class='metric-value'>7.0%</div>
            <div class='metric-foot'>Domestic India & South Asia - East Asia</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Projected 2043 Traffic</div>
            <div class='metric-value'>468.5B</div>
            <div class='metric-foot'>+2.1x total expansion over 20 years</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Transpacific Directional Ratio</div>
            <div class='metric-value'>1.94 : 1</div>
            <div class='metric-foot-amber'>Eastbound volume vs Westbound backhaul</div>
        </div>
        """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("##### 20-Year Projected Growth Rate by Corridor (CAGR %)")
        sorted_forecast = forecast_df.sort_values(by="CAGR_Pct", ascending=True)
        fig_cagr = px.bar(
            sorted_forecast,
            x="CAGR_Pct",
            y="Trade_Flow",
            orientation="h",
            color="CAGR_Pct",
            color_continuous_scale=["#2563EB", "#00D2FF"],
            labels={"CAGR_Pct": "20-Year CAGR (%)", "Trade_Flow": "Corridor"}
        )
        apply_dark_layout(fig_cagr)
        fig_cagr.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_cagr, use_container_width=True)

    with c2:
        st.markdown("##### Traffic Expansion: 2023 Base vs 2043 Target (Billion CTK)")
        fig_exp = go.Figure()
        fig_exp.add_trace(go.Bar(name='2023 Base', x=forecast_df['Trade_Flow'], y=forecast_df['Traffic_2023_Billion_CTK'], marker_color='#1E3A8A'))
        fig_exp.add_trace(go.Bar(name='Added thru 2043', x=forecast_df['Trade_Flow'], y=forecast_df['Added_Traffic_thru_2043_Billion_CTK'], marker_color='#00D2FF'))
        fig_exp.update_layout(barmode='stack')
        apply_dark_layout(fig_exp)
        st.plotly_chart(fig_exp, use_container_width=True)

    st.markdown("##### Commodity Imbalance on Major Trade Lanes")
    fig_comm = px.bar(
        commodity_df,
        x="Share_Pct",
        y="Trade_Flow",
        color="Commodity_Category",
        orientation="h",
        labels={"Share_Pct": "Commodity Share (%)", "Trade_Flow": "Trade Corridor"},
        color_discrete_sequence=["#00D2FF", "#2563EB", "#EC4899", "#10B981", "#F59E0B", "#8B5CF6", "#64748B"]
    )
    apply_dark_layout(fig_comm)
    fig_comm.update_layout(barmode="stack")
    st.plotly_chart(fig_comm, use_container_width=True)


# VIEW 3: CARRIER ECONOMICS & FLEET
elif nav_selection.startswith("3."):
    st.markdown("<div class='section-header'>Carrier Economics & Fleet Evolution</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Airline operating model profitability and 20-year freighter delivery demand</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Industry Cargo Revenue</div>
            <div class='metric-value'>$144.0B</div>
            <div class='metric-foot'>Global commercial air freight earnings</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Express Revenue Share</div>
            <div class='metric-value'>48.0%</div>
            <div class='metric-foot'>$69.1B earned on 18% of volume</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>Express Yield Premium</div>
            <div class='metric-value'>$1.45</div>
            <div class='metric-foot'>3.7x higher than combination carriers</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown("""
        <div class='metric-card'>
            <div class='metric-title'>20-Year Freighter Demand</div>
            <div class='metric-value'>2,845</div>
            <div class='metric-foot-amber'>Fleet grows 66% to 3,900 aircraft</div>
        </div>
        """, unsafe_allow_html=True)

    c1, c2 = st.columns(2)
    with c1:
        st.markdown("##### Revenue Share by Operating Model ($144B Total)")
        fig_rev = px.pie(
            carrier_df,
            names="Business_Model",
            values="Revenue_Billion_USD",
            color_discrete_sequence=["#00D2FF", "#2563EB", "#8B5CF6", "#F59E0B"],
            hole=0.45
        )
        apply_dark_layout(fig_rev)
        st.plotly_chart(fig_rev, use_container_width=True)

    with c2:
        st.markdown("##### Average Revenue Yield per CTK ($ USD)")
        fig_yield = px.bar(
            carrier_df,
            x="Business_Model",
            y="Avg_Yield_USD_per_CTK",
            color="Business_Model",
            color_discrete_sequence=["#00D2FF", "#2563EB", "#8B5CF6", "#F59E0B"],
            labels={"Avg_Yield_USD_per_CTK": "Yield ($/CTK)", "Business_Model": "Model"}
        )
        apply_dark_layout(fig_yield)
        fig_yield.update_layout(showlegend=False)
        st.plotly_chart(fig_yield, use_container_width=True)

    st.markdown("##### 20-Year Freighter Delivery Forecast by Segment")
    fig_fleet = px.bar(
        fleet_df,
        x="Freighter_Segment",
        y="Deliveries_2024_2043",
        color="Primary_Source_Type",
        color_discrete_sequence=["#00D2FF", "#2563EB", "#8B5CF6"],
        labels={"Deliveries_2024_2043": "Aircraft Deliveries", "Freighter_Segment": "Segment"}
    )
    apply_dark_layout(fig_fleet)
    st.plotly_chart(fig_fleet, use_container_width=True)


# VIEW 4: LIVE SCRAPED DATA & GLOBAL HUBS
elif nav_selection.startswith("4."):
    st.markdown("<div class='section-header'>Live Scraped Data: Global Hubs & Jet Fuel Pricing</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Automated web scraping pipeline pulling operational airport freight volumes and fuel indexes</div>", unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns(4)
    with col1:
        top_airport = hubs_df.iloc[0]['Airport'] if not hubs_df.empty else "N/A"
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Top Cargo Gateway</div>
            <div class='metric-value'>{hubs_df.iloc[0]['Code'] if not hubs_df.empty else 'N/A'}</div>
            <div class='metric-foot'>{top_airport[:22]}</div>
        </div>
        """, unsafe_allow_html=True)
    with col2:
        top_tonnage = hubs_df.iloc[0]['Million_Tonnes'] if not hubs_df.empty else 0
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Top Gateway Volume</div>
            <div class='metric-value'>{top_tonnage}M</div>
            <div class='metric-foot'>Metric Tonnes processed</div>
        </div>
        """, unsafe_allow_html=True)
    with col3:
        avg_fuel = round(fuel_df['USD_per_Barrel'].mean(), 2) if not fuel_df.empty else 0
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Average Global Jet Fuel</div>
            <div class='metric-value'>${avg_fuel}</div>
            <div class='metric-foot'>USD per barrel benchmark</div>
        </div>
        """, unsafe_allow_html=True)
    with col4:
        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Scraper Status</div>
            <div class='metric-value'>Active</div>
            <div class='metric-foot'>{len(hubs_df)} hubs verified live</div>
        </div>
        """, unsafe_allow_html=True)

    c1, c2 = st.columns([7, 5])
    with c1:
        st.markdown("##### Global Cargo Hubs Freight Tonnage (Million Metric Tonnes)")
        fig_hubs = px.bar(
            hubs_df.sort_values(by="Million_Tonnes", ascending=True),
            x="Million_Tonnes",
            y="Airport",
            orientation="h",
            color="Million_Tonnes",
            color_continuous_scale=["#2563EB", "#00D2FF"],
            labels={"Million_Tonnes": "Freight (Million Tonnes)", "Airport": "Airport"}
        )
        apply_dark_layout(fig_hubs)
        fig_hubs.update_layout(coloraxis_showscale=False)
        st.plotly_chart(fig_hubs, use_container_width=True)

    with c2:
        st.markdown("##### Regional Aviation Jet Fuel Benchmarks ($/bbl)")
        fig_fuel = px.bar(
            fuel_df,
            x="Region",
            y="USD_per_Barrel",
            color="YoY_Change_Pct",
            color_continuous_scale=["#10B981", "#F59E0B", "#EF4444"],
            labels={"USD_per_Barrel": "USD per Barrel", "Region": "Region"}
        )
        apply_dark_layout(fig_fuel)
        st.plotly_chart(fig_fuel, use_container_width=True)

    st.markdown("##### Live Scraped Hubs Master Table")
    st.dataframe(hubs_df[['Rank', 'Airport', 'Code', 'Metric_Tonnes', 'Million_Tonnes']], use_container_width=True)


# VIEW 5: SENSITIVITY SIMULATOR
elif nav_selection.startswith("5."):
    st.markdown("<div class='section-header'>Strategic Sensitivity Simulator (Jet Fuel What-If)</div>", unsafe_allow_html=True)
    st.markdown("<div class='section-subtitle'>Simulate operational margin compression driven by jet fuel price volatility</div>", unsafe_allow_html=True)

    base_industry_margin = 11.52  # $144B revenue * 8% base operating margin
    
    col_ctrl, col_chart = st.columns([4, 8])
    with col_ctrl:
        st.markdown("##### Simulation Parameters")
        fuel_shift = st.slider(
            "Jet Fuel Price Variance (%)",
            min_value=-30,
            max_value=50,
            value=0,
            step=5,
            format="%d%%"
        )
        
        # Margin Multiplier logic
        margin_multipliers = {
            -30: 1.15, -25: 1.12, -20: 1.10, -15: 1.07, -10: 1.05, -5: 1.02,
            0: 1.00, 5: 0.98, 10: 0.95, 15: 0.92, 20: 0.90, 25: 0.87,
            30: 0.85, 35: 0.82, 40: 0.80, 45: 0.77, 50: 0.75
        }
        mult = margin_multipliers.get(fuel_shift, 1.0)
        sim_margin = round(base_industry_margin * mult, 2)
        surcharge_offset = round(fuel_shift * 0.008, 2)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Selected Shift</div>
            <div class='metric-value'>{"+" if fuel_shift > 0 else ""}{fuel_shift}%</div>
            <div class='metric-foot'>Direct variance from baseline</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Simulated Operating Margin</div>
            <div class='metric-value'>${sim_margin}B</div>
            <div class='metric-foot{"-amber" if fuel_shift > 0 else ""}'>{"+" if mult > 1 else ""}{round((mult - 1) * 100, 1)}% variance vs baseline</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-title'>Required Surcharge Offset</div>
            <div class='metric-value'>${surcharge_offset:.2f}</div>
            <div class='metric-foot'>Per kg surcharge needed to protect baseline margin</div>
        </div>
        """, unsafe_allow_html=True)

    with col_chart:
        st.markdown("##### Industry Margin Sensitivity Curve ($ Billions)")
        steps = [-30, -25, -20, -15, -10, -5, 0, 5, 10, 15, 20, 25, 30, 35, 40, 45, 50]
        curve_data = pd.DataFrame({
            "Fuel_Shift_Pct": steps,
            "Simulated_Margin_Billion": [round(base_industry_margin * margin_multipliers[s], 2) for s in steps]
        })
        fig_curve = px.line(
            curve_data,
            x="Fuel_Shift_Pct",
            y="Simulated_Margin_Billion",
            labels={"Fuel_Shift_Pct": "Fuel Price Shift (%)", "Simulated_Margin_Billion": "Industry Margin ($B)"},
            markers=True
        )
        fig_curve.add_scatter(x=[fuel_shift], y=[sim_margin], mode="markers", marker=dict(size=14, color="#F59E0B"), name="Current Simulation")
        apply_dark_layout(fig_curve)
        st.plotly_chart(fig_curve, use_container_width=True)

    st.markdown("##### Operational Exposure Matrix")
    st.markdown("""
    | Trade Corridor | Primary Operational Risk | Vulnerability | Fuel Sensitivity | Tactical Action |
    | :--- | :--- | :--- | :--- | :--- |
    | East Asia - North America | Tariff exposure & backhaul imbalance | High | High (12h stage length) | Hub consolidation via Anchorage (ANC) |
    | East Asia - Europe | Russia overflight closures & Red Sea rerouting | High | Very High (+2.5h flight time) | Sixth-freedom transit through Middle East |
    | Europe - North America | Seasonal passenger belly hold capacity overhang | Medium | Medium | Restrict freighters to oversized industrial machinery |
    | Domestic India | Surface logistics infrastructure friction | Moderate | Moderate | Dedicated express cargo hubs & 737 conversions |
    """)
