
import streamlit as st
import pandas as pd
import openpyxl
import plotly.express as px
import statistics

# ==========================================
# PAGE CONFIGURATION
# ==========================================
st.set_page_config(
    page_title="Weekly Sales Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# CUSTOM CSS
# ==========================================

# ==========================================
# FIXED PROFESSIONAL CSS
# ==========================================
st.markdown("""
<style>

/* Main application background */
.stApp {
    background: #0B1120 !important;
    color: #F8FAFC !important;
}

/* Main content text */
.stApp p,
.stApp span,
.stApp label,
.stApp li,
.stApp div {
    color: inherit;
}

/* Headings */
h1, h2, h3, h4, h5, h6 {
    color: #F8FAFC !important;
}

/* Paragraphs */
p {
    color: #CBD5E1 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #111827 !important;
}

[data-testid="stSidebar"] * {
    color: #F8FAFC !important;
}

/* Sidebar radio buttons */
[data-testid="stSidebar"] [role="radiogroup"] label {
    color: #FFFFFF !important;
}

/* Metrics */
[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #1E293B, #253550
    ) !important;

    padding: 20px;
    border-radius: 15px;
    border: 1px solid #475569;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

[data-testid="stMetricDelta"] {
    color: #4ADE80 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stDateInput input {
    background-color: #1E293B !important;
    color: #FFFFFF !important;
    border: 1px solid #64748B !important;
}

.stTextInput input::placeholder {
    color: #94A3B8 !important;
}

/* Select boxes */
.stSelectbox div[data-baseweb="select"] {
    background-color: #1E293B !important;
    color: white !important;
}

.stSelectbox div[data-baseweb="select"] * {
    color: white !important;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: #7C3AED !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 10px;
    font-weight: bold;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #6D28D9 !important;
    color: white !important;
}

/* Tables */
[data-testid="stTable"],
[data-testid="stDataFrame"] {
    background: #1E293B !important;
    color: #FFFFFF !important;
    border-radius: 12px;
    border: 1px solid #475569;
}

/* Alerts */
[data-testid="stAlert"] {
    color: #FFFFFF !important;
}

/* Captions */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #94A3B8 !important;
}

/* Main title */
.main-title {
    font-size: 34px;
    font-weight: 800;
    color: #A78BFA !important;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    color: #CBD5E1 !important;
    font-size: 15px;
    margin-bottom: 25px;
}

/* Dividers */
hr {
    border-color: #334155 !important;
}

/* Expander */
[data-testid="stExpander"] {
    background: #1E293B !important;
    border: 1px solid #475569 !important;
}

/* Checkbox and radio text */
.stCheckbox label,
.stRadio label {
    color: #FFFFFF !important;
}

/* Footer */
.footer {
    color: #94A3B8 !important;
    text-align: center;
    padding: 15px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# LOAD EXCEL DATA
# ==========================================
@st.cache_data
def load_data():
    df = pd.read_excel(
        "weekly_report.xlsx",
        engine="openpyxl",
        sheet_name="weekly_report"
    )
    return df


try:
    df = load_data()

except FileNotFoundError:
    st.error("⚠️ weekly_report.xlsx file not found!")
    st.stop()

except Exception as e:
    st.error(f"Error loading Excel file: {e}")
    st.stop()


# ==========================================
# SIDEBAR
# ==========================================
with st.sidebar:

    st.markdown("## 📊 SALES PRO")

    st.caption("Business Intelligence Dashboard")

    st.divider()

    st.markdown("### 🧭 Navigation")

    page = st.radio(
        "Select Dashboard",
        [
            "🏠 Overview",
            "📊 Analytics",
            "📋 Sales Report",
            "📈 Statistics"
        ]
    )

    st.divider()

    st.markdown("### 🎯 Dashboard Info")

    st.info(
        "Monitor weekly revenue, "
        "expenses and product performance."
    )

    st.markdown("### 📅 Report Period")
    st.write("Weekly Sales Report")

    st.divider()

    st.caption("🚀 Powered by Streamlit")


# ==========================================
# CALCULATIONS
# ==========================================
total_revenue = df["Revenue"].sum()
total_expense = df["Price"].sum()
average_revenue = df["Revenue"].mean()
median_revenue = df["Revenue"].median()

total_profit = total_revenue - total_expense

max_revenue = df["Revenue"].max()
min_revenue = df["Revenue"].min()

if not df.empty:
    mode_revenue = statistics.mode(df["Revenue"])
else:
    mode_revenue = 0


# ==========================================
# HEADER
# ==========================================
st.markdown(
    '<div class="main-title">🚀 Weekly Sales Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Welcome to your business intelligence and sales analytics platform.'
    '</div>',
    unsafe_allow_html=True
)


# ==========================================
# OVERVIEW PAGE
# ==========================================
if page == "🏠 Overview":

    st.header("📌 Business Overview")

    st.write(
        "Track your weekly sales performance, revenue, "
        "expenses and overall business growth."
    )

    # KPI CARDS
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "💰 Total Revenue",
            f"₹{total_revenue:,.2f}"
        )

    with col2:
        st.metric(
            "💸 Total Expenses",
            f"₹{total_expense:,.2f}"
        )

    with col3:
        st.metric(
            "📈 Net Profit",
            f"₹{total_profit:,.2f}"
        )

    with col4:
        st.metric(
            "📦 Total Products",
            f"{df['Product'].nunique():,}"
        )

    st.divider()

    # CHARTS
    st.subheader("📊 Revenue Overview")

    col1, col2 = st.columns(2)

    with col1:

        pie_chart = px.pie(
            df,
            names="Product",
            values="Revenue",
            hole=0.55,
            title="Revenue by Product",
            color_discrete_sequence=px.colors.qualitative.Bold
        )

        pie_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            pie_chart,
            use_container_width=True
        )

    with col2:

        bar_chart = px.bar(
            df,
            x="Product",
            y="Revenue",
            color="Revenue",
            title="Product Revenue Comparison",
            color_continuous_scale="Viridis",
            text_auto=".2s"
        )

        bar_chart.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            font_color="white"
        )

        st.plotly_chart(
            bar_chart,
            use_container_width=True
        )

    st.divider()

    # QUICK STATISTICS
    st.subheader("⚡ Quick Insights")

    col1, col2, col3 = st.columns(3)

    col1.info(f"Highest Revenue: ₹{max_revenue:,.2f}")
    col2.success(f"Average Revenue: ₹{average_revenue:,.2f}")
    col3.warning(f"Lowest Revenue: ₹{min_revenue:,.2f}")


# ==========================================
# ANALYTICS PAGE
# ==========================================
elif page == "📊 Analytics":

    st.header("📊 Sales Analytics")

    st.write("Explore detailed product-wise sales performance.")

    col1, col2 = st.columns(2)

    with col1:

        chart1 = px.bar(
            df,
            x="Product",
            y="Revenue",
            title="Revenue Analysis",
            color="Product",
            text_auto=True
        )

        chart1.update_layout(template="plotly_dark")

        st.plotly_chart(
            chart1,
            use_container_width=True
        )

    with col2:

        chart2 = px.pie(
            df,
            names="Product",
            values="Price",
            title="Expense Distribution",
            hole=0.4
        )

        chart2.update_layout(template="plotly_dark")

        st.plotly_chart(
            chart2,
            use_container_width=True
        )

    # REVENUE AND EXPENSE COMPARISON
    st.subheader("💹 Revenue vs Expenses")

    comparison = df[["Product", "Revenue", "Price"]].melt(
        id_vars="Product",
        var_name="Type",
        value_name="Amount"
    )

    compare_chart = px.bar(
        comparison,
        x="Product",
        y="Amount",
        color="Type",
        barmode="group",
        title="Product-wise Revenue and Expenses",
        color_discrete_sequence=["#8B5CF6", "#F59E0B"]
    )

    compare_chart.update_layout(template="plotly_dark")

    st.plotly_chart(
        compare_chart,
        use_container_width=True
    )


# ==========================================
# SALES REPORT PAGE
# ==========================================
elif page == "📋 Sales Report":

    st.header("📋 Weekly Sales Report")

    st.write("View and filter your original Excel sales data.")

    # SEARCH FILTER
    search = st.text_input(
        "🔍 Search Product",
        placeholder="Enter product name..."
    )

    filtered_df = df.copy()

    if search:
        filtered_df = filtered_df[
            filtered_df["Product"]
            .astype(str)
            .str.contains(search, case=False, na=False)
        ]

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    st.success(
        f"Showing {len(filtered_df)} of {len(df)} records"
    )

    # DOWNLOAD EXCEL
    excel_file = "weekly_sales_filtered.xlsx"

    filtered_df.to_excel(
        excel_file,
        index=False,
        engine="openpyxl"
    )

    with open(excel_file, "rb") as file:

        st.download_button(
            label="📥 Download Sales Report",
            data=file,
            file_name="weekly_sales_report.xlsx",
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )


# ==========================================
# STATISTICS PAGE
# ==========================================
elif page == "📈 Statistics":

    st.header("📈 Statistical Analysis")

    st.write(
        "Complete statistical analysis of your weekly sales data."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Revenue", f"₹{total_revenue:,.2f}")
    col2.metric("Average Revenue", f"₹{average_revenue:,.2f}")
    col3.metric("Median Revenue", f"₹{median_revenue:,.2f}")

    st.divider()

    # STATISTICS TABLE
    statistics_data = {
        "Statistical Measure": [
            "Total Expense",
            "Total Revenue",
            "Net Profit",
            "Maximum Revenue",
            "Minimum Revenue",
            "Average Revenue",
            "Median Revenue",
            "Mode Revenue"
        ],

        "Result": [
            f"₹{total_expense:,.2f}",
            f"₹{total_revenue:,.2f}",
            f"₹{total_profit:,.2f}",
            f"₹{max_revenue:,.2f}",
            f"₹{min_revenue:,.2f}",
            f"₹{average_revenue:,.2f}",
            f"₹{median_revenue:,.2f}",
            f"₹{mode_revenue:,.2f}"
        ]
    }

    stats_df = pd.DataFrame(statistics_data)

    st.subheader("📑 All Statistical Calculations")

    st.table(stats_df)

    st.divider()

    # REVENUE DISTRIBUTION
    st.subheader("📊 Revenue Distribution")

    histogram = px.histogram(
        df,
        x="Revenue",
        nbins=10,
        title="Weekly Revenue Frequency",
        color_discrete_sequence=["#8B5CF6"]
    )

    histogram.update_layout(template="plotly_dark")

    st.plotly_chart(
        histogram,
        use_container_width=True
    )


# ==========================================
# FOOTER
# ==========================================
st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#94A3B8; padding:15px;">
        © 2026 Weekly Sales Dashboard |
        Built with ❤️ using Streamlit, Pandas & Plotly
        <br>
        🚀 Business Intelligence Dashboard
    </div>
    """,
    unsafe_allow_html=True
)
