
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =====================================================
# PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="RESTAURANT TIPPING BEHAVIOR ANALYSIS",
    layout="wide"
)
# =====================================================
# CUSTOM DARK THEME
# =====================================================

st.markdown("""
<style>

.stApp {
    background-color: #10141C;
    color: #F1F5F9;
}

h1, h2, h3, h4 {
    color: #48D597 !important;
    font-weight: 700;
}

p, label, li {
    color: #E2E8F0 !important;
}

[data-testid="stMetric"] {
    background-color: #1C2533;
    border: 1px solid #34445A;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

[data-testid="stMetricValue"] {
    color: #48D597 !important;
    font-weight: bold;
}

[data-testid="stSidebar"] {
    background-color: #161D29;
}

.stDownloadButton button {
    background-color: #238636;
    color: white !important;
    border-radius: 8px;
    border: none;
    font-weight: bold;
}

.stDownloadButton button:hover {
    background-color: #2EA043;
    color: white !important;
}

/* Streamlit Top Header */
[data-testid="stHeader"] {
    background-color: #10141C !important;
}

/* Top-right Toolbar */
[data-testid="stToolbar"] {
    background-color: #10141C !important;
}

/* Deploy Button */
[data-testid="stAppDeployButton"] {
    background-color: #1C2533 !important;
    color: #FFFFFF !important;
}

/* Three-dot Menu */
[data-testid="stMainMenu"] {
    background-color: #1C2533 !important;
    color: #FFFFFF !important;
}

/* Header Icons */
[data-testid="stHeader"] button {
    color: #FFFFFF !important;
}

/* Top-right Menu Text */
[data-testid="stMainMenu"] span,
[data-testid="stMainMenu"] svg {
    color: #FFFFFF !important;
    fill: #FFFFFF !important;
}

</style>
""", unsafe_allow_html=True)

# =====================================================
# PROJECT PATH
# =====================================================

ROOT = Path(__file__).resolve().parent.parent

DATA_PATH = ROOT / "dataset" / "cleaned_tips.csv"

# =====================================================
# LOAD DATASET
# =====================================================

@st.cache_data
def load_data():
    return pd.read_csv(DATA_PATH)

df = load_data()

# =====================================================
# DASHBOARD TITLE
# =====================================================

st.title("RESTAURANT TIPPING BEHAVIOR ANALYSIS")

st.markdown(
    "### Understanding Customer Tipping Patterns and Behavior"
)

st.divider()

# =====================================================
# SIDEBAR FILTERS
# =====================================================
st.sidebar.title("RESTAURANT ANALYSIS")
st.sidebar.title("Dashboard Filters")

st.sidebar.write("Explore restaurant tipping behavior.")

st.sidebar.subheader("Filter Customer Data")

selected_gender = st.sidebar.multiselect(
    "Select Gender",
    options=df['sex'].unique(),
    default=df['sex'].unique()
)

selected_smoker = st.sidebar.multiselect(
    "Select Smoker Status",
    options=df['smoker'].unique(),
    default=df['smoker'].unique()
)

selected_day = st.sidebar.multiselect(
    "Select Day",
    options=df['day'].unique(),
    default=df['day'].unique()
)

selected_time = st.sidebar.multiselect(
    "Select Time",
    options=df['time'].unique(),
    default=df['time'].unique()
)

# =====================================================
# APPLY FILTERS
# =====================================================

filtered_df = df[
    (df['sex'].isin(selected_gender)) &
    (df['smoker'].isin(selected_smoker)) &
    (df['day'].isin(selected_day)) &
    (df['time'].isin(selected_time))
]

st.sidebar.write(f"Filtered Records: {len(filtered_df)}")

# =====================================================
# CHECK FILTERED DATA
# =====================================================

if filtered_df.empty:

    st.warning("No records found. Please change your filters.")

