# import streamlit as st
# import pandas as pd

# st.set_page_config(
#     page_title="Civic Open Data Dashboard",
#     page_icon="📊",
#     layout="wide"
# )

# st.title("📊 Civic Open Data Dashboard")
# st.write("Agriculture, Crime and Education Public Data")

# # Load Excel files
# agriculture = pd.read_excel("Data/Agriculture_Cleaned.xlsx")
# crime = pd.read_excel("Data/Crime_Cleaned.xlsx")
# education = pd.read_excel("Data/Education_Cleaned.xlsx")

# st.success("All three datasets loaded successfully!")

# # Select domain
# domain = st.selectbox(
#     "Select Domain",
#     ["Agriculture", "Crime", "Education"]
# )

# if domain == "Agriculture":
#     st.header("🌾 Agriculture Data")
#     st.dataframe(agriculture, use_container_width=True)

# elif domain == "Crime":
#     st.header("🚨 Crime Data")
#     st.dataframe(crime, use_container_width=True)

# elif domain == "Education":
#     st.header("🎓 Education Data")
#     st.dataframe(education, use_container_width=True)

#-----------------------------------------------------------------------------------------------------

# second code...


# import streamlit as st
# import pandas as pd
# import plotly.express as px

# st.set_page_config(
#     page_title="Civic Open Data Dashboard",
#     page_icon="📊",
#     layout="wide"
# )

# # --------------------------------------------------
# # TITLE
# # --------------------------------------------------

# st.title("📊 Civic Open Data Dashboard")
# st.write(
#     "Public data dashboard for Agriculture, Crime and Education"
# )

# # --------------------------------------------------
# # LOAD DATA
# # --------------------------------------------------

# agriculture = pd.read_excel("Data/Agriculture_Cleaned.xlsx")
# crime = pd.read_excel("Data/Crime_Cleaned.xlsx")
# education = pd.read_excel("Data/Education_Cleaned.xlsx")

# # --------------------------------------------------
# # DOMAIN SELECTION
# # --------------------------------------------------

# domain = st.selectbox(
#     "Select Domain",
#     ["Agriculture", "Crime", "Education"]
# )

# # ==================================================
# # AGRICULTURE
# # ==================================================

# if domain == "Agriculture":

#     st.header("🌾 Agriculture Dashboard")

#     # Filters
#     col1, col2 = st.columns(2)

#     with col1:
#         state = st.selectbox(
#             "Select State",
#             ["All"] + sorted(agriculture["State"].dropna().unique().tolist())
#         )

#     filtered = agriculture.copy()

#     if state != "All":
#         filtered = filtered[filtered["State"] == state]

#     with col2:
#         district = st.selectbox(
#             "Select District",
#             ["All"] + sorted(filtered["District"].dropna().unique().tolist())
#         )

#     if district != "All":
#         filtered = filtered[filtered["District"] == district]

#     # KPI cards
#     c1, c2, c3, c4 = st.columns(4)

#     c1.metric(
#         "Total Records",
#         len(filtered)
#     )

#     c2.metric(
#         "Production",
#         f"{filtered['Production_Tonnes'].sum():,.0f}"
#     )

#     c3.metric(
#         "Cultivated Area",
#         f"{filtered['Area_Cultivated_Hectares'].sum():,.0f}"
#     )

#     c4.metric(
#         "Farmers",
#         f"{filtered['Farmers_Count'].sum():,.0f}"
#     )

#     # Chart
#     st.subheader("Production by District")

#     district_production = (
#         filtered.groupby("District")["Production_Tonnes"]
#         .sum()
#         .reset_index()
#     )

#     fig = px.bar(
#         district_production,
#         x="District",
#         y="Production_Tonnes",
#         title="Agricultural Production by District"
#     )

#     st.plotly_chart(fig, use_container_width=True)

#     # Data
#     st.subheader("Agriculture Data")

#     st.dataframe(
#         filtered,
#         use_container_width=True
#     )


# # ==================================================
# # CRIME
# # ==================================================

# elif domain == "Crime":

#     st.header("🚨 Crime Dashboard")

#     col1, col2 = st.columns(2)

#     with col1:
#         state = st.selectbox(
#             "Select State",
#             ["All"] + sorted(crime["State"].dropna().unique().tolist())
#         )

#     filtered = crime.copy()

