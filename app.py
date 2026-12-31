import base64
import os
import streamlit as st
import pandas as pd
import plotly.express as px

# =========================================================
# PAGE CONFIGURATION
# =========================================================
st.set_page_config(
    page_title="Civic Open Data Dashboard",
    page_icon="🏛️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Vibrant Portal Color System
PLOTLY_TEMPLATE = "plotly_white"
STATE_COLORS = {
    "Andhra Pradesh": "#2563EB",  # Royal Blue
    "Telangana": "#7C3AED",       # Vivid Violet
    "Karnataka": "#059669"        # Emerald
}
DOMAIN_COLORS = {
    "Agriculture": "#10B981",     # Emerald
    "Crime": "#F43F5E",           # Rose Red
    "Education": "#4F46E5"        # Indigo
}
MULTI_PALETTE = [
    "#2563EB", "#7C3AED", "#10B981", "#F59E0B",
    "#F43F5E", "#0EA5E9", "#8B5CF6", "#EC4899"
]

# Dynamic Sidebar & Accent Themes per Domain
DOMAIN_THEMES = {
    "🏠 Overview": {
        "primary": "#2563EB",
        "secondary": "#4F46E5",
        "soft": "#EFF6FF",
        "border": "#BFDBFE",
        "text": "#1E3A8A",
        "shadow": "rgba(37, 99, 235, 0.35)"
    },
    "🌾 Agriculture": {
        "primary": "#059669",
        "secondary": "#10B981",
        "soft": "#ECFDF5",
        "border": "#A7F3D0",
        "text": "#065F46",
        "shadow": "rgba(5, 150, 105, 0.35)"
    },
    "🚨 Crime": {
        "primary": "#E11D48",
        "secondary": "#F43F5E",
        "soft": "#FFF1F2",
        "border": "#FECDD3",
        "text": "#9F1239",
        "shadow": "rgba(225, 29, 72, 0.35)"
    },
    "🎓 Education": {
        "primary": "#7C3AED",
        "secondary": "#6366F1",
        "soft": "#F5F3FF",
        "border": "#DDD6FE",
        "text": "#5B21B6",
        "shadow": "rgba(124, 58, 237, 0.35)"
    }
}

ALL_CHART_TYPES = [
    "Bar Chart",
    "Horizontal Bar Chart",
    "Pie Chart",
    "Donut Chart",
    "Line Chart",
    "Area Chart",
    "Grouped Bar Chart",
    "Stacked Bar Chart",
    "Scatter Plot",
    "Histogram",
    "Heatmap",
    "Treemap",
    "Box Plot",
    "Funnel Chart"
]

# Track active domain in session state
if "domain" not in st.session_state:
    st.session_state.domain = "🏠 Overview"

active_domain = st.session_state.domain
theme = DOMAIN_THEMES[active_domain]


# =========================================================
# CLEAN PORTAL CSS THEME (DYNAMIC SIDEBAR + BOLD HERO)
# =========================================================
st.markdown(f"""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {{
        font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
    }}

    header[data-testid="stHeader"] {{
        background: rgba(241, 245, 249, 0.85);
        backdrop-filter: blur(8px);
    }}

    .stApp {{
        background: linear-gradient(180deg, #EEF2FF 0%, #F8FAFC 28%, #F1F5F9 100%);
    }}

    .block-container {{
        padding-top: 4.2rem !important;
        padding-bottom: 3rem !important;
        max-width: 1420px;
    }}

    /* =====================================================
       CLEAN LIGHT SIDEBAR WITH DYNAMIC ACTIVE COLOR
    ===================================================== */
    section[data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #FFFFFF 0%, #F8FAFC 100%) !important;
        border-right: 1px solid #E2E8F0 !important;
    }}
    section[data-testid="stSidebar"] hr {{
        border-color: #E2E8F0 !important;
        margin: 1rem 0;
    }}

    .sidebar-brand {{
        display: flex;
        align-items: center;
        gap: 12px;
        padding: 12px 14px;
        border-radius: 14px;
        background: {theme["soft"]};
        border: 1px solid {theme["border"]};
        margin-bottom: 14px;
        transition: all 0.25s ease;
    }}
    .sidebar-brand-icon {{
        width: 40px;
        height: 40px;
        border-radius: 10px;
        background: linear-gradient(135deg, {theme["primary"]}, {theme["secondary"]});
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        color: #FFFFFF !important;
        box-shadow: 0 4px 12px {theme["shadow"]};
    }}
    .sidebar-brand-title {{
        font-size: 16px;
        font-weight: 800;
        color: #0F172A !important;
        line-height: 1.2;
    }}
    .sidebar-brand-sub {{
        font-size: 11px;
        color: #475569 !important;
        font-weight: 600;
    }}

    section[data-testid="stSidebar"] h5 {{
        font-size: 11px !important;
        font-weight: 800 !important;
        letter-spacing: 0.8px !important;
        color: #64748B !important;
        margin-bottom: 8px !important;
    }}

    /* Sidebar Navigation Buttons */
    section[data-testid="stSidebar"] div.stButton > button {{
        width: 100%;
        justify-content: flex-start !important;
        text-align: left !important;
        border-radius: 12px !important;
        padding: 10px 14px !important;
        margin-bottom: 6px !important;
        font-weight: 700 !important;
        font-size: 14px !important;
        transition: all 0.18s ease !important;
        border: 1px solid #E2E8F0 !important;
        background: #FFFFFF !important;
        color: #334155 !important;
        box-shadow: 0 1px 2px rgba(15, 23, 42, 0.03) !important;
    }}
    section[data-testid="stSidebar"] div.stButton > button:hover {{
        background: {theme["soft"]} !important;
        border-color: {theme["border"]} !important;
        color: {theme["text"]} !important;
        transform: translateX(3px);
    }}
    /* Active Domain Button (type="primary") */
    section[data-testid="stSidebar"] div.stButton > button[kind="primary"] {{
        background: linear-gradient(135deg, {theme["primary"]} 0%, {theme["secondary"]} 100%) !important;
        border-color: {theme["primary"]} !important;
        color: #FFFFFF !important;
        box-shadow: 0 6px 16px -4px {theme["shadow"]} !important;
    }}
    section[data-testid="stSidebar"] div.stButton > button[kind="primary"]:hover {{
        color: #FFFFFF !important;
        transform: translateX(3px);
    }}

    .sidebar-states-box {{
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 12px 14px;
        font-size: 13px;
        line-height: 1.9;
        color: #334155 !important;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
    }}
    .sidebar-tip {{
        background: {theme["soft"]};
        border: 1px solid {theme["border"]};
        border-left: 4px solid {theme["primary"]};
        border-radius: 10px;
        padding: 11px 12px;
        font-size: 12px;
        color: {theme["text"]} !important;
        line-height: 1.5;
    }}

    /* =====================================================
       HERO PORTAL BANNER (BRIGHT WHITE TITLE)
    ===================================================== */
    .hero-banner {{
        background: linear-gradient(135deg, #0F172A 0%, {theme["text"]} 55%, {theme["primary"]} 100%);
        border-radius: 22px;
        padding: 34px 38px;
        margin-bottom: 24px;
        position: relative;
        overflow: hidden;
        box-shadow: 0 18px 36px -12px {theme["shadow"]};
        border: 1px solid rgba(255, 255, 255, 0.14);
    }}
    .hero-banner::before {{
        content: "";
        position: absolute;
        top: -55%;
        right: -8%;
        width: 380px;
        height: 380px;
        background: radial-gradient(circle, rgba(255, 255, 255, 0.18) 0%, transparent 70%);
        border-radius: 50%;
        pointer-events: none;
    }}
    .hero-badge {{
        display: inline-flex;
        align-items: center;
        gap: 6px;
        background: rgba(255, 255, 255, 0.16);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255, 255, 255, 0.28);
        color: #FFFFFF !important;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 0.9px;
        text-transform: uppercase;
        padding: 5px 14px;
        border-radius: 999px;
        margin-bottom: 12px;
        position: relative;
        z-index: 1;
    }}
    .hero-banner h1.hero-title,
    .hero-title {{
        font-size: clamp(26px, 3vw, 38px) !important;
        font-weight: 800 !important;
        color: #FFFFFF !important;
        letter-spacing: -0.7px !important;
        line-height: 1.15 !important;
        margin: 0 0 8px 0 !important;
        padding: 0 !important;
        position: relative;
        z-index: 1;
    }}
    .hero-sub {{
        font-size: 15px;
        color: #E2E8F0 !important;
        max-width: 720px;
        line-height: 1.55;
        margin: 0 0 18px 0;
        position: relative;
        z-index: 1;
    }}
    .hero-pills {{
        display: flex;
        flex-wrap: wrap;
        gap: 10px;
        position: relative;
        z-index: 1;
    }}
    .hero-pill {{
        background: rgba(255, 255, 255, 0.12);
        border: 1px solid rgba(255, 255, 255, 0.22);
        color: #FFFFFF !important;
        font-size: 12px;
        font-weight: 600;
        padding: 5px 12px;
        border-radius: 8px;
    }}

    /* Section Headings */
    .sec-head {{
        display: flex;
        align-items: center;
        gap: 10px;
        margin: 6px 0 4px 0;
    }}
    .sec-dot {{
        width: 10px;
        height: 24px;
        border-radius: 6px;
        background: linear-gradient(180deg, {theme["primary"]}, {theme["secondary"]});
    }}
    .sec-title {{
        font-size: 20px;
        font-weight: 800;
        color: #0F172A;
        letter-spacing: -0.3px;
    }}
    .sec-sub {{
        font-size: 13px;
        color: #64748B;
        margin: 0 0 16px 20px;
    }}

    /* Filter Selectboxes */
    div[data-testid="stSelectbox"] {{
        background: #FFFFFF;
        padding: 12px 14px 10px 14px;
        border-radius: 14px;
        border: 1px solid #CBD5E1;
        box-shadow: 0 2px 8px rgba(15, 23, 42, 0.04);
    }}
    div[data-testid="stSelectbox"] label {{
        font-size: 11px !important;
        font-weight: 800 !important;
        color: {theme["text"]} !important;
        text-transform: uppercase;
        letter-spacing: 0.7px;
    }}

    /* KPI Cards */
    .kpi-card {{
        background: #FFFFFF;
        border-radius: 18px;
        padding: 20px 22px;
        border: 1px solid #E2E8F0;
        box-shadow: 0 6px 20px -6px rgba(15, 23, 42, 0.08);
        transition: all 0.22s cubic-bezier(0.2, 0.8, 0.2, 1);
        position: relative;
        overflow: hidden;
        height: 100%;
    }}
    .kpi-card:hover {{
        transform: translateY(-4px);
        box-shadow: 0 16px 32px -10px rgba(30, 58, 138, 0.16);
    }}
    .kpi-bar {{
        position: absolute;
        top: 0; left: 0; right: 0;
        height: 5px;
    }}
    .kpi-row {{
        display: flex;
        justify-content: space-between;
        align-items: flex-start;
        margin-bottom: 12px;
    }}
    .kpi-label {{
        font-size: 12px;
        font-weight: 700;
        color: #475569;
        text-transform: uppercase;
        letter-spacing: 0.6px;
        margin-top: 4px;
    }}
    .kpi-icon {{
        width: 44px;
        height: 44px;
        border-radius: 12px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        color: white;
        box-shadow: 0 6px 14px -4px rgba(15, 23, 42, 0.25);
    }}
    .kpi-val {{
        font-size: 31px;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.1;
        letter-spacing: -0.6px;
        margin-bottom: 6px;
    }}
    .kpi-foot {{
        display: inline-block;
        font-size: 11px;
        font-weight: 700;
        padding: 3px 9px;
        border-radius: 999px;
    }}

    .bar-blue   {{ background: linear-gradient(90deg, #2563EB, #60A5FA); }}
    .bar-green  {{ background: linear-gradient(90deg, #059669, #34D399); }}
    .bar-rose   {{ background: linear-gradient(90deg, #E11D48, #FB7185); }}
    .bar-violet {{ background: linear-gradient(90deg, #7C3AED, #A78BFA); }}
    .bar-amber  {{ background: linear-gradient(90deg, #D97706, #FBBF24); }}

    .icon-blue   {{ background: linear-gradient(135deg, #2563EB, #4F46E5); }}
    .icon-green  {{ background: linear-gradient(135deg, #059669, #10B981); }}
    .icon-rose   {{ background: linear-gradient(135deg, #E11D48, #F43F5E); }}
    .icon-violet {{ background: linear-gradient(135deg, #7C3AED, #9333EA); }}
    .icon-amber  {{ background: linear-gradient(135deg, #D97706, #F59E0B); }}

    .foot-blue   {{ background: #EFF6FF; color: #1D4ED8; }}
    .foot-green  {{ background: #ECFDF5; color: #047857; }}
    .foot-rose   {{ background: #FFF1F2; color: #BE123C; }}
    .foot-violet {{ background: #F5F3FF; color: #6D28D9; }}
    .foot-amber  {{ background: #FFFBEB; color: #B45309; }}

    div[data-testid="stPlotlyChart"] {{
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 18px;
        padding: 14px 16px;
        box-shadow: 0 8px 24px -10px rgba(15, 23, 42, 0.08);
        margin-bottom: 18px;
    }}

    div[data-testid="stExpander"] {{
        background: #FFFFFF;
        border: 1px solid #CBD5E1;
        border-radius: 14px;
        box-shadow: 0 4px 14px -4px rgba(15, 23, 42, 0.05);
    }}

    .portal-footer {{
        text-align: center;
        color: #64748B;
        font-size: 12px;
        font-weight: 600;
        padding: 20px;
        margin-top: 28px;
        background: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 14px;
    }}
</style>
""", unsafe_allow_html=True)


# =========================================================
# UI & CHART HELPER FUNCTIONS
# =========================================================
def img_to_base64(filename):
    """Loads an icon from assets/ or nested assets/assets/ safely."""
    for path in [os.path.join("assets", filename), os.path.join("assets", "assets", filename)]:
        if os.path.exists(path):
            with open(path, "rb") as f:
                return base64.b64encode(f.read()).decode()
    return None


def state_icon_html(filename, fallback_emoji):
    b64 = img_to_base64(filename)
    if b64:
        return f'<img src="data:image/png;base64,{b64}" width="26" height="26" style="object-fit:contain; flex-shrink:0;">'
    return f'<span style="font-size:18px; line-height:1;">{fallback_emoji}</span>'


def render_section(title, subtitle):
    st.markdown(f"""
    <div class="sec-head">
        <div class="sec-dot"></div>
        <div class="sec-title">{title}</div>
    </div>
    <div class="sec-sub">{subtitle}</div>
    """, unsafe_allow_html=True)


def render_kpi(label, value, badge_text, icon, theme_name="blue"):
    st.markdown(f"""
    <div class="kpi-card">
        <div class="kpi-bar bar-{theme_name}"></div>
        <div class="kpi-row">
            <span class="kpi-label">{label}</span>
            <div class="kpi-icon icon-{theme_name}">{icon}</div>
        </div>
        <div class="kpi-val">{value}</div>
        <span class="kpi-foot foot-{theme_name}">{badge_text}</span>
    </div>
    """, unsafe_allow_html=True)


def style_fig(fig, height=390):
    fig.update_layout(
        template=PLOTLY_TEMPLATE,
        height=height,
        font=dict(family="Plus Jakarta Sans, sans-serif", color="#334155"),
        title_font=dict(size=15, color="#0F172A"),
        margin=dict(l=16, r=16, t=54, b=24),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
    )
    return fig


def render_chart_explorer(df, key_prefix, cat_col, val_col, group_col=None, second_val_col=None, time_col=None, color_map=None):
    """Renders a dropdown to display any of the 14 Plotly Express chart types."""
    st.markdown("<br>", unsafe_allow_html=True)
    render_section(
        "Explore More Charts",
        "Choose any chart type from the dropdown below to visualize the currently filtered data."
    )

    if df is None or df.empty:
        st.info("No data available to plot with the current filters.")
        return

    chart_choice = st.selectbox(
        "📈 Select Chart Type",
        ALL_CHART_TYPES,
        key=f"{key_prefix}_chart_explorer"
    )

    valid_cat = cat_col if cat_col in df.columns else None
    valid_val = val_col if val_col in df.columns else None
    valid_group = group_col if (group_col and group_col in df.columns) else None
    valid_val2 = second_val_col if (second_val_col and second_val_col in df.columns) else None
    valid_time = time_col if (time_col and time_col in df.columns) else None

    if not valid_cat or not valid_val:
        st.warning("Required columns for this chart are not present in the dataset.")
        return

    agg_df = df.groupby(valid_cat, as_index=False)[valid_val].sum().sort_values(valid_val, ascending=False)
    top_df = agg_df.head(15)
    fig = None
    title = f"{chart_choice}: {valid_val.replace('_', ' ')} by {valid_cat.replace('_', ' ')}"

    if chart_choice == "Bar Chart":
        fig = px.bar(
            top_df, x=valid_cat, y=valid_val, color=valid_cat,
            title=title, color_discrete_map=color_map or {},
            color_discrete_sequence=MULTI_PALETTE, text_auto=".2s"
        )
        fig.update_layout(showlegend=False, xaxis_tickangle=-35)

    elif chart_choice == "Horizontal Bar Chart":
        h_df = top_df.sort_values(valid_val, ascending=True)
        fig = px.bar(
            h_df, x=valid_val, y=valid_cat, orientation="h", color=valid_cat,
            title=title, color_discrete_map=color_map or {},
            color_discrete_sequence=MULTI_PALETTE, text_auto=".2s"
        )
        fig.update_layout(showlegend=False, yaxis_title="")

    elif chart_choice == "Pie Chart":
        fig = px.pie(
            top_df.head(10), names=valid_cat, values=valid_val,
            title=title, color=valid_cat, color_discrete_map=color_map or {},
            color_discrete_sequence=MULTI_PALETTE
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")

    elif chart_choice == "Donut Chart":
        fig = px.pie(
            top_df.head(10), names=valid_cat, values=valid_val, hole=0.55,
            title=title, color=valid_cat, color_discrete_map=color_map or {},
            color_discrete_sequence=MULTI_PALETTE
        )
        fig.update_traces(textposition="inside", textinfo="percent+label")

    elif chart_choice == "Line Chart":
        if valid_time:
            grp_cols = [valid_time, valid_group] if valid_group else [valid_time]
            line_df = df.groupby(grp_cols, as_index=False)[valid_val].sum().sort_values(valid_time)
            fig = px.line(
                line_df, x=valid_time, y=valid_val, color=valid_group, markers=True,
                title=f"Line Chart: {valid_val.replace('_', ' ')} Over {valid_time}",
                color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
            )
        else:
            fig = px.line(
                top_df, x=valid_cat, y=valid_val, markers=True,
                title=title, color_discrete_sequence=MULTI_PALETTE
            )

    elif chart_choice == "Area Chart":
        if valid_time:
            grp_cols = [valid_time, valid_group] if valid_group else [valid_time]
            area_df = df.groupby(grp_cols, as_index=False)[valid_val].sum().sort_values(valid_time)
            fig = px.area(
                area_df, x=valid_time, y=valid_val, color=valid_group,
                title=f"Area Chart: {valid_val.replace('_', ' ')} Over {valid_time}",
                color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
            )
        else:
            fig = px.area(
                top_df, x=valid_cat, y=valid_val,
                title=title, color_discrete_sequence=MULTI_PALETTE
            )

    elif chart_choice == "Grouped Bar Chart":
        if valid_group and valid_group != valid_cat:
            g_df = df.groupby([valid_cat, valid_group], as_index=False)[valid_val].sum()
            fig = px.bar(
                g_df, x=valid_cat, y=valid_val, color=valid_group, barmode="group",
                title=f"Grouped Bar Chart: {valid_val.replace('_', ' ')} by {valid_cat} & {valid_group}",
                color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
            )
            fig.update_layout(xaxis_tickangle=-35)
        else:
            fig = px.bar(top_df, x=valid_cat, y=valid_val, title=title, color_discrete_sequence=MULTI_PALETTE)

    elif chart_choice == "Stacked Bar Chart":
        if valid_group and valid_group != valid_cat:
            s_df = df.groupby([valid_cat, valid_group], as_index=False)[valid_val].sum()
            fig = px.bar(
                s_df, x=valid_cat, y=valid_val, color=valid_group, barmode="stack",
                title=f"Stacked Bar Chart: {valid_val.replace('_', ' ')} by {valid_cat} & {valid_group}",
                color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
            )
            fig.update_layout(xaxis_tickangle=-35)
        else:
            fig = px.bar(top_df, x=valid_cat, y=valid_val, title=title, color_discrete_sequence=MULTI_PALETTE)

    elif chart_choice == "Scatter Plot":
        y_scatter = valid_val2 if valid_val2 else valid_val
        x_scatter = valid_val if valid_val2 else valid_cat
        fig = px.scatter(
            df, x=x_scatter, y=y_scatter, color=valid_group or valid_cat,
            title=f"Scatter Plot: {x_scatter.replace('_', ' ')} vs {y_scatter.replace('_', ' ')}",
            color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE,
            hover_data=[valid_cat]
        )

    elif chart_choice == "Histogram":
        fig = px.histogram(
            df, x=valid_val, color=valid_group, nbins=25,
            title=f"Histogram: Distribution of {valid_val.replace('_', ' ')}",
            color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
        )

    elif chart_choice == "Heatmap":
        if valid_group and valid_group != valid_cat:
            piv = df.pivot_table(index=valid_cat, columns=valid_group, values=valid_val, aggfunc="sum", fill_value=0).head(15)
            fig = px.imshow(
                piv, text_auto=".2s", aspect="auto",
                title=f"Heatmap: {valid_val.replace('_', ' ')} ({valid_cat} vs {valid_group})",
                color_continuous_scale="Blues"
            )
        else:
            piv = df.groupby(valid_cat)[valid_val].sum().to_frame().head(15)
            fig = px.imshow(piv, text_auto=".2s", aspect="auto", title=title, color_continuous_scale="Blues")

    elif chart_choice == "Treemap":
        path_cols = [valid_group, valid_cat] if (valid_group and valid_group != valid_cat) else [valid_cat]
        t_df = df.groupby(path_cols, as_index=False)[valid_val].sum()
        fig = px.treemap(
            t_df, path=path_cols, values=valid_val,
            title=f"Treemap: {valid_val.replace('_', ' ')} Hierarchy",
            color=valid_val, color_continuous_scale="Viridis"
        )

    elif chart_choice == "Box Plot":
        fig = px.box(
            df, x=valid_group or valid_cat, y=valid_val, color=valid_group or valid_cat,
            title=f"Box Plot: {valid_val.replace('_', ' ')} Spread",
            color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
        )
        fig.update_layout(showlegend=False, xaxis_tickangle=-35)

    elif chart_choice == "Funnel Chart":
        f_df = top_df.head(10)
        fig = px.funnel(
            f_df, x=valid_val, y=valid_cat, color=valid_cat,
            title=f"Funnel Chart: Top {valid_cat.replace('_', ' ')} by {valid_val.replace('_', ' ')}",
            color_discrete_map=color_map or {}, color_discrete_sequence=MULTI_PALETTE
        )
        fig.update_layout(showlegend=False)

    if fig is not None:
        st.plotly_chart(style_fig(fig, 440), use_container_width=True)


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
# SIDEBAR NAVIGATION (CLICKABLE COLOR-CHANGING PILLS)
# =========================================================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-brand">
        <div class="sidebar-brand-icon">🏛️</div>
        <div>
            <div class="sidebar-brand-title">Civic Analytics</div>
            <div class="sidebar-brand-sub">Open Data Portal</div>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("##### EXPLORE DOMAIN")
    for nav_label in DOMAIN_THEMES.keys():
        is_active = (st.session_state.domain == nav_label)
        if st.button(
            nav_label,
            key=f"nav_{nav_label}",
            type="primary" if is_active else "secondary",
            use_container_width=True
        ):
            st.session_state.domain = nav_label
            st.rerun()

    st.markdown("---")
    st.markdown("##### COVERED STATES")
    ap_icon = state_icon_html("andhra_pradesh.png", "🔵")
    ts_icon = state_icon_html("telangana.png", "🟣")
    ka_icon = state_icon_html("karnataka.png", "🟢")

    st.markdown(f"""
    <div class="sidebar-states-box" style="display:flex; flex-direction:column; gap:10px;">
        <div style="display:flex; align-items:center; gap:10px;">
            {ap_icon}
            <b>Andhra Pradesh</b>
        </div>
        <div style="display:flex; align-items:center; gap:10px;">
            {ts_icon}
            <b>Telangana</b>
        </div>
        <div style="display:flex; align-items:center; gap:10px;">
            {ka_icon}
            <b>Karnataka</b>
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("""
    <div class="sidebar-tip">
        💡 <b>Quick Tip:</b> Use the filter cards on each page to slice metrics by <b>State</b>, <b>District</b>, and <b>Year</b>.
    </div>
    """, unsafe_allow_html=True)

domain = st.session_state.domain


# =========================================================
# HERO PORTAL HEADER
# =========================================================
st.markdown("""
<div class="hero-banner">
    <div class="hero-badge">🇮🇳 Tri-State Public Accountability Observatory</div>
    <h1 class="hero-title">Civic Open Data Dashboard</h1>
    <p class="hero-sub">
        Interactive intelligence portal synthesizing verified public records across Agriculture,
        Public Safety, and Education for Andhra Pradesh, Telangana, and Karnataka.
    </p>
    <div class="hero-pills">
        <span class="hero-pill">🌾 Agriculture Analytics</span>
        <span class="hero-pill">🚨 Crime & Resolution Tracking</span>
        <span class="hero-pill">🎓 Education Infrastructure</span>
        <span class="hero-pill">📊 14 Interactive Chart Types</span>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================================================
# DOMAIN: OVERVIEW
# =========================================================
if domain == "🏠 Overview":
    render_section(
        "Cross-Domain Snapshot",
        "Aggregated record footprint across all three public datasets."
    )

    total_records = len(agriculture) + len(crime) + len(education)

    k1, k2, k3, k4 = st.columns(4)
    with k1:
        render_kpi("Total Records", f"{total_records:,}", "3 Public Datasets", "📑", "blue")
    with k2:
        render_kpi("Agriculture", f"{len(agriculture):,}", "Crop & Farm Data", "🌾", "green")
    with k3:
        render_kpi("Crime Reports", f"{len(crime):,}", "Case & Safety Logs", "🚨", "rose")
    with k4:
        render_kpi("Education", f"{len(education):,}", "Schools & Students", "🎓", "violet")

    st.markdown("<br>", unsafe_allow_html=True)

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

    if not state_df.empty:
        c1, c2 = st.columns([1.3, 1])
        with c1:
            fig_bar = px.bar(
                state_df, x="State", y="Count", color="Domain", barmode="group",
                title="📊 Records by State & Domain",
                color_discrete_map=DOMAIN_COLORS, text_auto=True
            )
            fig_bar.update_layout(
                legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                xaxis_title="", yaxis_title="Records"
            )
            st.plotly_chart(style_fig(fig_bar, 385), use_container_width=True)

        with c2:
            tot_by_domain = state_df.groupby("Domain")["Count"].sum().reset_index()
            fig_pie = px.pie(
                tot_by_domain, names="Domain", values="Count", hole=0.55,
                title="🍩 Share by Domain",
                color="Domain", color_discrete_map=DOMAIN_COLORS
            )
            fig_pie.update_traces(textposition="inside", textinfo="percent+label")
            fig_pie.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig_pie, 385), use_container_width=True)

        c3, c4 = st.columns([1.3, 1])
        tot_by_state = state_df.groupby("State")["Count"].sum().reset_index().sort_values("Count", ascending=True)
        with c3:
            fig_state_bar = px.bar(
                tot_by_state, x="Count", y="State", orientation="h",
                title="📈 Total Records per State",
                color="State", color_discrete_map=STATE_COLORS, text_auto=True
            )
            fig_state_bar.update_layout(showlegend=False, xaxis_title="Total Records", yaxis_title="")
            st.plotly_chart(style_fig(fig_state_bar, 350), use_container_width=True)

        with c4:
            fig_state_pie = px.pie(
                tot_by_state, names="State", values="Count", hole=0.55,
                title="🥧 State Share of Total Dataset",
                color="State", color_discrete_map=STATE_COLORS
            )
            fig_state_pie.update_traces(textposition="inside", textinfo="percent+label")
            fig_state_pie.update_layout(showlegend=False)
            st.plotly_chart(style_fig(fig_state_pie, 350), use_container_width=True)

        render_chart_explorer(
            state_df, "overview",
            cat_col="State", val_col="Count", group_col="Domain",
            color_map=DOMAIN_COLORS
        )


# =========================================================
# DOMAIN: AGRICULTURE
# =========================================================
elif domain == "🌾 Agriculture":
    render_section(
        "Agricultural Production & Cultivation",
        "Filter crop yields, acreage, and farmer counts across districts and years."
    )

    if agriculture.empty:
        st.warning("⚠️ Agriculture dataset not found at `Data/Agriculture_Cleaned.xlsx`.")
    else:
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

        prod_val = filtered_agri["Production_Tonnes"].sum() if "Production_Tonnes" in filtered_agri.columns else 0
        area_val = filtered_agri["Area_Cultivated_Hectares"].sum() if "Area_Cultivated_Hectares" in filtered_agri.columns else 0
        farmers_val = filtered_agri["Farmers_Count"].sum() if "Farmers_Count" in filtered_agri.columns else 0

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            render_kpi("Data Records", f"{len(filtered_agri):,}", "Filtered Entries", "📋", "blue")
        with k2:
            render_kpi("Production (T)", f"{prod_val:,.0f}", "Total Tonnes", "🌾", "green")
        with k3:
            render_kpi("Cultivated Area", f"{area_val:,.0f}", "Hectares Farmed", "🚜", "amber")
        with k4:
            render_kpi("Farmers Count", f"{farmers_val:,.0f}", "Registered Farmers", "👨‍🌾", "violet")

        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2 = st.columns([1.25, 1])
        with c1:
            if "District" in filtered_agri.columns and "Production_Tonnes" in filtered_agri.columns:
                dist_prod = (
                    filtered_agri.groupby("District")["Production_Tonnes"].sum()
                    .reset_index().sort_values("Production_Tonnes", ascending=False).head(12)
                )
                fig_prod = px.bar(
                    dist_prod, x="District", y="Production_Tonnes",
                    title="📊 Top Districts by Production (Tonnes)",
                    color="Production_Tonnes", color_continuous_scale="Tealgrn"
                )
                fig_prod.update_layout(xaxis_tickangle=-40, coloraxis_showscale=False, xaxis_title="", yaxis_title="Tonnes")
                st.plotly_chart(style_fig(fig_prod, 395), use_container_width=True)

        with c2:
            if "Crop" in filtered_agri.columns and "Production_Tonnes" in filtered_agri.columns:
                crop_df = (
                    filtered_agri.groupby("Crop")["Production_Tonnes"].sum()
                    .reset_index().sort_values("Production_Tonnes", ascending=False).head(8)
                )
                fig_crop = px.pie(
                    crop_df, names="Crop", values="Production_Tonnes", hole=0.5,
                    title="🍩 Production Share by Crop",
                    color_discrete_sequence=MULTI_PALETTE
                )
                fig_crop.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_crop, 395), use_container_width=True)

        c3, c4 = st.columns([1.25, 1])
        with c3:
            if "State" in filtered_agri.columns and "Production_Tonnes" in filtered_agri.columns:
                st_prod = filtered_agri.groupby("State")["Production_Tonnes"].sum().reset_index()
                fig_st_prod = px.bar(
                    st_prod, x="State", y="Production_Tonnes",
                    title="📈 Total Production by State",
                    color="State", color_discrete_map=STATE_COLORS, text_auto=".2s"
                )
                fig_st_prod.update_layout(showlegend=False, xaxis_title="", yaxis_title="Production (Tonnes)")
                st.plotly_chart(style_fig(fig_st_prod, 360), use_container_width=True)

        with c4:
            if "State" in filtered_agri.columns and "Area_Cultivated_Hectares" in filtered_agri.columns:
                st_area = filtered_agri.groupby("State")["Area_Cultivated_Hectares"].sum().reset_index()
                fig_area_pie = px.pie(
                    st_area, names="State", values="Area_Cultivated_Hectares", hole=0.5,
                    title="🥧 Cultivated Area Share by State",
                    color="State", color_discrete_map=STATE_COLORS
                )
                fig_area_pie.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_area_pie, 360), use_container_width=True)

        render_chart_explorer(
            filtered_agri, "agri",
            cat_col="District", val_col="Production_Tonnes",
            group_col="State", second_val_col="Area_Cultivated_Hectares",
            time_col="Year", color_map=STATE_COLORS
        )

        with st.expander(f"📋 View Filtered Agriculture Data ({len(filtered_agri):,} rows)", expanded=False):
            st.dataframe(filtered_agri, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Download Filtered CSV",
                filtered_agri.to_csv(index=False),
                "Agriculture_Filtered.csv",
                "text/csv"
            )