else:

    # =================================================
    # KPI CALCULATIONS
    # =================================================

    total_records = len(filtered_df)

    average_bill = filtered_df['total_bill'].mean()
    average_tip = filtered_df['tip'].mean()
    average_tip_percentage = filtered_df['tip_percentage'].mean()

    st.subheader("Restaurant Performance Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Transactions", total_records)

    col2.metric("Average Bill", f"₹{average_bill:.2f}")

    col3.metric("Average Tip", f"₹{average_tip:.2f}")

    col4.metric("Average Tip %", f"{average_tip_percentage:.2f}%")

    st.divider()

    # =================================================
    # GENDER-WISE TIPPING ANALYSIS
    # =================================================

    st.subheader("Gender-wise Tipping Analysis")

    gender_analysis = (
        filtered_df.groupby('sex')
        .agg(
            Average_Tip_Percentage=('tip_percentage', 'mean'),
            Average_Tip=('tip', 'mean')
        )
        .reset_index()
    )

    fig_gender = px.bar(
        gender_analysis,
        x='sex',
        y='Average_Tip_Percentage',
        color='sex',
        text_auto='.2f',
        title='Average Tip Percentage by Gender',
        labels={
            'sex': 'Gender',
            'Average_Tip_Percentage': 'Average Tip (%)'
        }
    )

    fig_gender.update_layout(
        showlegend=False,
        template='plotly_dark'
    )

    st.plotly_chart(fig_gender, use_container_width=True)

    # =================================================
    # SMOKER VS NON-SMOKER ANALYSIS
    # =================================================

    st.divider()

    st.subheader("Smoker vs Non-Smoker Tipping Analysis")

    smoker_analysis = (
        filtered_df.groupby('smoker')
        .agg(
            Average_Tip_Percentage=('tip_percentage', 'mean'),
            Average_Tip=('tip', 'mean')
        )
        .reset_index()
    )

    fig_smoker = px.bar(
        smoker_analysis,
        x='smoker',
        y='Average_Tip_Percentage',
        color='smoker',
        text_auto='.2f',
        title='Average Tip Percentage: Smoker vs Non-Smoker',
        labels={
            'smoker': 'Smoker Status',
            'Average_Tip_Percentage': 'Average Tip (%)'
        }
    )

    fig_smoker.update_layout(
        showlegend=False,
        template='plotly_dark'
    )

    st.plotly_chart(fig_smoker, use_container_width=True)

    # =================================================
    # DAY-WISE TIPPING ANALYSIS
    # =================================================

    st.divider()

    st.subheader("Day-wise Tipping Analysis")

    day_analysis = (
        filtered_df.groupby('day')
        .agg(
            Average_Tip_Percentage=('tip_percentage', 'mean'),
            Average_Tip=('tip', 'mean'),
            Customer_Count=('tip', 'count')
        )
        .reset_index()
    )

    day_order = ['Thur', 'Fri', 'Sat', 'Sun']

    day_analysis['day'] = pd.Categorical(
        day_analysis['day'],
        categories=day_order,
        ordered=True
    )

    day_analysis = day_analysis.sort_values('day')

    fig_day = px.bar(
        day_analysis,
        x='day',
        y='Average_Tip_Percentage',
        color='day',
        text_auto='.2f',
        title='Average Tip Percentage by Day',
        labels={
            'day': 'Day',
            'Average_Tip_Percentage': 'Average Tip (%)'
        }
    )

    fig_day.update_layout(
        showlegend=False,
        template='plotly_dark'
    )

    st.plotly_chart(fig_day, use_container_width=True)

    # =================================================
    # LUNCH VS DINNER ANALYSIS
    # =================================================

    st.divider()

    st.subheader("Lunch vs Dinner Tipping Analysis")

    time_analysis = (
        filtered_df.groupby('time')
        .agg(
            Average_Tip_Percentage=('tip_percentage', 'mean'),
            Average_Tip=('tip', 'mean'),
            Customer_Count=('tip', 'count')
        )
        .reset_index()
    )

    fig_time = px.bar(
        time_analysis,
        x='time',
        y='Average_Tip_Percentage',
        color='time',
        text_auto='.2f',
        title='Average Tip Percentage: Lunch vs Dinner',
        labels={
            'time': 'Restaurant Time',
            'Average_Tip_Percentage': 'Average Tip (%)'
        }
    )

    fig_time.update_layout(
        showlegend=False,
        template='plotly_dark'
    )

    st.plotly_chart(fig_time, use_container_width=True)

    # =================================================
    # PARTY SIZE ANALYSIS
    # =================================================

    st.divider()

    st.subheader("Party Size Tipping Analysis")

    party_analysis = (
        filtered_df.groupby('size')
        .agg(
            Average_Tip=('tip', 'mean'),
            Average_Tip_Percentage=('tip_percentage', 'mean'),
            Average_Bill=('total_bill', 'mean'),
            Customer_Count=('tip', 'count')
        )
        .reset_index()
    )

    fig_party = px.bar(
        party_analysis,
        x='size',
        y='Average_Tip_Percentage',
        color='size',
        text_auto='.2f',
        title='Average Tip Percentage by Party Size',
        labels={
            'size': 'Party Size',
            'Average_Tip_Percentage': 'Average Tip (%)'
        }
    )

    fig_party.update_layout(
        showlegend=False,
        template='plotly_dark'
    )

    st.plotly_chart(fig_party, use_container_width=True)

    # =================================================
    # BILL AMOUNT VS TIP ANALYSIS
    # =================================================

    st.divider()

    st.subheader("Bill Amount vs Tip Relationship")

    fig_bill = px.scatter(
        filtered_df,
        x='total_bill',
        y='tip',
        color='sex',
        size='size',
        hover_data=['day', 'time', 'smoker'],
        title='Relationship Between Total Bill and Tip Amount',
        labels={
            'total_bill': 'Total Bill (₹)',
            'tip': 'Tip Amount (₹)',
            'sex': 'Gender',
            'size': 'Party Size'
        }
    )

    fig_bill.update_layout(
        template='plotly_dark'
    )

    st.plotly_chart(fig_bill, use_container_width=True)

    # =================================================
    # CORRELATION HEATMAP
    # =================================================

    st.divider()

    st.subheader("Correlation Analysis")

    correlation = filtered_df[
        ['total_bill', 'tip', 'size', 'tip_percentage']
    ].corr()

    fig_corr = px.imshow(
        correlation,
        text_auto='.2f',
        color_continuous_scale='RdBu_r',
        aspect='auto',
        title='Restaurant Tipping Correlation Heatmap',
        labels=dict(color="Correlation")
    )

    fig_corr.update_layout(
        template='plotly_dark'
    )

    st.plotly_chart(fig_corr, use_container_width=True)

    # =================================================
    # AUTOMATIC BUSINESS INSIGHTS
    # =================================================

    st.divider()

    st.subheader("💡 Business Insights")

    highest_day = (
        filtered_df.groupby('day')['tip_percentage']
        .mean()
        .idxmax()
    )

    highest_gender = (
        filtered_df.groupby('sex')['tip_percentage']
        .mean()
        .idxmax()
    )

    highest_time = (
        filtered_df.groupby('time')['tip_percentage']
        .mean()
        .idxmax()
    )

    avg_tip_percentage = filtered_df['tip_percentage'].mean()

    st.info(
        f"📅 {highest_day} has the highest average tip percentage."
    )

    st.info(
        f"👥 {highest_gender} customers have the highest average tip percentage."
    )

    st.info(
        f"🕒 {highest_time} has the highest average tip percentage."
    )

    st.success(
        f"💰 Overall average tip percentage is {avg_tip_percentage:.2f}%."
    )

    # =================================================
    # DOWNLOAD FILTERED DATASET
    # =================================================

    st.divider()

    st.subheader("📥 Download Analysis Data")

    csv_data = filtered_df.to_csv(index=False).encode('utf-8')

    st.download_button(
        label="Download Filtered Data (CSV)",
        data=csv_data,
        file_name="restaurant_tipping_analysis.csv",
        mime="text/csv"
    )