#     if state != "All":
#         filtered = filtered[filtered["State"] == state]

#     with col2:
#         district = st.selectbox(
#             "Select District",
#             ["All"] + sorted(filtered["District"].dropna().unique().tolist())
#         )

#     if district != "All":
#         filtered = filtered[filtered["District"] == district]

#     # KPI cards
#     c1, c2, c3, c4 = st.columns(4)

#     c1.metric("Total Records", len(filtered))

#     c2.metric(
#         "Cases Reported",
#         f"{filtered['Cases_Reported'].sum():,.0f}"
#     )

#     c3.metric(
#         "Cases Solved",
#         f"{filtered['Cases_Solved'].sum():,.0f}"
#     )

#     c4.metric(
#         "Arrests",
#         f"{filtered['Arrests'].sum():,.0f}"
#     )

#     # Chart
#     st.subheader("Crime Cases by District")

#     crime_district = (
#         filtered.groupby("District")["Cases_Reported"]
#         .sum()
#         .reset_index()
#     )

#     fig = px.bar(
#         crime_district,
#         x="District",
#         y="Cases_Reported",
#         title="Reported Crime Cases by District"
#     )

#     st.plotly_chart(fig, use_container_width=True)

#     # Data
#     st.subheader("Crime Data")

#     st.dataframe(
#         filtered,
#         use_container_width=True
#     )


# # ==================================================
# # EDUCATION
# # ==================================================

# elif domain == "Education":

#     st.header("🎓 Education Dashboard")

#     col1, col2 = st.columns(2)

#     with col1:
#         state = st.selectbox(
#             "Select State",
#             ["All"] + sorted(education["State"].dropna().unique().tolist())
#         )

#     filtered = education.copy()

#     if state != "All":
#         filtered = filtered[filtered["State"] == state]

#     with col2:
#         district = st.selectbox(
#             "Select District",
#             ["All"] + sorted(filtered["District"].dropna().unique().tolist())
#         )

#     if district != "All":
#         filtered = filtered[filtered["District"] == district]

#     # KPI cards
#     c1, c2, c3, c4 = st.columns(4)

#     c1.metric(
#         "Total Records",
#         len(filtered)
#     )

#     c2.metric(
#         "Schools",
#         f"{filtered['Schools_Count'].sum():,.0f}"
#     )

#     c3.metric(
#         "Students",
#         f"{filtered['Students_Count'].sum():,.0f}"
#     )

#     c4.metric(
#         "Teachers",
#         f"{filtered['Teachers_Count'].sum():,.0f}"
#     )

#     # Chart 1
#     st.subheader("Students by District")

#     student_district = (
#         filtered.groupby("District")["Students_Count"]
#         .sum()
#         .reset_index()
#     )

#     fig1 = px.bar(
#         student_district,
#         x="District",
#         y="Students_Count",
#         title="Students by District"
#     )

#     st.plotly_chart(
#         fig1,
#         use_container_width=True
#     )

#     # Chart 2
#     st.subheader("Male vs Female Students")

#     gender_data = pd.DataFrame({
#         "Gender": ["Male", "Female"],
#         "Students": [
#             filtered["Male_Students"].sum(),
#             filtered["Female_Students"].sum()
#         ]
#     })

#     fig2 = px.pie(
#         gender_data,
#         names="Gender",
#         values="Students",
#         title="Male and Female Students"
#     )

#     st.plotly_chart(
#         fig2,
#         use_container_width=True
#     )

#     # Data table
#     st.subheader("Education Data")

#     st.dataframe(
#         filtered,
#         use_container_width=True
#     )



# -----------------------------------------------------------------------------------------------


import streamlit as st
import pandas as pd
import plotly.express as px


# =========================================================
# PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="Civic Open Data Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

.main-title {
    font-size: 42px;
    font-weight: 700;
    margin-bottom: 5px;
}

.subtitle {
    font-size: 18px;
    color: #666666;
    margin-bottom: 25px;
}

.section-title {
    font-size: 28px;
    font-weight: 650;
    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)


# =========================================================
# LOAD DATA
# =========================================================

@st.cache_data
def load_data():

    agriculture = pd.read_excel(
        "Data/Agriculture_Cleaned.xlsx"
    )

    crime = pd.read_excel(
        "Data/Crime_Cleaned.xlsx"
    )

    education = pd.read_excel(
        "Data/Education_Cleaned.xlsx"
    )

    return agriculture, crime, education