# =========================================================
# DOMAIN: CRIME
# =========================================================
elif domain == "🚨 Crime":
    render_section(
        "Public Safety & Crime Statistics",
        "Analyze reported cases, resolution rates, arrests, and crime categories."
    )

    if crime.empty:
        st.warning("⚠️ Crime dataset not found at `Data/Crime_Cleaned.xlsx`.")
    else:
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

        reported_val = filtered_crime["Cases_Reported"].sum() if "Cases_Reported" in filtered_crime.columns else 0
        solved_val = filtered_crime["Cases_Solved"].sum() if "Cases_Solved" in filtered_crime.columns else 0
        arrests_val = filtered_crime["Arrests"].sum() if "Arrests" in filtered_crime.columns else 0
        solve_rate = (solved_val / reported_val * 100) if reported_val > 0 else 0

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            render_kpi("Total Records", f"{len(filtered_crime):,}", "Filtered Case Logs", "📋", "blue")
        with k2:
            render_kpi("Cases Reported", f"{reported_val:,.0f}", "Total Incidents", "🚨", "rose")
        with k3:
            render_kpi("Cases Solved", f"{solved_val:,.0f}", f"{solve_rate:.1f}% Solved", "✅", "green")
        with k4:
            render_kpi("Total Arrests", f"{arrests_val:,.0f}", "Arrests Recorded", "👮", "amber")

        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2 = st.columns([1.25, 1])
        with c1:
            if "District" in filtered_crime.columns and "Cases_Reported" in filtered_crime.columns:
                dist_crime = (
                    filtered_crime.groupby("District")["Cases_Reported"].sum()
                    .reset_index().sort_values("Cases_Reported", ascending=True).tail(12)
                )
                fig_crime = px.bar(
                    dist_crime, x="Cases_Reported", y="District", orientation="h",
                    title="📊 Districts by Reported Cases",
                    color="Cases_Reported", color_continuous_scale="Reds"
                )
                fig_crime.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Cases Reported")
                st.plotly_chart(style_fig(fig_crime, 405), use_container_width=True)

        with c2:
            if "Crime_Type" in filtered_crime.columns and "Cases_Reported" in filtered_crime.columns:
                type_crime = (
                    filtered_crime.groupby("Crime_Type")["Cases_Reported"].sum()
                    .reset_index().sort_values("Cases_Reported", ascending=False)
                )
                fig_type = px.pie(
                    type_crime, names="Crime_Type", values="Cases_Reported", hole=0.5,
                    title="🍩 Share by Crime Type",
                    color_discrete_sequence=MULTI_PALETTE
                )
                fig_type.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_type, 405), use_container_width=True)

        c3, c4 = st.columns([1.25, 1])
        with c3:
            if all(col in filtered_crime.columns for col in ["State", "Cases_Reported", "Cases_Solved"]):
                comp_df = filtered_crime.groupby("State")[["Cases_Reported", "Cases_Solved"]].sum().reset_index()
                comp_melt = comp_df.melt(id_vars="State", var_name="Status", value_name="Cases")
                fig_comp = px.bar(
                    comp_melt, x="State", y="Cases", color="Status", barmode="group",
                    title="⚖️ Cases Reported vs. Solved by State",
                    color_discrete_map={"Cases_Reported": "#F43F5E", "Cases_Solved": "#10B981"},
                    text_auto=".2s"
                )
                fig_comp.update_layout(
                    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
                    xaxis_title="", yaxis_title="Cases"
                )
                st.plotly_chart(style_fig(fig_comp, 360), use_container_width=True)

        with c4:
            if "State" in filtered_crime.columns and "Cases_Reported" in filtered_crime.columns:
                st_crime = filtered_crime.groupby("State")["Cases_Reported"].sum().reset_index()
                fig_st_crime_pie = px.pie(
                    st_crime, names="State", values="Cases_Reported", hole=0.5,
                    title="🥧 Reported Cases Share by State",
                    color="State", color_discrete_map=STATE_COLORS
                )
                fig_st_crime_pie.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_st_crime_pie, 360), use_container_width=True)

        render_chart_explorer(
            filtered_crime, "crime",
            cat_col="District", val_col="Cases_Reported",
            group_col="State", second_val_col="Cases_Solved",
            time_col="Year", color_map=STATE_COLORS
        )

        with st.expander(f"📋 View Filtered Crime Data ({len(filtered_crime):,} rows)", expanded=False):
            st.dataframe(filtered_crime, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Download Filtered CSV",
                filtered_crime.to_csv(index=False),
                "Crime_Filtered.csv",
                "text/csv"
            )


