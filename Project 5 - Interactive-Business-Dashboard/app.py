
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------
# PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="Business Analytics Dashboard",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Business Intelligence Dashboard")
st.markdown("### Interactive Business Performance & Analytics")

# --------------------------------
# LOAD DATASETS
# --------------------------------

@st.cache_data
def load_data():
    web = pd.read_csv("web_traffic_cleaned.csv")
    churn = pd.read_csv("customer_churn_cleaned.csv")
    regional = pd.read_csv("regional_market_cleaned.csv")
    ab = pd.read_csv("checkout_ab_test_cleaned.csv")

    web["Date"] = pd.to_datetime(web["Date"])
    ab["Timestamp"] = pd.to_datetime(ab["Timestamp"])

    return web, churn, regional, ab

try:
    web, churn, regional, ab = load_data()
except Exception as e:
    st.error(f"Dataset loading error: {e}")
    st.info("Place all four cleaned CSV files in the same folder as app.py.")
    st.stop()

# --------------------------------
# SIDEBAR FILTERS
# --------------------------------

st.sidebar.title("Dashboard Filters")

regions = sorted(web["Region"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    regions,
    default=regions
)

sources = sorted(web["Source"].dropna().unique())

selected_sources = st.sidebar.multiselect(
    "Select Traffic Source",
    sources,
    default=sources
)

devices = sorted(web["DeviceCategory"].dropna().unique())

selected_devices = st.sidebar.multiselect(
    "Select Device",
    devices,
    default=devices
)

start_date = st.sidebar.date_input(
    "Start Date",
    web["Date"].min().date()
)

end_date = st.sidebar.date_input(
    "End Date",
    web["Date"].max().date()
)

if start_date > end_date:
    st.error("Start date cannot be after end date.")
    st.stop()

# --------------------------------
# FILTER WEB TRAFFIC DATA
# --------------------------------

filtered_web = web[
    (web["Region"].isin(selected_regions)) &
    (web["Source"].isin(selected_sources)) &
    (web["DeviceCategory"].isin(selected_devices)) &
    (web["Date"].dt.date >= start_date) &
    (web["Date"].dt.date <= end_date)
]

# --------------------------------
# KPI CALCULATIONS
# --------------------------------

converted = (
    ab["Converted"].astype(str).str.strip().str.lower()
    .isin(["1", "true", "yes"])
)

revenue = pd.to_numeric(
    ab.loc[converted, "OrderValueINR"],
    errors="coerce"
).sum()

active_sessions = filtered_web["SessionID"].nunique()

churned = (
    churn["Churn"].astype(str).str.strip().str.lower()
    .isin(["yes", "1", "true"])
).sum()

churn_rate = (churned / len(churn) * 100) if len(churn) else 0

converted_orders = converted.sum()

avg_ticket = (
    revenue / converted_orders if converted_orders else 0
)

# --------------------------------
# KPI CARDS
# --------------------------------

st.subheader("Business Performance Overview")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Revenue", f"₹{revenue:,.2f}")
c2.metric("Active Sessions", f"{active_sessions:,}")
c3.metric("Customer Churn", f"{churn_rate:.2f}%")
c4.metric("Average Ticket Size", f"₹{avg_ticket:,.2f}")

st.divider()

# --------------------------------
# WEB TRAFFIC ANALYSIS
# --------------------------------

st.subheader("🌐 Web Traffic Analytics")

col1, col2 = st.columns(2)

with col1:
    traffic = filtered_web.groupby(
        "Source"
    ).size().reset_index(name="Sessions")

    fig = px.bar(
        traffic,
        x="Source",
        y="Sessions",
        title="Sessions by Traffic Source",
        color="Source"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    device_data = filtered_web.groupby(
        "DeviceCategory"
    ).size().reset_index(name="Sessions")

    fig = px.pie(
        device_data,
        names="DeviceCategory",
        values="Sessions",
        title="Traffic by Device"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# REVENUE TREND
# --------------------------------

st.subheader("💰 Revenue Analysis")

ab_filtered = ab[
    (ab["Timestamp"].dt.date >= start_date) &
    (ab["Timestamp"].dt.date <= end_date)
].copy()

ab_filtered["ConvertedFlag"] = (
    ab_filtered["Converted"].astype(str).str.strip().str.lower()
    .isin(["1", "true", "yes"])
)

ab_filtered["OrderValueINR"] = pd.to_numeric(
    ab_filtered["OrderValueINR"], errors="coerce"
)

revenue_data = (
    ab_filtered[ab_filtered["ConvertedFlag"]]
    .groupby(ab_filtered["Timestamp"].dt.date)["OrderValueINR"]
    .sum()
    .reset_index(name="Revenue")
)

if not revenue_data.empty:
    fig = px.line(
        revenue_data,
        x="Timestamp",
        y="Revenue",
        title="Daily Revenue Trend",
        markers=True
    )
    st.plotly_chart(fig, use_container_width=True)
else:
    st.info("No revenue data available for the selected dates.")

# --------------------------------
# CUSTOMER CHURN ANALYSIS
# --------------------------------

st.subheader("👥 Customer Churn Analysis")

col1, col2 = st.columns(2)

with col1:
    churn_data = churn["Churn"].value_counts().reset_index()
    churn_data.columns = ["Churn Status", "Customers"]

    fig = px.pie(
        churn_data,
        names="Churn Status",
        values="Customers",
        title="Customer Churn Distribution"
    )

    st.plotly_chart(fig, use_container_width=True)

with col2:
    region_churn = churn.groupby(
        "Region"
    )["Churn"].apply(
        lambda x: (
            x.astype(str).str.strip().str.lower()
            .isin(["yes", "1", "true"]).mean() * 100
        )
    ).reset_index(name="Churn Rate")

    fig = px.bar(
        region_churn,
        x="Region",
        y="Churn Rate",
        title="Churn Rate by Region",
        color="Churn Rate"
    )

    st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# REGIONAL MARKET ANALYSIS
# --------------------------------

st.subheader("📍 Regional Market Analysis")

city_demand = regional.groupby(
    "City"
)["MonthlySearchDemand"].sum().reset_index()

fig = px.bar(
    city_demand,
    x="City",
    y="MonthlySearchDemand",
    title="Market Demand by City",
    color="MonthlySearchDemand"
)

st.plotly_chart(fig, use_container_width=True)

# --------------------------------
# A/B TESTING ANALYSIS
# --------------------------------

st.subheader("🧪 Checkout A/B Testing")

ab["ConvertedFlag"] = (
    ab["Converted"].astype(str).str.strip().str.lower()
    .isin(["1", "true", "yes"])
)

ab_summary = ab.groupby("Variant").agg(
    Visitors=("VisitorID", "nunique"),
    Conversions=("ConvertedFlag", "sum")
).reset_index()

ab_summary["Conversion Rate"] = (
    ab_summary["Conversions"] / ab_summary["Visitors"] * 100
)

fig = px.bar(
    ab_summary,
    x="Variant",
    y="Conversion Rate",
    color="Variant",
    title="Conversion Rate by A/B Test Variant"
)

st.plotly_chart(fig, use_container_width=True)

st.dataframe(ab_summary, use_container_width=True)

# --------------------------------
# FOOTER
# --------------------------------

st.divider()

st.markdown(
    "**Developed by Shreyash Desai | Business Intelligence Dashboard**"
)
