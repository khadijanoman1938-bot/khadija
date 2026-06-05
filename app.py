import streamlit as st
import pandas as pd
import datetime
from filters import load_and_clean_data, get_filter_options, apply_filters
import charts

# -------------------------------------------------------------
# 1. PAGE CONFIG & CUSTOM AESTHETICS (CSS)
# -------------------------------------------------------------
st.set_page_config(
    page_title="Strategic Voting Machine Analytics",
    page_icon="🗳️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Premium modern theme custom styles (glassmorphism details, typography, gradients)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;600;700&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', sans-serif;
    }
    
    /* Title Gradient styling */
    .dashboard-title {
        background: linear-gradient(135deg, #1A365D 0%, #2B6CB0 50%, #319795 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 2.8rem;
        font-weight: 800;
        margin-bottom: 0.2rem;
        padding-top: 0.5rem;
    }
    .dashboard-subtitle {
        color: #4A5568;
        font-size: 1.1rem;
        margin-bottom: 1.8rem;
        font-weight: 400;
    }
    
    /* KPI Metric Cards styling */
    .kpi-container {
        background: rgba(255, 255, 255, 0.85);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(226, 232, 240, 0.8);
        border-radius: 12px;
        padding: 1.25rem;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -1px rgba(0, 0, 0, 0.03);
        transition: transform 0.2s, box-shadow 0.2s;
        text-align: center;
        margin-bottom: 1rem;
    }
    .kpi-container:hover {
        transform: translateY(-2px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.05), 0 4px 6px -2px rgba(0, 0, 0, 0.02);
    }
    .kpi-value {
        font-size: 2.2rem;
        font-weight: 700;
        color: #1A365D;
        margin: 0.2rem 0;
    }
    .kpi-label {
        font-size: 0.85rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        color: #718096;
    }
    .kpi-icon {
        font-size: 1.6rem;
        margin-bottom: 0.4rem;
    }
    
    /* Custom divider line */
    .fancy-divider {
        height: 4px;
        background: linear-gradient(90deg, #1A365D, #2B6CB0, #319795, #2F855A);
        border-radius: 2px;
        margin: 1.5rem 0;
    }
    
    /* Footer styles */
    .footer {
        text-align: center;
        color: #718096;
        font-size: 0.85rem;
        margin-top: 3rem;
        padding: 1.5rem 0;
        border-top: 1px solid #E2E8F0;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------------------
# 2. DATA LOAD (WITH CACHING)
# -------------------------------------------------------------
@st.cache_data
def get_dataset():
    # Filepath relative to this file
    return load_and_clean_data("data/Vote Ai.csv")

try:
    df_raw = get_dataset()
    filter_opts = get_filter_options(df_raw)
except Exception as e:
    st.error(f"Error loading dataset: {e}")
    st.info("Please make sure that 'dashboard_project/data/Vote Ai.csv' is present.")
    st.stop()

# -------------------------------------------------------------
# 3. FILTER STATE INITIALIZATION & RESET LOGIC
# -------------------------------------------------------------
# We define keys in session state for our filter widgets
def init_filter_states():
    if 'date_range' not in st.session_state:
        st.session_state['date_range'] = (filter_opts['min_date'], filter_opts['max_date'])
    if 'states' not in st.session_state:
        st.session_state['states'] = []
    if 'parties' not in st.session_state:
        st.session_state['parties'] = []
    if 'risk_categories' not in st.session_state:
        st.session_state['risk_categories'] = []
    if 'fraud_risk_range' not in st.session_state:
        st.session_state['fraud_risk_range'] = (filter_opts['min_fraud_score'], filter_opts['max_fraud_score'])
    if 'age_range' not in st.session_state:
        st.session_state['age_range'] = (filter_opts['min_age'], filter_opts['max_age'])
    if 'turnout_range' not in st.session_state:
        st.session_state['turnout_range'] = (filter_opts['min_turnout'], filter_opts['max_turnout'])
    if 'search_query' not in st.session_state:
        st.session_state['search_query'] = ""

init_filter_states()

def reset_filters():
    st.session_state['date_range'] = (filter_opts['min_date'], filter_opts['max_date'])
    st.session_state['states'] = []
    st.session_state['parties'] = []
    st.session_state['risk_categories'] = []
    st.session_state['fraud_risk_range'] = (filter_opts['min_fraud_score'], filter_opts['max_fraud_score'])
    st.session_state['age_range'] = (filter_opts['min_age'], filter_opts['max_age'])
    st.session_state['turnout_range'] = (filter_opts['min_turnout'], filter_opts['max_turnout'])
    st.session_state['search_query'] = ""
    st.success("Filters successfully reset!")

# -------------------------------------------------------------
# 4. SIDEBAR - CONTROLS & INTERACTIVE FILTERS
# -------------------------------------------------------------
st.sidebar.markdown("## 🗳️ Interactive Controls")
st.sidebar.markdown("Filter all charts dynamically and simultaneously.")

# Reset Button at the very top of sidebar
st.sidebar.button("🔄 Reset / Clear Filters", on_click=reset_filters, use_container_width=True)
st.sidebar.markdown("---")

# Filter widgets bound to session state
selected_states = st.sidebar.multiselect(
    "1. State Filter",
    options=filter_opts['states'],
    key='states'
)

selected_parties = st.sidebar.multiselect(
    "2. Political Parties",
    options=filter_opts['parties'],
    key='parties'
)

selected_risk_levels = st.sidebar.multiselect(
    "3. Risk Categories",
    options=filter_opts['risk_categories'],
    key='risk_categories'
)

# Date filter
selected_dates = st.sidebar.date_input(
    "4. Date Range Filter",
    value=st.session_state['date_range'],
    min_value=filter_opts['min_date'],
    max_value=filter_opts['max_date'],
    key='date_range'
)

# Double Slider: Fraud Risk Score
selected_fraud_risk = st.sidebar.slider(
    "5. Fraud Risk Score Slider",
    min_value=filter_opts['min_fraud_score'],
    max_value=filter_opts['max_fraud_score'],
    value=st.session_state['fraud_risk_range'],
    step=0.01,
    key='fraud_risk_range'
)

# Double Slider: Voter Turnout
selected_turnout = st.sidebar.slider(
    "6. Voter Turnout Range (%)",
    min_value=filter_opts['min_turnout'],
    max_value=filter_opts['max_turnout'],
    value=st.session_state['turnout_range'],
    step=0.5,
    key='turnout_range'
)

# Double Slider: Age Filter
selected_age = st.sidebar.slider(
    "7. Candidate Age Range",
    min_value=filter_opts['min_age'],
    max_value=filter_opts['max_age'],
    value=st.session_state['age_range'],
    step=1,
    key='age_range'
)

# Search Input
search_text = st.sidebar.text_input(
    "8. Search Candidate/Constituency",
    key='search_query',
    placeholder="Type to search..."
)

# -------------------------------------------------------------
# 5. DATA FILTERING PIPELINE
# -------------------------------------------------------------
# Bundle filters
filters_dict = {
    'states': selected_states,
    'parties': selected_parties,
    'risk_categories': selected_risk_levels,
    'date_range': selected_dates,
    'fraud_risk_range': selected_fraud_risk,
    'turnout_range': selected_turnout,
    'age_range': selected_age,
    'search_query': search_text
}

df_filtered = apply_filters(df_raw, filters_dict)

# -------------------------------------------------------------
# 6. HEADER SECTION
# -------------------------------------------------------------
st.markdown('<div class="dashboard-title">Strategic Voting Machine Analytics</div>', unsafe_allow_html=True)
st.markdown('<div class="dashboard-subtitle">A professional dashboard for advanced election intelligence, security anomaly detection, and voter behavior analysis.</div>', unsafe_allow_html=True)

# -------------------------------------------------------------
# 7. KPI SUMMARY CARDS
# -------------------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

total_records = len(df_filtered)
avg_turnout = df_filtered['Voter_Turnout'].mean() if total_records > 0 else 0
avg_fraud = df_filtered['Fraud_Risk_Score'].mean() if total_records > 0 else 0
active_threats = df_filtered[df_filtered['Risk_Category'].isin(['High', 'Critical'])].shape[0]

with col1:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-icon">📊</div>
        <div class="kpi-value">{total_records:,}</div>
        <div class="kpi-label">Filtered Records</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-icon">📈</div>
        <div class="kpi-value">{avg_turnout:.2f}%</div>
        <div class="kpi-label">Average Turnout</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-container">
        <div class="kpi-icon">⚠️</div>
        <div class="kpi-value">{avg_fraud:.3f}</div>
        <div class="kpi-label">Avg Fraud Risk Score</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    # Set warning background color if threats are high
    threat_color = "#C53030" if active_threats > 0 else "#2F855A"
    st.markdown(f"""
    <div class="kpi-container" style="border-top: 4px solid {threat_color};">
        <div class="kpi-icon">🛡️</div>
        <div class="kpi-value" style="color: {threat_color};">{active_threats:,}</div>
        <div class="kpi-label">High/Critical Risk Cases</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown('<div class="fancy-divider"></div>', unsafe_allow_html=True)

# -------------------------------------------------------------
# 8. MAIN VIEWPORT - TABBED LAYOUT
# -------------------------------------------------------------
tab1, tab2, tab3 = st.tabs([
    "📊 Vote Share & Candidate Insights", 
    "🛡️ Anomaly & Fraud Risk Analytics", 
    "👥 Voter Behavior & Demographics"
])

# If no data matched filters, show a warning and stop drawing plots
if total_records == 0:
    st.warning("⚠️ No records match the selected filters. Please adjust your controls in the sidebar.")
else:
    # --- TAB 1: VOTE SHARE & CANDIDATE INSIGHTS ---
    with tab1:
        st.markdown("### Election Results & Candidate Demographics")
        st.markdown("This tab displays voting distributions, candidate age distributions, trends, and campaign funding metrics.")
        
        row1_col1, row1_col2 = st.columns(2)
        with row1_col1:
            # Chart 1: Pie Chart
            fig_pie = charts.plot_pie_chart(df_filtered)
            st.pyplot(fig_pie, use_container_width=True)
            
        with row1_col2:
            # Chart 2: Histogram
            fig_hist = charts.plot_histogram(df_filtered)
            st.pyplot(fig_hist, use_container_width=True)
            
        row2_col1, row2_col2 = st.columns(2)
        with row2_col1:
            # Chart 3: Line Chart
            fig_line = charts.plot_line_chart(df_filtered)
            st.pyplot(fig_line, use_container_width=True)
            
        with row2_col2:
            # Chart 4: Bar Chart
            fig_bar = charts.plot_bar_chart(df_filtered)
            st.pyplot(fig_bar, use_container_width=True)

    # --- TAB 2: SECURITY & ANOMALY RISK ANALYTICS ---
    with tab2:
        st.markdown("### Cybersecurity & Election Security Analytics")
        st.markdown("Focuses on malicious interference detection, including bot activity correlation, fraud indices, and attack vectors.")
        
        row3_col1, row3_col2 = st.columns(2)
        with row3_col1:
            # Chart 5: Scatter Plot
            fig_scatter = charts.plot_scatter_plot(df_filtered)
            st.pyplot(fig_scatter, use_container_width=True)
            
        with row3_col2:
            # Chart 6: Box Plot
            fig_box = charts.plot_box_plot(df_filtered)
            st.pyplot(fig_box, use_container_width=True)
            
        row4_col1, row4_col2 = st.columns(2)
        with row4_col1:
            # Chart 7: Heatmap
            fig_heat = charts.plot_heatmap(df_filtered)
            st.pyplot(fig_heat, use_container_width=True)
            
        with row4_col2:
            # Chart 9: Count Plot (Attack Types)
            fig_count = charts.plot_count_plot(df_filtered)
            st.pyplot(fig_count, use_container_width=True)

    # --- TAB 3: VOTER BEHAVIOR & DEMOGRAPHICS ---
    with tab3:
        st.markdown("### Voter Behavior & Candidate Sentiment Distributions")
        st.markdown("Displays cumulative voter turnout behavior and candidate popularity distributions split by win/loss status.")
        
        row5_col1, row5_col2 = st.columns(2)
        with row5_col1:
            # Chart 8: Area Chart
            fig_area = charts.plot_area_chart(df_filtered)
            st.pyplot(fig_area, use_container_width=True)
            
        with row5_col2:
            # Chart 10: Violin Plot
            fig_violin = charts.plot_violin_plot(df_filtered)
            st.pyplot(fig_violin, use_container_width=True)

# -------------------------------------------------------------
# 9. FOOTER
# -------------------------------------------------------------
st.markdown("""
<div class="footer">
    <strong>Strategic Voting Machine Dashboard</strong> • Course Project for <em>Exploratory Data Analysis</em><br>
    Instructor: <strong>Ali Hassan Sherazi</strong> • Submission Date: <strong>05-June-2026</strong>
</div>
""", unsafe_allow_html=True)
