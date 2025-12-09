import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from wordcloud import WordCloud
import matplotlib.pyplot as plt

# -----------------------------------------------------------------------------
# Configuration & Styling
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="Fast Delivery Analytics",
    page_icon="🚚",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for High Contrast & Clean UI
st.markdown("""
<style>
    /* Global Variables - Color System (Dark Mode Premium) */
    :root {
        --background-primary: #0f172a;  /* Deep Slate */
        --background-secondary: #1e293b; /* Lighter Slate for Cards */
        --background-sidebar: #020617;   /* Almost Black */
        
        --primary-color: #3b82f6;       /* Bright Blue */
        --secondary-color: #2dd4bf;     /* Teal */
        --accent-yellow: #facc15;
        --accent-coral: #fb7185;
        
        --rating-green: #4ade80;
        --rating-yellow: #facc15;
        --rating-red: #f87171;
        
        /* High Contrast Text */
        --text-primary: #f8fafc;   /* White */
        --text-secondary: #cbd5e1; /* Light Gray */
        --text-light: #ffffff;
        
        --border-color: #334155;
        --shadow-sm: 0 1px 2px 0 rgba(0, 0, 0, 0.3);
        --shadow-md: 0 4px 6px -1px rgba(0, 0, 0, 0.5);
    }

    /* Global Background */
    .stApp {
        background-color: var(--background-primary);
        color: var(--text-primary);
        font-family: 'Inter', sans-serif;
    }
    
    /* Sidebar */
    [data-testid="stSidebar"] {
        background-color: var(--background-sidebar);
        border-right: 1px solid var(--border-color);
    }
    
    /* Sidebar Input Labels & Filter Text */
    [data-testid="stSidebar"] label, 
    [data-testid="stSidebar"] .stMarkdown p,
    [data-testid="stSidebar"] .stMultiSelect,
    [data-testid="stSidebar"] div[data-baseweb="select"] > div,
    [data-testid="stSidebar"] input {
        color: var(--text-primary) !important;
        font-weight: 500 !important;
    }
    
    /* Sidebar Headers */
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: var(--primary-color) !important;
        font-weight: 800;
    }

    /* Global Headings */
    h1, h2, h3, h4, h5, h6 {
        color: var(--text-primary);
        font-weight: 700;
        letter-spacing: -0.5px;
    }
    
    /* KPI Cards */
    .kpi-card {
        background-color: var(--background-secondary);
        padding: 24px;
        border-radius: 16px;
        border: 1px solid var(--border-color);
        box-shadow: var(--shadow-sm);
        text-align: center;
        transition: transform 0.2s;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: var(--shadow-md);
        border-color: var(--primary-color);
    }
    .kpi-title {
        font-size: 14px;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        color: var(--text-secondary);
        margin-bottom: 8px;
    }
    .kpi-value {
        font-size: 36px;
        font-weight: 800;
        color: var(--primary-color);
        text-shadow: 0 2px 4px rgba(0,0,0,0.2);
    }
    
    /* Chart Containers */
    .chart-box {
        background-color: var(--background-secondary);
        padding: 24px;
        border-radius: 16px;
        border: 1px solid var(--border-color);
        box-shadow: var(--shadow-sm);
        margin-bottom: 24px;
    }
    
    /* Override Streamlit Elements for Dark Mode */
    .stDataFrame {
        border: 1px solid var(--border-color);
        border-radius: 8px;
    }
</style>
""", unsafe_allow_html=True)

# Common Chart Layout (High Contrast Dark Mode Text)
# Common Chart Layout (High Contrast Dark Mode Text)
def update_chart_layout(fig):
    fig.update_layout(
        font=dict(color="#f8fafc", family="Inter"), # White text
        legend=dict(font=dict(color="#f8fafc"), bgcolor='rgba(0,0,0,0)'),
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(
            showgrid=True, 
            gridcolor='#334155', # Darker grid lines
            tickfont=dict(color="#cbd5e1"),
            title_font=dict(color="#f8fafc")
        ),
        yaxis=dict(
            showgrid=True, 
            gridcolor='#334155',
            tickfont=dict(color="#cbd5e1"),
            title_font=dict(color="#f8fafc")
        ),
        margin=dict(l=20, r=20, t=10, b=20), # Minimal top margin
    )
    # Explicitly remove title
    fig.layout.title = None
    return fig

# -----------------------------------------------------------------------------
# Data Loading
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    try:
        df = pd.read_csv("delivery_agent_reviews.csv")
        return df
    except FileNotFoundError:
        return None

df = load_data()

# -----------------------------------------------------------------------------
# Main Application
# -----------------------------------------------------------------------------
if df is None:
    st.error("Dataset not found. Please run 'generate_dataset.py' first.")
