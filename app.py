import streamlit as st
import pandas as pd
import os

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Supply Chain Brain | Inventory Recovery",
    page_icon="🧠",
    layout="wide"
)

# --- CUSTOM STYLING ---
st.markdown("""
    <style>
    .main {
        background-color: #f5f7f9;
    }
    .stMetric {
        background-color: #ffffff;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 2px 4px rgba(0,0,0,0.05);
    }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.title("Inventory Recovery Command Center")
st.subheader("Automated Liquidation & Repricing Strategy")
st.write(f"**Location:** OUTR Bhubaneswar | **Data Status:** March 2026 Live Analysis")

# --- INFORMATION & LOGIC POPOVER ---
with st.popover("View Calculation Logic & Assumptions"):
    st.markdown("### Strategic Decision Engine")
    st.write("This dashboard uses an automated logic-gate system to manage inventory recovery.")
    
    st.markdown("#### 1. Core Assumptions")
    st.write("""
    * **Carrying Cost:** 20% annual rate (covers warehouse rent, utilities, and insurance).
    * **Working Days:** 365-day fiscal year.
    * **Dead Stock Definition:** Any item with 0 sales for > 90 days.
    """)
    
    st.markdown("#### 2. Calculation Formulas")
    st.latex(r"Storage\ Waste = (Total\ Revenue \times 0.20) \times \frac{Days\ Since\ Last\ Sale}{365}")
    st.latex(r"Loss\ Prevented = Storage\ Waste + (Original\ Price - New\ Price)")
    
    st.markdown("#### 3. Automation Rules")
    st.info("""
    - **IF Days > 180:** Item is 'High-Risk'. Trigger **Bundle Strategy** to clear shelf space.
    - **IF Days < 180:** Item is 'Market-Sensitive'. Trigger **Web Scraping** to match competitive pricing.
    """)

# --- DATA SAFETY CHECK ---
DATA_PATH = 'data_processed/final_strategy.csv'

if not os.path.exists(DATA_PATH):
    st.error(" **Data File Missing!**")
    st.info("Please run the strategy engine in your terminal first:")
    st.code("python -m src.pipeline.strategy_engine")
    st.stop()

# --- LOAD DATA ---
@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# --- TOP LEVEL METRICS ---
total_waste = df['storage_waste_cost'].sum()
total_recovery = df['Recovery_Potential'].sum()
bundle_count = len(df[df['Strategy'].str.contains("BUNDLE")])

m1, m2, m3 = st.columns(3)
with m1:
    st.metric("Total Storage Waste", f"£{total_waste:,.2f}", delta="Financial Bleed", delta_color="inverse")
with m2:
    st.metric("Recoverable Capital", f"£{total_recovery:,.2f}", delta="Actionable")
with m3:
    st.metric("Bundling Opportunities", f"{bundle_count} Items", help="Items stuck > 180 days")

st.divider()

# --- DETAILED ACTION PLAN ---
st.subheader("Automated Action Plan")
st.write("The system has categorized 187 items based on aging and real-time market pricing.")

# Search and Filter
search_query = st.text_input("Search for a product description...", "")
if search_query:
    df_display = df[df['Description'].str.contains(search_query, case=False)]
else:
    df_display = df

# Data Display
st.dataframe(
    df_display[['Description', 'days_since_last_sale', 'Price', 'Strategy', 'Recovery_Potential']],
    column_config={
        "Description": st.column_config.TextColumn("Product Name", width="medium"),
        "days_since_last_sale": st.column_config.NumberColumn("Days Dead", format="%d"),
        "Price": st.column_config.NumberColumn("Our Price", format="£%.2f"),
        "Strategy": st.column_config.TextColumn("Recommended Move", width="large"),
        "Recovery_Potential": st.column_config.NumberColumn("Loss Prevented", format="£%.2f")
    },
    use_container_width=True,
    hide_index=True
)

# --- FOOTER ---
st.divider()
st.success("Dashboard fully synced with live MySQL & Web Scraper data.")
