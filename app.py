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
    page_title="Delivery Performance Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for High Contrast & Premium Editorial UI (Non-AI Aesthetic)
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Space+Grotesk:wght@500;600;700&display=swap');

    /* Global Variables - Color System (Obsidian Dark Luxe) */
    :root {
        --background-primary: #090d16;    /* Midnight Obsidian */
        --background-secondary: #111726;  /* Deep Slate Card Surface */
        --background-sidebar: #05080e;    /* Ultra Dark Sidebar */
        
        --primary-color: #6366f1;         /* Royal Indigo */
        --secondary-color: #06b6d4;       /* Cyan Teal */
        --accent-gold: #f59e0b;           /* Warm Gold */
        --accent-rose: #f43f5e;           /* Coral Rose */
        
        --rating-green: #10b981;          /* Emerald */
        --rating-yellow: #f59e0b;         /* Amber */
        --rating-red: #f43f5e;            /* Crimson */
        
        --text-primary: #f8fafc;          /* High contrast white */
        --text-secondary: #94a3b8;        /* Slate muted text */
        --text-dim: #64748b;              /* Dim text */
        
        --border-color: rgba(255, 255, 255, 0.08);
        --border-hover: rgba(99, 102, 241, 0.4);
        --shadow-sm: 0 2px 8px 0 rgba(0, 0, 0, 0.4);
        --shadow-md: 0 8px 24px -4px rgba(0, 0, 0, 0.6);
    }

    /* Global Background */
    .stApp {
        background-color: var(--background-primary);
        color: var(--text-primary);
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
    }

    /* Main Container Padding */
    .block-container {
        padding-top: 2rem;
        padding-bottom: 3rem;
        max-width: 1400px;
    }
    
    /* Sidebar Styling */
    [data-testid="stSidebar"] {
        background-color: var(--background-sidebar);
        border-right: 1px solid var(--border-color);
    }

    [data-testid="stSidebar"] label {
        color: var(--text-secondary) !important;
        font-size: 0.8rem !important;
        font-weight: 600 !important;
        text-transform: uppercase !important;
        letter-spacing: 0.05em !important;
    }
    
    [data-testid="stSidebar"] .stMarkdown p {
        color: var(--text-primary) !important;
        font-weight: 500 !important;
    }

    [data-testid="stSidebar"] input,
    [data-testid="stSidebar"] div[data-baseweb="select"] > div {
        background-color: #0d121f !important;
        border-color: var(--border-color) !important;
        color: var(--text-primary) !important;
        border-radius: 6px !important;
    }
    
    /* Sidebar Headers */
    [data-testid="stSidebar"] h1, [data-testid="stSidebar"] h2, [data-testid="stSidebar"] h3 {
        color: var(--text-primary) !important;
        font-weight: 700;
        letter-spacing: -0.02em;
    }

    /* Global Headings */
    h1 {
        font-size: 2rem !important;
        font-weight: 800 !important;
        letter-spacing: -0.03em !important;
        color: var(--text-primary) !important;
        margin-bottom: 0.25rem !important;
    }

    h2, h3 {
        color: var(--text-primary);
        font-weight: 700;
        letter-spacing: -0.02em;
    }
    
    /* KPI Cards - Precision Minimal Design */
    .kpi-card {
        background-color: var(--background-secondary);
        padding: 20px 24px;
        border-radius: 8px;
        border: 1px solid var(--border-color);
        box-shadow: var(--shadow-sm);
        transition: border-color 0.2s ease, transform 0.2s ease;
        position: relative;
        overflow: hidden;
    }
    .kpi-card::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 2px;
        background: var(--card-accent, var(--primary-color));
    }
    .kpi-card:hover {
        border-color: var(--border-hover);
        transform: translateY(-2px);
        box-shadow: var(--shadow-md);
    }
    .kpi-title {
        font-size: 0.75rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.08em;
        color: var(--text-secondary);
        margin-bottom: 10px;
    }
    .kpi-value {
        font-family: 'Space Grotesk', 'Inter', monospace;
        font-size: 2.25rem;
        font-weight: 700;
        line-height: 1;
        letter-spacing: -0.02em;
    }
    
    /* Chart Containers */
    .chart-box {
        background-color: var(--background-secondary);
        padding: 24px;
        border-radius: 8px;
        border: 1px solid var(--border-color);
        box-shadow: var(--shadow-sm);
        margin-bottom: 24px;
    }

    .chart-box h3 {
        font-size: 1.1rem;
        font-weight: 700;
        margin-bottom: 16px;
        color: var(--text-primary);
        letter-spacing: -0.01em;
    }
    
    /* Section Dividers */
    hr {
        border-color: var(--border-color) !important;
        margin: 2rem 0 !important;
    }

    /* Override Streamlit Elements for Precision Dark Mode */
    .stDataFrame {
        border: 1px solid var(--border-color);
        border-radius: 8px;
        overflow: hidden;
    }

    /* Expander styling */
    .streamlit-expanderHeader {
        background-color: var(--background-secondary) !important;
        border-radius: 6px !important;
        border: 1px solid var(--border-color) !important;
        color: var(--text-primary) !important;
        font-weight: 600 !important;
    }

    /* Hide Streamlit branding header decoration line */
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
</style>
""", unsafe_allow_html=True)


# Common Chart Layout (Precision Dark Mode Theme)
def update_chart_layout(fig):
    fig.update_layout(
        font=dict(color="#94a3b8", family="Inter, sans-serif", size=12),
        legend=dict(
            font=dict(color="#f8fafc", size=11), 
            bgcolor='rgba(0,0,0,0)',
            orientation='h',
            yanchor='bottom',
            y=1.02,
            xanchor='right',
            x=1
        ),
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(
            showgrid=True, 
            gridcolor='rgba(255, 255, 255, 0.06)',
            gridwidth=1,
            tickfont=dict(color="#94a3b8", size=11),
            title_font=dict(color="#cbd5e1", size=12, family="Inter")
        ),
        yaxis=dict(
            showgrid=True, 
            gridcolor='rgba(255, 255, 255, 0.06)',
            gridwidth=1,
            tickfont=dict(color="#94a3b8", size=11),
            title_font=dict(color="#cbd5e1", size=12, family="Inter")
        ),
        margin=dict(l=20, r=20, t=20, b=20),
    )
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
    st.error("Dataset not found. Please ensure 'delivery_agent_reviews.csv' is present in the workspace.")
else:
    # ------------------
    # Sidebar: Search & Filters
    # ------------------
    st.sidebar.title("Filters & Search")
    
    search_order_id = st.sidebar.text_input("Order ID", placeholder="Search e.g. ORD-10001")
    
    st.sidebar.markdown("---")
    st.sidebar.subheader("Filter Options")

    available_agents = sorted(df['Platform'].unique())
    selected_agents = st.sidebar.multiselect("Platform", options=available_agents, placeholder="All Platforms")

    available_cities = sorted(df['City'].unique())
    selected_cities = st.sidebar.multiselect("City", options=available_cities, placeholder="All Cities")

    available_types = sorted(df['Order_Type'].unique())
    selected_types = st.sidebar.multiselect("Order Category", options=available_types, placeholder="All Categories")
    
    # Apply Filters
    filtered_df = df.copy()

    if search_order_id:
        filtered_df = filtered_df[filtered_df['Order_ID'].str.contains(search_order_id, case=False, na=False)]

    if selected_agents:
        filtered_df = filtered_df[filtered_df['Platform'].isin(selected_agents)]

    if selected_cities:
        filtered_df = filtered_df[filtered_df['City'].isin(selected_cities)]

    if selected_types:
        filtered_df = filtered_df[filtered_df['Order_Type'].isin(selected_types)]

    # ------------------
    # Header Section
    # ------------------
    st.title("Delivery Performance Analytics")
    st.markdown("<p style='color: var(--text-secondary); margin-bottom: 2rem; font-size: 1rem;'>Operational intelligence & customer satisfaction metrics</p>", unsafe_allow_html=True)

    # ------------------
    # KPI Section
    # ------------------
    k1, k2, k3, k4 = st.columns(4)
    
    avg_rating = filtered_df['Rating'].mean() if len(filtered_df) > 0 else 0
    avg_time = filtered_df['Delivery_Time_Min'].mean() if len(filtered_df) > 0 else 0
    acc_pct = (len(filtered_df[filtered_df['Order_Accuracy'] == 'Perfect']) / len(filtered_df) * 100) if len(filtered_df) > 0 else 0
    total_orders = len(filtered_df)

    with k1:
        st.markdown(f"""
        <div class="kpi-card" style="--card-accent: var(--primary-color);">
            <div class="kpi-title">Average Rating</div>
            <div class="kpi-value" style="color: var(--text-primary);">{avg_rating:.2f}</div>
        </div>
        """, unsafe_allow_html=True)
        
    with k2:
        st.markdown(f"""
        <div class="kpi-card" style="--card-accent: var(--secondary-color);">
            <div class="kpi-title">Average Duration</div>
            <div class="kpi-value" style="color: var(--secondary-color);">{int(avg_time)} min</div>
        </div>
        """, unsafe_allow_html=True)
        
    with k3:
        st.markdown(f"""
        <div class="kpi-card" style="--card-accent: var(--rating-green);">
            <div class="kpi-title">Order Accuracy</div>
            <div class="kpi-value" style="color: var(--rating-green);">{int(acc_pct)}%</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        st.markdown(f"""
        <div class="kpi-card" style="--card-accent: var(--accent-rose);">
            <div class="kpi-title">Total Orders</div>
            <div class="kpi-value" style="color: var(--text-primary);">{total_orders:,}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br>", unsafe_allow_html=True)

    # ------------------
    # Data Visualizations Section
    # ------------------
    
    # Row 1: Agent Rating Bar & Time Trend Line
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("Agent Performance Rating")
        agent_perf = filtered_df.groupby('Platform')['Rating'].mean().reset_index().sort_values('Rating', ascending=True)
        
        fig_agent = px.bar(
            agent_perf, 
            x='Rating', 
            y='Platform', 
            orientation='h', 
            text_auto='.2f',
            color='Rating', 
            color_continuous_scale=[(0, "#f43f5e"), (0.5, "#f59e0b"), (1.0, "#10b981")]
        )
        fig_agent.update_layout(
            xaxis_title="Average Rating (1-5)", 
            yaxis_title=None, 
            coloraxis_showscale=False
        )
        fig_agent.update_traces(
            textfont=dict(color="#f8fafc", family="Inter", size=11),
            marker_line_width=0
        )
        fig_agent = update_chart_layout(fig_agent)
        st.plotly_chart(fig_agent, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    with c2:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("Delivery Duration vs. Rating Trend")
        
        filtered_df['Time_Group'] = pd.cut(
            filtered_df['Delivery_Time_Min'], 
            bins=[0, 20, 30, 45, 60, 120], 
            labels=["<20m", "20-30m", "30-45m", "45-60m", "60m+"]
        )
        time_trend = filtered_df.groupby('Time_Group', observed=True)['Rating'].mean().reset_index()
        
        fig_time = px.line(
            time_trend, 
            x='Time_Group', 
            y='Rating', 
            markers=True, 
            color_discrete_sequence=['#6366f1']
        )
        fig_time.update_traces(
            line=dict(width=3, color='#6366f1'),
            marker=dict(size=8, color='#818cf8', line=dict(width=2, color='#6366f1'))
        )
        fig_time.update_layout(
            xaxis_title="Delivery Duration Bucket", 
            yaxis_title="Average Rating", 
            yaxis_range=[1, 5]
        )
        fig_time = update_chart_layout(fig_time)
        st.plotly_chart(fig_time, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # Row 2: Sentiment Share & City Performance
    c3, c4 = st.columns(2)
    
    with c3:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("Customer Sentiment Distribution")
        sent_counts = filtered_df['Sentiment'].value_counts()
        colors = {'Positive': '#10b981', 'Neutral': '#f59e0b', 'Negative': '#f43f5e'}
        
        fig_pie = px.pie(
            values=sent_counts.values, 
            names=sent_counts.index, 
            color=sent_counts.index, 
            color_discrete_map=colors,
            hole=0.65
        )
        fig_pie.update_traces(
            textinfo='percent+label', 
            textfont=dict(size=12, family="Inter", color="#f8fafc"),
            marker=dict(line=dict(color='#111726', width=2))
        )
        fig_pie = update_chart_layout(fig_pie)
        st.plotly_chart(fig_pie, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
    with c4:
        st.markdown('<div class="chart-box">', unsafe_allow_html=True)
        st.subheader("City Performance Matrix")
        city_perf = filtered_df.groupby('City')['Rating'].mean().reset_index().sort_values('Rating', ascending=False)
        
        fig_city = px.bar(
            city_perf, 
            x='City', 
            y='Rating', 
            color_discrete_sequence=['#06b6d4'], 
            text_auto='.2f'
        )
        fig_city.update_traces(
            textfont=dict(color="#f8fafc", family="Inter", size=11),
            marker_line_width=0
        )
        fig_city.update_layout(
            yaxis_range=[0, 5], 
            xaxis_title=None, 
            yaxis_title="Average Rating"
        )
        fig_city = update_chart_layout(fig_city)
        st.plotly_chart(fig_city, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)

    # ------------------
    # Data Table Section
    # ------------------
    st.subheader("Customer Review Logs")
    with st.expander("Explore Order Records", expanded=True):
        st.dataframe(
            filtered_df[['Order_ID', 'Customer_Name', 'Platform', 'City', 'Delivery_Time_Min', 'Rating', 'Review_Text', 'Sentiment']].head(100),
            column_config={
                "Order_ID": st.column_config.TextColumn("Order ID"),
                "Customer_Name": st.column_config.TextColumn("Customer"),
                "Platform": st.column_config.TextColumn("Platform"),
                "City": st.column_config.TextColumn("City"),
                "Delivery_Time_Min": st.column_config.NumberColumn("Duration (min)"),
                "Rating": st.column_config.NumberColumn("Rating", format="%.2f"),
                "Review_Text": st.column_config.TextColumn("Review"),
                "Sentiment": st.column_config.TextColumn("Sentiment"),
            },
            hide_index=True,
            use_container_width=True
        )
