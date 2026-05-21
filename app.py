import streamlit as st
import json
import pandas as pd
import plotly.express as px
from datetime import datetime

st.set_page_config(
    page_title="Portfolio Dashboard",
    page_icon="📈",
    layout="wide"
)

# =========================
# HELPERS
# =========================

def load_json(file):

    try:

        with open(file, "r") as f:
            return json.load(f)

    except:

        return {}


def format_currency(x):

    return f"₹{x:,.2f}"


# =========================
# LOAD DATA
# =========================

dashboard = load_json(
    "dashboardData.json"
)

if not dashboard:

    st.error(
        "dashboardData.json not found"
    )

    st.stop()

etf = dashboard["etf"]

mf = dashboard["mutualFunds"]

delivery = dashboard["delivery"]

intraday = dashboard["intraday"]

# =========================
# TOTALS
# =========================

total_investment = (
    etf["investment"] +
    mf["investment"] +
    delivery["investment"]
)

total_current = (
    etf["currentValue"] +
    mf["currentValue"] +
    delivery["currentValue"]
)

total_profit = (
    etf["totalProfit"] +
    mf["totalProfit"] +
    delivery["totalProfit"] +
    intraday["totalProfit"]
)

# =========================
# CSS
# =========================

st.markdown("""
<style>

.stApp {
    background: linear-gradient(
        135deg,
        #050816,
        #000000
    );
    color: white;
}

.metric-card {

    background:
        rgba(255,255,255,0.05);

    border:
        1px solid rgba(255,255,255,0.08);

    border-radius: 24px;

    padding: 30px;

    min-height: 180px;

    box-shadow:
        0 8px 32px rgba(0,0,0,0.35);
}

.metric-label {

    color: #aaa;

    font-size: 20px;

    margin-bottom: 30px;
}

.metric-number {

    color: white;

    font-size: 46px;

    font-weight: 700;
}

.green {
    color: #00ff99;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER
# =========================

st.title("📈 Portfolio Dashboard")

st.caption(
    "Live Wealth Tracking"
)

# =========================
# TOP CARDS
# =========================

c1, c2, c3 = st.columns(3)

with c1:

    st.markdown(
        f"""<div class="metric-card">
<div class="metric-label">Total Investment</div>
<div class="metric-number">{format_currency(total_investment)}</div>
</div>""",
        unsafe_allow_html=True
    )

with c2:

    st.markdown(
        f"""<div class="metric-card">
<div class="metric-label">Current Value</div>
<div class="metric-number">{format_currency(total_current)}</div>
</div>""",
        unsafe_allow_html=True
    )

with c3:

    st.markdown(
        f"""<div class="metric-card">
<div class="metric-label">Total Profit</div>
<div class="metric-number green">{format_currency(total_profit)}</div>
</div>""",
        unsafe_allow_html=True
    )

# =========================
# SUMMARY TABLE
# =========================

summary = pd.DataFrame([

    {
        "Segment": "ETF",

        "Investment":
            format_currency(
                etf["investment"]
            ),

        "Current Value":
            format_currency(
                etf["currentValue"]
            ),

        "Profit":
            format_currency(
                etf["totalProfit"]
            )
    },

    {
        "Segment":
            "Mutual Funds",

        "Investment":
            format_currency(
                mf["investment"]
            ),

        "Current Value":
            format_currency(
                mf["currentValue"]
            ),

        "Profit":
            format_currency(
                mf["totalProfit"]
            )
    },

    {
        "Segment":
            "Delivery Equity",

        "Investment":
            format_currency(
                delivery["investment"]
            ),

        "Current Value":
            format_currency(
                delivery["currentValue"]
            ),

        "Profit":
            format_currency(
                delivery["totalProfit"]
            )
    },

    {
        "Segment":
            "Intraday Algo",

        "Investment":
            "-",

        "Current Value":
            "-",

        "Profit":
            format_currency(
                intraday["totalProfit"]
            )
    }
])

st.markdown(
    "## Portfolio Summary"
)

st.dataframe(
    summary,
    use_container_width=True,
    hide_index=True
)

st.caption(
    "ℹ️ Intraday Algo statistics are tracked from 20 May 2026 onwards."
)

# =========================
# PIE CHART
# =========================

chart_df = pd.DataFrame({

    "Segment": [
        "ETF",
        "Mutual Funds",
        "Delivery Equity"
    ],

    "Value": [

        etf["currentValue"],

        mf["currentValue"],

        delivery["currentValue"]
    ]
})

fig = px.pie(
    chart_df,
    names="Segment",
    values="Value",
    hole=0.6
)

fig.update_layout(

    paper_bgcolor="rgba(0,0,0,0)",

    plot_bgcolor="rgba(0,0,0,0)",

    font_color="white",

    height=500
)

st.markdown(
    "## Portfolio Allocation"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================
# FOOTER
# =========================

st.caption(
    f"Last Updated: {datetime.now().strftime('%d %b %Y %I:%M:%S %p')}"
)