# =========================================================
# DOMAIN: EDUCATION
# =========================================================
elif domain == "🎓 Education":
    render_section(
        "Educational Infrastructure & Enrollment",
        "Explore school counts, student enrollment, teachers, and gender distribution."
    )

    if education.empty:
        st.warning("⚠️ Education dataset not found at `Data/Education_Cleaned.xlsx`.")
    else:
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

        schools_val = filtered_edu["Schools_Count"].sum() if "Schools_Count" in filtered_edu.columns else 0
        students_val = filtered_edu["Students_Count"].sum() if "Students_Count" in filtered_edu.columns else 0
        teachers_val = filtered_edu["Teachers_Count"].sum() if "Teachers_Count" in filtered_edu.columns else 0
        ptr_val = (students_val / teachers_val) if teachers_val > 0 else 0

        k1, k2, k3, k4 = st.columns(4)
        with k1:
            render_kpi("Total Schools", f"{schools_val:,.0f}", "Institutions", "🏫", "blue")
        with k2:
            render_kpi("Students Enrolled", f"{students_val:,.0f}", "Total Headcount", "🎒", "violet")
        with k3:
            render_kpi("Total Teachers", f"{teachers_val:,.0f}", "Active Faculty", "👩‍🏫", "green")
        with k4:
            render_kpi("Student-Teacher", f"{ptr_val:.1f} : 1", "Average PTR", "📐", "amber")

        st.markdown("<br>", unsafe_allow_html=True)

        c1, c2 = st.columns([1.25, 1])
        with c1:
            if "District" in filtered_edu.columns and "Students_Count" in filtered_edu.columns:
                dist_students = (
                    filtered_edu.groupby("District")["Students_Count"].sum()
                    .reset_index().sort_values("Students_Count", ascending=True).tail(12)
                )
                fig_stud = px.bar(
                    dist_students, x="Students_Count", y="District", orientation="h",
                    title="📊 Student Enrollment by District",
                    color="Students_Count", color_continuous_scale="Purp"
                )
                fig_stud.update_layout(coloraxis_showscale=False, yaxis_title="", xaxis_title="Students")
                st.plotly_chart(style_fig(fig_stud, 405), use_container_width=True)

        with c2:
            if "Male_Students" in filtered_edu.columns and "Female_Students" in filtered_edu.columns:
                gender_df = pd.DataFrame({
                    "Gender": ["Male", "Female"],
                    "Count": [filtered_edu["Male_Students"].sum(), filtered_edu["Female_Students"].sum()]
                })
                fig_gender = px.pie(
                    gender_df, names="Gender", values="Count", hole=0.55,
                    title="⚖️ Student Gender Distribution",
                    color="Gender", color_discrete_map={"Male": "#2563EB", "Female": "#EC4899"}
                )
                fig_gender.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_gender, 405), use_container_width=True)

        c3, c4 = st.columns([1.25, 1])
        with c3:
            if "State" in filtered_edu.columns and "Schools_Count" in filtered_edu.columns:
                st_schools = filtered_edu.groupby("State")["Schools_Count"].sum().reset_index()
                fig_schools = px.bar(
                    st_schools, x="State", y="Schools_Count",
                    title="🏫 Total Schools by State",
                    color="State", color_discrete_map=STATE_COLORS, text_auto=".2s"
                )
                fig_schools.update_layout(showlegend=False, xaxis_title="", yaxis_title="Schools")
                st.plotly_chart(style_fig(fig_schools, 360), use_container_width=True)

        with c4:
            if "State" in filtered_edu.columns and "Students_Count" in filtered_edu.columns:
                st_enroll = filtered_edu.groupby("State")["Students_Count"].sum().reset_index()
                fig_enroll_pie = px.pie(
                    st_enroll, names="State", values="Students_Count", hole=0.55,
                    title="🥧 Enrollment Share by State",
                    color="State", color_discrete_map=STATE_COLORS
                )
                fig_enroll_pie.update_traces(textposition="inside", textinfo="percent+label")
                st.plotly_chart(style_fig(fig_enroll_pie, 360), use_container_width=True)

        render_chart_explorer(
            filtered_edu, "edu",
            cat_col="District", val_col="Students_Count",
            group_col="State", second_val_col="Teachers_Count",
            time_col="Year", color_map=STATE_COLORS
        )

        with st.expander(f"📋 View Filtered Education Data ({len(filtered_edu):,} rows)", expanded=False):
            st.dataframe(filtered_edu, use_container_width=True, hide_index=True)
            st.download_button(
                "⬇️ Download Filtered CSV",
                filtered_edu.to_csv(index=False),
                "Education_Filtered.csv",
                "text/csv"
            )


# =========================================================
# FOOTER
# =========================================================
st.markdown("""
<div class="portal-footer">
    🏛️ <b>Civic Open Data Dashboard</b> &nbsp;•&nbsp; Andhra Pradesh, Telangana & Karnataka &nbsp;•&nbsp; Built with Streamlit & Plotly
</div>
""", unsafe_allow_html=True)
