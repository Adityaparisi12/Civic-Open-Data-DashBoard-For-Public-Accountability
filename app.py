import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Civic Open Data Dashboard",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Plotly visual theme
PLOTLY_TEMPLATE = "plotly_white"
STATE_COLORS = {
    "Andhra Pradesh": "#2563EB",
    "Telangana": "#7C3AED",
    "Karnataka": "#059669"
}
DOMAIN_COLORS = {
    "Agriculture": "#10B981",
    "Crime": "#EF4444",
    "Education": "#6366F1"
}


# =========================================================
# MODERN CIVIC CSS THEME
# =========================================================

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', -apple-system, sans-serif;
    }

    :root {
        --primary: #1E3A8A;
        --accent: #3B82F6;
        --bg-soft: #F8FAFC;
        --card-border: #E2E8F0;
        --text-main: #0F172A;
        --text-muted: #64748B;
    }

    .stApp {
        background: linear-gradient(135deg, #F8FAFC 0%, #FFFFFF 50%, #F1F5F9 100%);
    }

    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #F0F4FF 0%, #F8FAFC 60%, #EEF2F6 100%);
        border-right: 1px solid #CBD5E1;
    }
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2 {
        color: #1E3A8A;
        font-weight: 800;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label {
        background: rgba(255, 255, 255, 0.7);
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 10px 14px;
        margin-bottom: 6px;
        font-weight: 600;
        transition: all 0.2s ease;
    }
    [data-testid="stSidebar"] [data-testid="stRadio"] div[role="radiogroup"] > label:hover {
        background: #DBEAFE;
        border-color: #93C5FD;
        transform: translateY(-1px);
    }

    /* Hero Banner */
    .hero-container {
        background: linear-gradient(135deg, #0F172A 0%, #1E3A8A 55%, #2563EB 100%);
        border-radius: 20px;
        padding: 36px 40px;
        color: white;
        margin-bottom: 24px;
        box-shadow: 0 10px 25px -5px rgba(30, 58, 138, 0.25);
        position: relative;
        overflow: hidden;
    }
    .hero-container::after {
        content: "";
        position: absolute;
        top: -40%;
        right: -10%;
        width: 320px;
        height: 320px;
        background: radial-gradient(circle, rgba(255,255,255,0.15) 0%, transparent 70%);
        border-radius: 50%;
    }
    .hero-tag {
        display: inline-block;
        background: rgba(255, 255, 255, 0.18);
        backdrop-filter: blur(8px);
        padding: 4px 14px;
        border-radius: 9999px;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 0.8px;
        text-transform: uppercase;
        margin-bottom: 12px;
    }
    .hero-title {
        font-size: clamp(28px, 3.2vw, 42px);
        font-weight: 800;
        letter-spacing: -0.8px;
        line-height: 1.15;
        margin: 0 0 10px 0;
    }
    .hero-subtitle {
        font-size: 15px;
        color: #E2E8F0;
        max-width: 650px;
        line-height: 1.5;
        margin: 0;
    }

    /* Metric Cards */
    .metric-card {
        padding: 20px 22px;
        border-radius: 16px;
        background: white;
        border: 1px solid #E2E8F0;
        box-shadow: 0 4px 15px -3px rgba(15, 23, 42, 0.05);
        transition: transform 0.2s ease, box-shadow 0.2s ease;
    }
    .metric-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 8px 20px -3px rgba(15, 23, 42, 0.09);
    }
    .metric-icon {
        font-size: 26px;
        margin-bottom: 8px;
        display: inline-block;
    }
    .metric-title {
        font-size: 13px;
        font-weight: 600;
        color: var(--text-muted);
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .metric-val {
        font-size: 32px;
        font-weight: 800;
        color: var(--text-main);
        line-height: 1.1;
        margin: 4px 0 6px 0;
    }
    .metric-sub {
        font-size: 12px;
        color: #64748B;
        font-weight: 500;
    }

    /* Accent borders for cards */
    .card-green { border-top: 4px solid #10B981; }
    .card-red { border-top: 4px solid #EF4444; }
    .card-purple { border-top: 4px solid #8B5CF6; }
    .card-blue { border-top: 4px solid #3B82F6; }

    /* Plotly chart container */
    div[data-testid="stPlotlyChart"] {
        background: white;
        border-radius: 16px;
        border: 1px solid #E2E8F0;
        padding: 10px;
        box-shadow: 0 4px 15px -3px rgba(15, 23, 42, 0.04);
    }

    /* Dataframe styling */
    div[data-testid="stDataFrame"] {
        border-radius: 14px;
        border: 1px solid #E2E8F0;
        background: white;
        box-shadow: 0 4px 12px -2px rgba(15, 23, 42, 0.04);
    }

    /* Filter selectboxes */
    div[data-testid="stSelectbox"] label {
        font-weight: 700;
        color: #1E293B;
        font-size: 13px;
    }

    .footer {
        text-align: center;
        color: #94A3B8;
        font-size: 12px;
        padding: 30px 0 10px 0;
        font-weight: 500;
    }
</style>
""", unsafe_allow_html=True)


# =========================================================
# DATA LOADER
# =========================================================

@st.cache_data
def load_data():
    """Loads and standardizes the cleaned Excel datasets."""
    try:
        agriculture = pd.read_excel("Data/Agriculture_Cleaned.xlsx")
    except Exception:
        agriculture = pd.DataFrame()

    try:
        crime = pd.read_excel("Data/Crime_Cleaned.xlsx")
    except Exception:
        crime = pd.DataFrame()

    try:
        education = pd.read_excel("Data/Education_Cleaned.xlsx")
    except Exception:
        education = pd.DataFrame()

    return agriculture, crime, education


agriculture, crime, education = load_data()


# =========================================================
# SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:
    st.markdown("### 🏛️ Civic Analytics")
    st.caption("Public Open Data Portal")
    st.markdown("---")

    domain = st.radio(
        "Explore Domain",
        [
            "🏠 Overview",
            "🌾 Agriculture",
            "🚨 Crime",
            "🎓 Education"
        ],
        index=0
    )

    st.markdown("---")
    st.markdown("#### 📍 Coverage")
    st.markdown("""
    - **Andhra Pradesh**
    - **Telangana**
    - **Karnataka**
    """)

    st.markdown("---")
    st.info("💡 **Tip**: Use dropdowns in each domain to filter by State, District, and Year.")


# =========================================================
# HERO HEADER BANNER
# =========================================================

st.markdown("""
<div class="hero-container">
    <div class="hero-tag">🇮🇳 Tri-State Open Data Observatory</div>
    <h1 class="hero-title">Civic Open Data Dashboard</h1>
    <p class="hero-subtitle">Interactive intelligence platform synthesizing public records across Agriculture, Public Safety, and Education for Andhra Pradesh, Telangana, and Karnataka.</p>
</div>
""", unsafe_allow_html=True)


# =========================================================
# DOMAIN: OVERVIEW
# =========================================================

if domain == "🏠 Overview":

    st.markdown("### ✨ Cross-Domain Overview")
    st.caption("Aggregated footprint across state administration records.")

    total_records = len(agriculture) + len(crime) + len(education)

    # 4 Quick Metric Cards
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="metric-card card-blue">
            <div class="metric-icon">📑</div>
            <div class="metric-title">Total Records</div>
            <div class="metric-val">{total_records:,}</div>
            <div class="metric-sub">Across 3 Public Datasets</div>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="metric-card card-green">
            <div class="metric-icon">🌾</div>
            <div class="metric-title">Agriculture</div>
            <div class="metric-val">{len(agriculture):,}</div>
            <div class="metric-sub">Farming & Crop Entries</div>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="metric-card card-red">
            <div class="metric-icon">🚨</div>
            <div class="metric-title">Crime Reports</div>
            <div class="metric-val">{len(crime):,}</div>
            <div class="metric-sub">Incidents & Case Records</div>
        </div>
        """, unsafe_allow_html=True)

    with m4:
        st.markdown(f"""
        <div class="metric-card card-purple">
            <div class="metric-icon">🎓</div>
            <div class="metric-title">Education</div>
            <div class="metric-val">{len(education):,}</div>
            <div class="metric-sub">Institutions & Student Data</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # State Summary
    datasets = {"Agriculture": agriculture, "Crime": crime, "Education": education}
    state_rows = []
    all_states = set()
    for df in datasets.values():
        if not df.empty and "State" in df.columns:
            all_states.update(df["State"].dropna().unique().tolist())

    for st_name in sorted(list(all_states)):
        for dom_name, df in datasets.items():
            cnt = int((df["State"] == st_name).sum()) if not df.empty and "State" in df.columns else 0
            state_rows.append({"State": st_name, "Domain": dom_name, "Count": cnt})

    state_df = pd.DataFrame(state_rows)

    c_left, c_right = st.columns([1.2, 1])

    with c_left:
        if not state_df.empty:
            fig_bar = px.bar(
                state_df,
                x="State",
                y="Count",
                color="Domain",
                barmode="group",
                title="📊 Record Distribution by State & Domain",
                color_discrete_map=DOMAIN_COLORS,
                template=PLOTLY_TEMPLATE,
                height=380
            )
            fig_bar.update_layout(
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                margin=dict(l=15, r=15, t=55, b=25),
                xaxis_title="",
                yaxis_title="Record Count"
            )
            st.plotly_chart(fig_bar, use_container_width=True)

    with c_right:
        if not state_df.empty:
            tot_by_domain = state_df.groupby("Domain")["Count"].sum().reset_index()
            fig_pie = px.pie(
                tot_by_domain,
                names="Domain",
                values="Count",
                hole=0.55,
                title="🍩 Domain Share of Open Data",
                color="Domain",
                color_discrete_map=DOMAIN_COLORS,
                template=PLOTLY_TEMPLATE,
                height=380
            )
            fig_pie.update_traces(textposition="inside", textinfo="percent+label")
            fig_pie.update_layout(
                margin=dict(l=15, r=15, t=55, b=25),
                showlegend=False
            )
            st.plotly_chart(fig_pie, use_container_width=True)


# =========================================================
# DOMAIN: AGRICULTURE
# =========================================================

elif domain == "🌾 Agriculture":

    st.markdown("### 🌾 Agricultural Production & Cultivation")
    st.caption("Crop yields, acreage, and farm demographics across districts.")

    if agriculture.empty:
        st.warning("⚠️ Agriculture dataset not found at `Data/Agriculture_Cleaned.xlsx`.")
    else:
        # Filters
        f1, f2, f3 = st.columns(3)
        with f1:
            st_list = ["All States"] + sorted(agriculture["State"].dropna().unique().tolist()) if "State" in agriculture.columns else ["All States"]
            sel_state = st.selectbox("🇮🇳 State", st_list, key="agri_st")

        filtered_agri = agriculture.copy()
        if sel_state != "All States":
            filtered_agri = filtered_agri[filtered_agri["State"] == sel_state]

        with f2:
            dt_list = ["All Districts"] + sorted(filtered_agri["District"].dropna().unique().tolist()) if "District" in filtered_agri.columns else ["All Districts"]
            sel_district = st.selectbox("🏙️ District", dt_list, key="agri_dist")

        if sel_district != "All Districts":
            filtered_agri = filtered_agri[filtered_agri["District"] == sel_district]

        with f3:
            yr_list = ["All Years"] + sorted(filtered_agri["Year"].dropna().astype(str).unique().tolist()) if "Year" in filtered_agri.columns else ["All Years"]
            sel_year = st.selectbox("📅 Year", yr_list, key="agri_yr")

        if sel_year != "All Years":
            filtered_agri = filtered_agri[filtered_agri["Year"].astype(str) == sel_year]

        st.markdown("<br>", unsafe_allow_html=True)

        # KPIs
        prod_val = filtered_agri["Production_Tonnes"].sum() if "Production_Tonnes" in filtered_agri.columns else 0
        area_val = filtered_agri["Area_Cultivated_Hectares"].sum() if "Area_Cultivated_Hectares" in filtered_agri.columns else 0
        farmers_val = filtered_agri["Farmers_Count"].sum() if "Farmers_Count" in filtered_agri.columns else 0

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("📋 Data Records", f"{len(filtered_agri):,}")
        k2.metric("🌾 Production (Tonnes)", f"{prod_val:,.0f}")
        k3.metric("🚜 Cultivated Area (Ha)", f"{area_val:,.0f}")
        k4.metric("👨‍🌾 Farmers Count", f"{farmers_val:,.0f}")

        st.markdown("<br>", unsafe_allow_html=True)

        # Charts
        c1, c2 = st.columns([1.2, 1])

        with c1:
            if "District" in filtered_agri.columns and "Production_Tonnes" in filtered_agri.columns:
                dist_prod = (
                    filtered_agri.groupby("District")["Production_Tonnes"]
                    .sum()
                    .reset_index()
                    .sort_values(by="Production_Tonnes", ascending=False)
                    .head(15)
                )
                fig_prod = px.bar(
                    dist_prod,
                    x="District",
                    y="Production_Tonnes",
                    title="📈 Top Districts by Production (Tonnes)",
                    color="Production_Tonnes",
                    color_continuous_scale="Greens",
                    template=PLOTLY_TEMPLATE,
                    height=400
                )
                fig_prod.update_layout(xaxis_tickangle=-45, coloraxis_showscale=False)
                st.plotly_chart(fig_prod, use_container_width=True)

        with c2:
            if "Crop" in filtered_agri.columns and "Production_Tonnes" in filtered_agri.columns:
                crop_df = (
                    filtered_agri.groupby("Crop")["Production_Tonnes"]
                    .sum()
                    .reset_index()
                    .sort_values(by="Production_Tonnes", ascending=False)
                    .head(8)
                )
                fig_crop = px.pie(
                    crop_df,
                    names="Crop",
                    values="Production_Tonnes",
                    title="🌱 Production Share by Top Crops",
                    hole=0.45,
                    template=PLOTLY_TEMPLATE,
                    height=400
                )
                fig_crop.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(fig_crop, use_container_width=True)

        # Table & Download
        with st.expander("📋 View & Export Filtered Agriculture Data", expanded=False):
            st.dataframe(filtered_agri, use_container_width=True, hide_index=True)
            csv_agri = filtered_agri.to_csv(index=False)
            st.download_button("⬇️ Download CSV", csv_agri, "Agriculture_Filtered.csv", "text/csv")


# =========================================================
# DOMAIN: CRIME
# =========================================================

elif domain == "🚨 Crime":

    st.markdown("### 🚨 Public Safety & Crime Statistics")
    st.caption("Tracking case reporting, resolution, and law enforcement metrics.")

    if crime.empty:
        st.warning("⚠️ Crime dataset not found at `Data/Crime_Cleaned.xlsx`.")
    else:
        # Filters
        f1, f2, f3 = st.columns(3)
        with f1:
            st_list = ["All States"] + sorted(crime["State"].dropna().unique().tolist()) if "State" in crime.columns else ["All States"]
            sel_state = st.selectbox("🇮🇳 State", st_list, key="crime_st")

        filtered_crime = crime.copy()
        if sel_state != "All States":
            filtered_crime = filtered_crime[filtered_crime["State"] == sel_state]

        with f2:
            dt_list = ["All Districts"] + sorted(filtered_crime["District"].dropna().unique().tolist()) if "District" in filtered_crime.columns else ["All Districts"]
            sel_district = st.selectbox("🏙️ District", dt_list, key="crime_dist")

        if sel_district != "All Districts":
            filtered_crime = filtered_crime[filtered_crime["District"] == sel_district]

        with f3:
            yr_list = ["All Years"] + sorted(filtered_crime["Year"].dropna().astype(str).unique().tolist()) if "Year" in filtered_crime.columns else ["All Years"]
            sel_year = st.selectbox("📅 Year", yr_list, key="crime_yr")

        if sel_year != "All Years":
            filtered_crime = filtered_crime[filtered_crime["Year"].astype(str) == sel_year]

        st.markdown("<br>", unsafe_allow_html=True)

        # KPIs
        reported_val = filtered_crime["Cases_Reported"].sum() if "Cases_Reported" in filtered_crime.columns else 0
        solved_val = filtered_crime["Cases_Solved"].sum() if "Cases_Solved" in filtered_crime.columns else 0
        arrests_val = filtered_crime["Arrests"].sum() if "Arrests" in filtered_crime.columns else 0
        solve_rate = (solved_val / reported_val * 100) if reported_val > 0 else 0

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("📋 Total Records", f"{len(filtered_crime):,}")
        k2.metric("🚨 Cases Reported", f"{reported_val:,.0f}")
        k3.metric("✅ Cases Solved", f"{solved_val:,.0f}", f"{solve_rate:.1f}% Solved")
        k4.metric("👮 Total Arrests", f"{arrests_val:,.0f}")

        st.markdown("<br>", unsafe_allow_html=True)

        # Charts
        c1, c2 = st.columns([1.2, 1])

        with c1:
            if "District" in filtered_crime.columns and "Cases_Reported" in filtered_crime.columns:
                dist_crime = (
                    filtered_crime.groupby("District")["Cases_Reported"]
                    .sum()
                    .reset_index()
                    .sort_values(by="Cases_Reported", ascending=True)
                    .tail(15)
                )
                fig_crime = px.bar(
                    dist_crime,
                    x="Cases_Reported",
                    y="District",
                    orientation="h",
                    title="📈 Districts by Reported Cases",
                    color="Cases_Reported",
                    color_continuous_scale="Reds",
                    template=PLOTLY_TEMPLATE,
                    height=430
                )
                fig_crime.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Cases Reported")
                st.plotly_chart(fig_crime, use_container_width=True)

        with c2:
            if "Crime_Type" in filtered_crime.columns and "Cases_Reported" in filtered_crime.columns:
                type_crime = (
                    filtered_crime.groupby("Crime_Type")["Cases_Reported"]
                    .sum()
                    .reset_index()
                    .sort_values(by="Cases_Reported", ascending=False)
                )
                fig_type = px.pie(
                    type_crime,
                    names="Crime_Type",
                    values="Cases_Reported",
                    title="🛡️ Incident Breakdown by Crime Type",
                    hole=0.45,
                    template=PLOTLY_TEMPLATE,
                    height=430
                )
                fig_type.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(fig_type, use_container_width=True)

        # Table & Download
        with st.expander("📋 View & Export Filtered Crime Data", expanded=False):
            st.dataframe(filtered_crime, use_container_width=True, hide_index=True)
            csv_crime = filtered_crime.to_csv(index=False)
            st.download_button("⬇️ Download CSV", csv_crime, "Crime_Filtered.csv", "text/csv")


# =========================================================
# DOMAIN: EDUCATION
# =========================================================

elif domain == "🎓 Education":

    st.markdown("### 🎓 Educational Infrastructure & Enrollment")
    st.caption("School density, student headcount, teacher workforce, and gender representation.")

    if education.empty:
        st.warning("⚠️ Education dataset not found at `Data/Education_Cleaned.xlsx`.")
    else:
        # Filters (with verified clean assignments)
        f1, f2, f3 = st.columns(3)
        with f1:
            st_list = ["All States"] + sorted(education["State"].dropna().unique().tolist()) if "State" in education.columns else ["All States"]
            sel_state = st.selectbox("🇮🇳 State", st_list, key="edu_st")

        filtered_edu = education.copy()
        if sel_state != "All States":
            filtered_edu = filtered_edu[filtered_edu["State"] == sel_state]

        with f2:
            dt_list = ["All Districts"] + sorted(filtered_edu["District"].dropna().unique().tolist()) if "District" in filtered_edu.columns else ["All Districts"]
            sel_district = st.selectbox("🏙️ District", dt_list, key="edu_dist")

        if sel_district != "All Districts":
            filtered_edu = filtered_edu[filtered_edu["District"] == sel_district]

        with f3:
            yr_list = ["All Years"] + sorted(filtered_edu["Year"].dropna().astype(str).unique().tolist()) if "Year" in filtered_edu.columns else ["All Years"]
            sel_year = st.selectbox("📅 Year", yr_list, key="edu_yr")

        if sel_year != "All Years":
            filtered_edu = filtered_edu[filtered_edu["Year"].astype(str) == sel_year]

        st.markdown("<br>", unsafe_allow_html=True)

        # KPIs
        schools_val = filtered_edu["Schools_Count"].sum() if "Schools_Count" in filtered_edu.columns else 0
        students_val = filtered_edu["Students_Count"].sum() if "Students_Count" in filtered_edu.columns else 0
        teachers_val = filtered_edu["Teachers_Count"].sum() if "Teachers_Count" in filtered_edu.columns else 0
        ptr_val = (students_val / teachers_val) if teachers_val > 0 else 0

        k1, k2, k3, k4 = st.columns(4)
        k1.metric("🏫 Total Schools", f"{schools_val:,.0f}")
        k2.metric("🎒 Students Enrolled", f"{students_val:,.0f}")
        k3.metric("👩‍🏫 Total Teachers", f"{teachers_val:,.0f}")
        k4.metric("📐 Student-Teacher Ratio", f"{ptr_val:.1f} : 1")

        st.markdown("<br>", unsafe_allow_html=True)

        # Charts
        c1, c2 = st.columns([1.2, 1])

        with c1:
            if "District" in filtered_edu.columns and "Students_Count" in filtered_edu.columns:
                dist_students = (
                    filtered_edu.groupby("District")["Students_Count"]
                    .sum()
                    .reset_index()
                    .sort_values(by="Students_Count", ascending=True)
                    .tail(15)
                )
                fig_stud = px.bar(
                    dist_students,
                    x="Students_Count",
                    y="District",
                    orientation="h",
                    title="📈 Student Enrollment by District",
                    color="Students_Count",
                    color_continuous_scale="Purples",
                    template=PLOTLY_TEMPLATE,
                    height=420
                )
                fig_stud.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Students")
                st.plotly_chart(fig_stud, use_container_width=True)

        with c2:
            has_gender = "Male_Students" in filtered_edu.columns and "Female_Students" in filtered_edu.columns
            if has_gender:
                gender_df = pd.DataFrame({
                    "Gender": ["Male", "Female"],
                    "Count": [
                        filtered_edu["Male_Students"].sum(),
                        filtered_edu["Female_Students"].sum()
                    ]
                })
                fig_gender = px.pie(
                    gender_df,
                    names="Gender",
                    values="Count",
                    hole=0.55,
                    title="⚖️ Student Gender Distribution",
                    color="Gender",
                    color_discrete_map={"Male": "#3B82F6", "Female": "#EC4899"},
                    template=PLOTLY_TEMPLATE,
                    height=420
                )
                fig_gender.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(fig_gender, use_container_width=True)

        # Table & Download
        with st.expander("📋 View & Export Filtered Education Data", expanded=False):
            st.dataframe(filtered_edu, use_container_width=True, hide_index=True)
            csv_edu = filtered_edu.to_csv(index=False)
            st.download_button("⬇️ Download CSV", csv_edu, "Education_Filtered.csv", "text/csv")


# =========================================================
# FOOTER
# =========================================================

st.markdown("""
<div class="footer">
    Civic Open Data Dashboard • Andhra Pradesh, Telangana, Karnataka • Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)