agriculture, crime, education = load_data()


# =========================================================
# SIDEBAR
# =========================================================

st.sidebar.title("📊 Civic Dashboard")

st.sidebar.markdown("---")

domain = st.sidebar.radio(
    "Select Domain",
    [
        "🏠 Overview",
        "🌾 Agriculture",
        "🚨 Crime",
        "🎓 Education"
    ]
)

st.sidebar.markdown("---")

st.sidebar.info(
    """
    **Civic Open Data Dashboard**

    This dashboard presents public data
    for Andhra Pradesh, Telangana and Karnataka.

    Data domains:
    - Agriculture
    - Crime
    - Education
    """
)


# =========================================================
# HEADER
# =========================================================

st.markdown(
    '<div class="main-title">📊 Civic Open Data Dashboard</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Public data visualization and accountability dashboard'
    '</div>',
    unsafe_allow_html=True
)


# =========================================================
# OVERVIEW
# =========================================================

if domain == "🏠 Overview":

    st.header("🏠 Dashboard Overview")

    st.write(
        """
        This dashboard provides an interactive view of public
        information across Agriculture, Crime and Education.
        Users can filter information by state and district
        and explore the underlying records through charts
        and tables.
        """
    )

    # -----------------------------------------------------
    # DATASET SUMMARY
    # -----------------------------------------------------

    st.subheader("📁 Dataset Summary")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.metric(
            "🌾 Agriculture Records",
            f"{len(agriculture):,}"
        )

    with c2:
        st.metric(
            "🚨 Crime Records",
            f"{len(crime):,}"
        )

    with c3:
        st.metric(
            "🎓 Education Records",
            f"{len(education):,}"
        )

    # -----------------------------------------------------
    # STATE COVERAGE
    # -----------------------------------------------------

    st.subheader("🇮🇳 State Coverage")

    states = sorted(
        set(agriculture["State"].dropna().unique())
        |
        set(crime["State"].dropna().unique())
        |
        set(education["State"].dropna().unique())
    )

    st.write("States included in the datasets:")

    cols = st.columns(len(states))

    for i, state_name in enumerate(states):

        cols[i].metric(
            "State",
            state_name
        )

    # -----------------------------------------------------
    # DATASET TABLE
    # -----------------------------------------------------

    summary = pd.DataFrame({
        "Domain": [
            "Agriculture",
            "Crime",
            "Education"
        ],
        "Records": [
            len(agriculture),
            len(crime),
            len(education)
        ],
        "Columns": [
            len(agriculture.columns),
            len(crime.columns),
            len(education.columns)
        ]
    })

    st.subheader("📋 Dataset Information")

    st.dataframe(
        summary,
        use_container_width=True,
        hide_index=True
    )


# =========================================================
# AGRICULTURE
# =========================================================

