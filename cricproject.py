
import streamlit as st
import pandas as pd
import plotly.express as px

# --------------------------------------------------
# PAGE CONFIG
# --------------------------------------------------
st.set_page_config(
    page_title="🏏 Elite Cricket Dashboard",
    page_icon="🏏",
    layout="wide",
    initial_sidebar_state="expanded"
)

# --------------------------------------------------
# CUSTOM CSS
# --------------------------------------------------
st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right,#eaf4ff,#d9ecff);
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: #001f4d;
}

[data-testid="stSidebar"] * {
    color: white;
}

.stSidebar label, .stSidebar .stMultiSelect label {
    color: #ff4d4d !important;
    font-weight: bold;
}

/* Heading */
.main-title {
    background: #8ec5ff;
    color: black;
    padding: 22px;
    border-radius: 16px;
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    box-shadow: 0 8px 20px rgba(0,0,0,0.15);
}

/* Subtitle */
.sub-title {
    text-align:center;
    color:#1e293b;
    font-size:18px;
    margin-top:8px;
    margin-bottom:28px;
    font-weight:600;
}

/* Metric Cards */
[data-testid="metric-container"] {
    background: white;
    border-radius: 16px;
    padding: 18px;
    box-shadow: 0 10px 20px rgba(0,0,0,0.08);
    border-left: 6px solid #2563eb;
}

/* Dataframe */
div[data-testid="stDataFrame"] {
    background:white;
    border-radius:14px;
    padding:10px;
    box-shadow:0 8px 18px rgba(0,0,0,0.08);
}

/* Graph containers */
.element-container {
    margin-bottom: 25px;
}

h2, h3 {
    color:#0f172a;
    font-weight:800;
}

</style>
""", unsafe_allow_html=True)

# --------------------------------------------------
# TITLE
# --------------------------------------------------
st.markdown('<div class="main-title">🏏 Elite Live Cricket Dashboard</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-title">Advanced Analytics • Beautiful UI • Match Intelligence</div>', unsafe_allow_html=True)

# --------------------------------------------------
# LOAD EXCEL
# --------------------------------------------------
file_path = r"D:\LABMENTIX PROJECT\cricket_live_data.xlsx"

df = pd.read_excel(file_path)
df.columns = df.columns.str.strip()
df.fillna(0, inplace=True)

# --------------------------------------------------
# SIDEBAR
# --------------------------------------------------
st.sidebar.title("🎯 Filter Panel")

formats = st.sidebar.multiselect(
    "Select Format",
    df["Format"].unique(),
    default=df["Format"].unique()
)

teams = pd.concat([df["Team 1"], df["Team 2"]]).unique()

team_filter = st.sidebar.multiselect(
    "Select Teams",
    teams,
    default=teams
)

# --------------------------------------------------
# FILTER DATA
# --------------------------------------------------
filtered = df[
    (df["Format"].isin(formats)) &
    (
        df["Team 1"].isin(team_filter) |
        df["Team 2"].isin(team_filter)
    )
]

# --------------------------------------------------
# KPI SECTION
# --------------------------------------------------
c1,c2,c3,c4 = st.columns(4)

c1.metric("🏏 Matches", len(filtered))
c2.metric("🏆 Series", filtered["Series"].nunique())
c3.metric("📍 Venues", filtered["Venue"].nunique())
c4.metric("🌍 Teams", len(pd.concat([filtered["Team 1"], filtered["Team 2"]]).unique()))

st.markdown("---")

# --------------------------------------------------
# TABLE
# --------------------------------------------------
st.subheader("📋 Match Data Overview")
st.dataframe(filtered, use_container_width=True, height=420)

# --------------------------------------------------
# GRAPH 1
# --------------------------------------------------
st.subheader("📊 Match Format Distribution")

fig1 = px.pie(
    filtered,
    names="Format",
    hole=0.60,
    color_discrete_sequence=px.colors.qualitative.Bold
)

st.plotly_chart(fig1, use_container_width=True)

# --------------------------------------------------
# GRAPH 2
# --------------------------------------------------
st.subheader("🏆 Matches by Series")

series_df = filtered["Series"].value_counts().reset_index()
series_df.columns = ["Series","Count"]

fig2 = px.bar(
    series_df,
    x="Series",
    y="Count",
    text="Count",
    color="Count",
    color_continuous_scale="Blues"
)

st.plotly_chart(fig2, use_container_width=True)

# --------------------------------------------------
# GRAPH 3
# --------------------------------------------------
st.subheader("⚔ Team Appearance Frequency")

team_df = pd.concat([filtered["Team 1"], filtered["Team 2"]]).value_counts().reset_index()
team_df.columns = ["Team","Count"]

fig3 = px.bar(
    team_df,
    x="Team",
    y="Count",
    text="Count",
    color="Count",
    color_continuous_scale="Reds"
)

st.plotly_chart(fig3, use_container_width=True)

# --------------------------------------------------
# GRAPH 4
# --------------------------------------------------
st.subheader("🚀 Run Rate Comparison")

rr1 = filtered[["Team 1","RR 1"]].copy()
rr1.columns = ["Team","Run Rate"]

rr2 = filtered[["Team 2","RR 2"]].copy()
rr2.columns = ["Team","Run Rate"]

rr = pd.concat([rr1, rr2])

fig4 = px.box(
    rr,
    x="Team",
    y="Run Rate",
    color="Team"
)

st.plotly_chart(fig4, use_container_width=True)

# --------------------------------------------------
# SEARCH
# --------------------------------------------------
st.subheader("🔍 Search Team")

search = st.text_input("Enter Team Name")

if search:
    result = filtered[
        filtered["Team 1"].str.contains(search, case=False, na=False) |
        filtered["Team 2"].str.contains(search, case=False, na=False)
    ]
    st.dataframe(result, use_container_width=True)

# --------------------------------------------------
# FOOTER
# --------------------------------------------------
st.caption("Designed with Streamlit • Premium Dashboard UI")