else:
    # ------------------
    # Sidebar: Advanced Filters
    # ------------------
    st.sidebar.title("🔍 Search & Filter")
    
    # 1. Specific Order Search
    search_order_id = st.sidebar.text_input("Search Order ID", placeholder="e.g., ORD-1001")
    
    st.sidebar.markdown("---")
    
    # 2. Separate Category Searches
    st.sidebar.subheader("Filter Options")

    # Agent (Platform) Filter
    available_agents = sorted(df['Platform'].unique())
    selected_agents = st.sidebar.multiselect("Select Agent(s)", options=available_agents, placeholder="Choose Platform...")

    # City Filter
    available_cities = sorted(df['City'].unique())
    selected_cities = st.sidebar.multiselect("Select City", options=available_cities, placeholder="Choose City...")

    # Order Type Filter (Keeping functionality "etc")
    available_types = sorted(df['Order_Type'].unique())
    selected_types = st.sidebar.multiselect("Select Order Type", options=available_types, placeholder="Choose Order Type...")
    
    # Apply Filters
    filtered_df = df.copy()

    # Filter by Order ID if present
    if search_order_id:
        filtered_df = filtered_df[filtered_df['Order_ID'].str.contains(search_order_id, case=False, na=False)]

    # Filter by Agent
    if selected_agents:
        filtered_df = filtered_df[filtered_df['Platform'].isin(selected_agents)]

    # Filter by City
    if selected_cities:
        filtered_df = filtered_df[filtered_df['City'].isin(selected_cities)]

    # Filter by Order Type
    if selected_types:
        filtered_df = filtered_df[filtered_df['Order_Type'].isin(selected_types)]

    # ------------------
    # Header
    # ------------------
    st.title("🚚 Delivery Performance Dashboard")
    st.markdown("### Executive Summary")

    # ------------------
    # KPI Section
    # ------------------
    k1, k2, k3, k4 = st.columns(4)
    
    with k1:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Customer Rating</div>
            <div class="kpi-value" style="color: var(--primary-color);">{filtered_df['Rating'].mean():.2f} ⭐</div>
        </div>
        """, unsafe_allow_html=True)
        
    with k2:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Avg Delivery Time</div>
            <div class="kpi-value" style="color: var(--secondary-color);">{int(filtered_df['Delivery_Time_Min'].mean())} min</div>
        </div>
        """, unsafe_allow_html=True)
        
    with k3:
        # Calculate accuracy percentage
        acc_pct = (len(filtered_df[filtered_df['Order_Accuracy'] == 'Perfect']) / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Order Accuracy</div>
            <div class="kpi-value" style="color: var(--rating-green);">{int(acc_pct)}%</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
        <div class="kpi-card">
            <div class="kpi-title">Total Orders</div>
            <div class="kpi-value" style="color: var(--accent-coral);">{len(filtered_df):,}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")

    # ------------------
    # Easy-to-Understand Charts
    # ------------------
    
    # Row 1: Comparison Bars
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("📊 Which Agent has the Best Ratings?")
        # Aggregate data for simple formatting
        agent_perf = filtered_df.groupby('Platform')['Rating'].mean().reset_index().sort_values('Rating', ascending=False)
        fig_agent = px.bar(agent_perf, x='Rating', y='Platform', orientation='h', 
                           text_auto='.2f',
                           color='Rating', 
                           color_continuous_scale=[(0, "#FF4C4C"), (0.5, "#FFCC00"), (1, "#42C96D")]) # Red -> Yellow -> Green
        fig_agent.update_layout(xaxis_title="Average Rating (1-5)", yaxis_title="Agent", showlegend=False)
        fig_agent = update_chart_layout(fig_agent)
        st.plotly_chart(fig_agent, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("📉 Delivery Time Impact")
        # Bin delivery times to make it easy to understand trends
        # Create 10-minute bins
        filtered_df['Time_Group'] = pd.cut(filtered_df['Delivery_Time_Min'], bins=[0, 20, 30, 45, 60, 120], labels=["<20m", "20-30m", "30-45m", "45-60m", "60m+"])
        time_trend = filtered_df.groupby('Time_Group', observed=True)['Rating'].mean().reset_index()
        
        fig_time = px.line(time_trend, x='Time_Group', y='Rating', markers=True, 
                           color_discrete_sequence=['#2955D9']) # Royal Blue
        fig_time.update_traces(line_width=4, marker_size=12)
        fig_time.update_layout(xaxis_title="Delivery Duration", yaxis_title="Average Rating", yaxis_range=[1, 5])
        fig_time = update_chart_layout(fig_time)
        st.plotly_chart(fig_time, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Row 2: Composition
    c3, c4 = st.columns(2)
    
    with c3:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("😊 Customer Sentiment Breakdown")
        sent_counts = filtered_df['Sentiment'].value_counts()
        # High contrast distinctive colors from scheme
        colors = {'Positive': '#42C96D', 'Neutral': '#FFCC00', 'Negative': '#FF4C4C'}
        fig_pie = px.pie(values=sent_counts.values, names=sent_counts.index, 
                         color=sent_counts.index, color_discrete_map=colors,
                         hole=0.5)
        fig_pie.update_traces(textinfo='percent+label', textfont_size=14)
        fig_pie = update_chart_layout(fig_pie)
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with c4:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("🏙️ Best Performing Cities")
        city_perf = filtered_df.groupby('City')['Rating'].mean().reset_index().sort_values('Rating', ascending=False)
        fig_city = px.bar(city_perf, x='City', y='Rating', 
                          color_discrete_sequence=['#00C9C8'], # Aqua
                          text_auto='.1f')
        fig_city.update_layout(yaxis_range=[2, 5], xaxis_title="City", yaxis_title="Avg Rating")
        fig_city = update_chart_layout(fig_city)
        st.plotly_chart(fig_city, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ------------------
    # Data Table
    # ------------------
    st.subheader("📝 Recent Reviews")
    with st.expander("View Details", expanded=True):
        st.dataframe(
            filtered_df[['Customer_Name', 'Platform', 'City', 'Delivery_Time_Min', 'Rating', 'Review_Text', 'Sentiment']].head(100),
            column_config={
                "Rating": st.column_config.NumberColumn("Rating", format="%d ⭐"),
                "Delivery_Time_Min": st.column_config.NumberColumn("Time (min)"),
            },
            hide_index=True,
            use_container_width=True
        )