elif domain == "🌾 Agriculture":

    st.header("🌾 Agriculture Dashboard")

    # -----------------------------------------------------
    # FILTERS
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        state = st.selectbox(
            "🇮🇳 Select State",
            ["All States"] +
            sorted(
                agriculture["State"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="agriculture_state"
        )

    filtered = agriculture.copy()

    if state != "All States":

        filtered = filtered[
            filtered["State"] == state
        ]

    with col2:

        district = st.selectbox(
            "🏙️ Select District",
            ["All Districts"] +
            sorted(
                filtered["District"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="agriculture_district"
        )

    if district != "All Districts":

        filtered = filtered[
            filtered["District"] == district
        ]

    # -----------------------------------------------------
    # YEAR FILTER
    # -----------------------------------------------------

    years = sorted(
        filtered["Year"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    year = st.selectbox(
        "📅 Select Year",
        ["All Years"] + years,
        key="agriculture_year"
    )

    if year != "All Years":

        filtered = filtered[
            filtered["Year"].astype(str) == year
        ]

    st.markdown("---")

    # -----------------------------------------------------
    # KPI CARDS
    # -----------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Records",
        f"{len(filtered):,}"
    )

    c2.metric(
        "Production (Tonnes)",
        f"{filtered['Production_Tonnes'].sum():,.0f}"
    )

    c3.metric(
        "Cultivated Area",
        f"{filtered['Area_Cultivated_Hectares'].sum():,.0f}"
    )

    c4.metric(
        "Farmers",
        f"{filtered['Farmers_Count'].sum():,.0f}"
    )

    # -----------------------------------------------------
    # AGRICULTURAL PRODUCTION
    # -----------------------------------------------------

    st.subheader("📈 Agricultural Production")

    production = (
        filtered
        .groupby("District")["Production_Tonnes"]
        .sum()
        .reset_index()
        .sort_values(
            "Production_Tonnes",
            ascending=False
        )
    )

    fig = px.bar(
        production,
        x="District",
        y="Production_Tonnes",
        title="Production by District",
        labels={
            "District": "District",
            "Production_Tonnes": "Production (Tonnes)"
        }
    )

    fig.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # -----------------------------------------------------
    # CROP ANALYSIS
    # -----------------------------------------------------

    if "Crop" in filtered.columns:

        crop_data = (
            filtered
            .groupby("Crop")["Production_Tonnes"]
            .sum()
            .reset_index()
            .sort_values(
                "Production_Tonnes",
                ascending=False
            )
        )

        fig2 = px.bar(
            crop_data,
            x="Crop",
            y="Production_Tonnes",
            title="Production by Crop"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # -----------------------------------------------------
    # DATA TABLE
    # -----------------------------------------------------

    st.subheader("📋 Agriculture Data")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # DOWNLOAD
    # -----------------------------------------------------

    csv = filtered.to_csv(index=False)

    st.download_button(
        "⬇️ Download Agriculture Data",
        csv,
        "Agriculture_Filtered.csv",
        "text/csv",
        key="download_agriculture"
    )


# =========================================================
# CRIME
# =========================================================

elif domain == "🚨 Crime":

    st.header("🚨 Crime Dashboard")

    # -----------------------------------------------------
    # FILTERS
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        state = st.selectbox(
            "🇮🇳 Select State",
            ["All States"] +
            sorted(
                crime["State"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="crime_state"
        )

    filtered = crime.copy()

    if state != "All States":

        filtered = filtered[
            filtered["State"] == state
        ]

    with col2:

        district = st.selectbox(
            "🏙️ Select District",
            ["All Districts"] +
            sorted(
                filtered["District"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="crime_district"
        )

    if district != "All Districts":

        filtered = filtered[
            filtered["District"] == district
        ]

    # -----------------------------------------------------
    # YEAR FILTER
    # -----------------------------------------------------

    years = sorted(
        filtered["Year"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    year = st.selectbox(
        "📅 Select Year",
        ["All Years"] + years,
        key="crime_year"
    )

    if year != "All Years":

        filtered = filtered[
            filtered["Year"].astype(str) == year
        ]

    st.markdown("---")

    # -----------------------------------------------------
    # KPI
    # -----------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Records",
        f"{len(filtered):,}"
    )

    c2.metric(
        "Cases Reported",
        f"{filtered['Cases_Reported'].sum():,.0f}"
    )

    c3.metric(
        "Cases Solved",
        f"{filtered['Cases_Solved'].sum():,.0f}"
    )

    c4.metric(
        "Arrests",
        f"{filtered['Arrests'].sum():,.0f}"
    )

    # -----------------------------------------------------
    # CASES BY DISTRICT
    # -----------------------------------------------------

    st.subheader("📈 Reported Cases by District")

    district_crime = (
        filtered
        .groupby("District")["Cases_Reported"]
        .sum()
        .reset_index()
        .sort_values(
            "Cases_Reported",
            ascending=False
        )
    )

    fig = px.bar(
        district_crime,
        x="District",
        y="Cases_Reported",
        title="Reported Crime Cases by District"
    )

    fig.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # -----------------------------------------------------
    # CRIME TYPE
    # -----------------------------------------------------

    if "Crime_Type" in filtered.columns:

        crime_type = (
            filtered
            .groupby("Crime_Type")["Cases_Reported"]
            .sum()
            .reset_index()
            .sort_values(
                "Cases_Reported",
                ascending=False
            )
        )

        fig2 = px.bar(
            crime_type,
            x="Crime_Type",
            y="Cases_Reported",
            title="Cases by Crime Type"
        )

        st.plotly_chart(
            fig2,
            use_container_width=True
        )

    # -----------------------------------------------------
    # TABLE
    # -----------------------------------------------------

    st.subheader("📋 Crime Data")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # DOWNLOAD
    # -----------------------------------------------------

    csv = filtered.to_csv(index=False)

    st.download_button(
        "⬇️ Download Crime Data",
        csv,
        "Crime_Filtered.csv",
        "text/csv",
        key="download_crime"
    )


# =========================================================
# EDUCATION
# =========================================================

elif domain == "🎓 Education":

    st.header("🎓 Education Dashboard")

    # -----------------------------------------------------
    # FILTERS
    # -----------------------------------------------------

    col1, col2 = st.columns(2)

    with col1:

        state = st.selectbox(
            "🇮🇳 Select State",
            ["All States"] +
            sorted(
                education["State"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="education_state"
        )

    filtered = education.copy()

    if state != "All States":

        filtered = filtered[
            filtered["State"] == state
        ]

    with col2:

        district = st.selectbox(
            "🏙️ Select District",
            ["All Districts"] +
            sorted(
                filtered["District"]
                .dropna()
                .unique()
                .tolist()
            ),
            key="education_district"
        )

    if district != "All Districts":

        filtered = filtered[
            filtered["District"] == district
        ]

    # -----------------------------------------------------
    # YEAR FILTER
    # -----------------------------------------------------

    years = sorted(
        filtered["Year"]
        .dropna()
        .astype(str)
        .unique()
        .tolist()
    )

    year = st.selectbox(
        "📅 Select Year",
        ["All Years"] + years,
        key="education_year"
    )

    if year != "All Years":

        filtered = filtered[
            filtered["Year"].astype(str) == year
        ]

    st.markdown("---")

    # -----------------------------------------------------
    # KPI
    # -----------------------------------------------------

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(
        "Records",
        f"{len(filtered):,}"
    )

    c2.metric(
        "Schools",
        f"{filtered['Schools_Count'].sum():,.0f}"
    )

    c3.metric(
        "Students",
        f"{filtered['Students_Count'].sum():,.0f}"
    )

    c4.metric(
        "Teachers",
        f"{filtered['Teachers_Count'].sum():,.0f}"
    )

    # -----------------------------------------------------
    # STUDENTS BY DISTRICT
    # -----------------------------------------------------

    st.subheader("📈 Students by District")

    students = (
        filtered
        .groupby("District")["Students_Count"]
        .sum()
        .reset_index()
        .sort_values(
            "Students_Count",
            ascending=False
        )
    )

    fig = px.bar(
        students,
        x="District",
        y="Students_Count",
        title="Students by District"
    )

    fig.update_layout(
        xaxis_tickangle=-45
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

    # -----------------------------------------------------
    # MALE / FEMALE
    # -----------------------------------------------------

    gender = pd.DataFrame({
        "Gender": [
            "Male",
            "Female"
        ],
        "Students": [
            filtered["Male_Students"].sum(),
            filtered["Female_Students"].sum()
        ]
    })

    fig2 = px.pie(
        gender,
        names="Gender",
        values="Students",
        title="Male and Female Students"
    )

    st.plotly_chart(
        fig2,
        use_container_width=True
    )

    # -----------------------------------------------------
    # SCHOOL LEVEL
    # -----------------------------------------------------

    if "School_Level" in filtered.columns:

        school_level = (
            filtered
            .groupby("School_Level")["Schools_Count"]
            .sum()
            .reset_index()
        )

        fig3 = px.bar(
            school_level,
            x="School_Level",
            y="Schools_Count",
            title="Schools by School Level"
        )

        st.plotly_chart(
            fig3,
            use_container_width=True
        )

    # -----------------------------------------------------
    # TABLE
    # -----------------------------------------------------

    st.subheader("📋 Education Data")

    st.dataframe(
        filtered,
        use_container_width=True,
        hide_index=True
    )

    # -----------------------------------------------------
    # DOWNLOAD
    # -----------------------------------------------------

    csv = filtered.to_csv(index=False)

    st.download_button(
        "⬇️ Download Education Data",
        csv,
        "Education_Filtered.csv",
        "text/csv",
        key="download_education"
    )


# =========================================================
# FOOTER
# =========================================================

st.markdown("---")

st.caption(
    "Civic Open Data Dashboard | Agriculture • Crime • Education"
)