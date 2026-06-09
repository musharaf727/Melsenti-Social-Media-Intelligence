import streamlit as st
import requests
import pandas as pd
import plotly.express as px

# =====================================================
# CONFIG
# =====================================================

BACKEND_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="Melsenti",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =====================================================
# CUSTOM CSS (Fixed Visibility for Metrics & Text)
# =====================================================

st.markdown("""
<style>
/* Global Font & Canvas Adjustments */
html, body, [class*="css"] {
    font-family: "Inter", "Segoe UI", sans-serif;
}

.stApp {
    background-color: #F8FAFC;
    color: #1E293B;
}

#MainMenu, footer, header {
    visibility: hidden;
}

/* --- STREAMLIT TABS VISIBILITY & COLOR FIX --- */
button[data-baseweb="tab"] {
    background-color: transparent !important;
}

button[data-baseweb="tab"] p {
    color: #475569 !important; /* Elegant slate gray for inactive tab text */
    font-size: 16px !important;
    font-weight: 500 !important;
    transition: color 0.2s ease !important;
}

button[data-baseweb="tab"][aria-selected="true"] p {
    color: #0F172A !important; /* Pure visible black/dark slate for the selected tab text */
    font-weight: 700 !important;
}

/* --- STREAMLIT METRICS VISIBILITY FIX --- */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 16px !important;
    border-radius: 12px !important;
    border: 1px solid #E2E8F0 !important;
    box-shadow: 0 4px 12px rgba(15, 23, 42, 0.03) !important;
}

[data-testid="stMetricLabel"] > div {
    color: #475569 !important; /* Slate Gray for visible metric labels */
    font-size: 14px !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] > div {
    color: #0F172A !important; /* Deep Dark Slate for absolute visibility */
    font-size: 28px !important;
    font-weight: 800 !important;
}

/* Sidebar Custom Styling */
section[data-testid="stSidebar"] {
    background-color: #0F172A !important;
}
section[data-testid="stSidebar"] h1, 
section[data-testid="stSidebar"] h2, 
section[data-testid="stSidebar"] h3, 
section[data-testid="stSidebar"] span, 
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] li {
    color: #F1F5F9 !important;
}

/* Hero Section */
.hero {
    background: linear-gradient(135deg, #1E293B, #EA580C);
    padding: 40px;
    border-radius: 16px;
    color: #FFFFFF !important;
    margin-bottom: 30px;
    box-shadow: 0 10px 25px rgba(15, 23, 42, 0.15);
}

.hero h1 {
    font-size: 44px;
    margin: 0;
    font-weight: 800;
    color: #FFFFFF !important;
}

.hero p {
    color: #E2E8F0 !important;
    font-size: 18px;
    margin-top: 12px;
    line-height: 1.6;
}

/* Base Cards Structure */
.metric-card,
.feature-card,
.result-card {
    background-color: #FFFFFF !important;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
    box-shadow: 0 4px 20px rgba(15, 23, 42, 0.05);
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.metric-card:hover,
.feature-card:hover {
    transform: translateY(-2px);
    box-shadow: 0 8px 30px rgba(15, 23, 42, 0.08);
}

.metric-card {
    padding: 24px;
    text-align: center;
}

.feature-card {
    padding: 26px;
    min-height: 160px;
}

.result-card {
    padding: 24px;
    margin-top: 24px;
    border-left: 6px solid #EA580C;
    background-color: #FFF7ED !important;
}

/* Text Element Colors inside White Cards */
.custom-metric-val {
    font-size: 32px;
    font-weight: 800;
    color: #EA580C;
}

.custom-metric-lbl {
    color: #475569;
    font-size: 15px;
    font-weight: 600;
    margin-top: 4px;
}

.feature-card h3 {
    color: #0F172A !important;
    font-size: 20px;
    margin-bottom: 10px;
}

.feature-card p {
    color: #475569 !important;
    font-size: 15px;
    line-height: 1.5;
}

.result-card h3 {
    color: #7C2D12 !important;
    margin: 0;
}

/* Text Area Override */
textarea {
    background-color: #FFFFFF !important;
    color: #0F172A !important;
    border: 1px solid #CBD5E1 !important;
    border-radius: 12px !important;
    padding: 16px !important;
    font-size: 15px !important;
}

textarea:focus {
    border-color: #EA580C !important;
    box-shadow: 0 0 0 2px rgba(234, 88, 12, 0.2) !important;
}

.stTextArea label {
    font-weight: 600;
    color: #1E293B !important;
    font-size: 16px;
    margin-bottom: 8px;
}

/* Form Buttons */
.stButton > button {
    width: 100%;
    background: #EA580C !important;
    color: #FFFFFF !important;
    border: none !important;
    border-radius: 12px !important;
    padding: 14px 24px !important;
    font-size: 16px !important;
    font-weight: 700 !important;
    box-shadow: 0 4px 12px rgba(234, 88, 12, 0.2);
    transition: all 0.2s ease;
}

.stButton > button:hover {
    background: #C2410C !important;
    box-shadow: 0 6px 18px rgba(194, 65, 12, 0.3);
}

/* Modern Label Badges (Pills) */
.topic-pill {
    background-color: #FFEDD5;
    color: #9A3412;
    padding: 8px 18px;
    border-radius: 50px;
    margin-right: 10px;
    margin-bottom: 10px;
    display: inline-block;
    font-weight: 600;
    font-size: 14px;
    border: 1px solid #FED7AA;
}

.keyword-pill {
    background-color: #FEF3C7;
    color: #92400E;
    padding: 8px 18px;
    border-radius: 50px;
    margin-right: 10px;
    margin-bottom: 10px;
    display: inline-block;
    font-weight: 500;
    font-size: 14px;
    border: 1px solid #FDE68A;
}

/* Interactive Footer */
.footer {
    text-align: center;
    color: #64748B;
    padding: 40px 0 20px 0;
    font-size: 14px;
    line-height: 1.7;
    border-top: 1px solid #E2E8F0;
    margin-top: 50px;
}
</style>
""", unsafe_allow_html=True)

# =====================================================
# SIDEBAR
# =====================================================

with st.sidebar:
    st.title("🔍 Melsenti")
    st.caption("AI-Powered Social Media Intelligence Platform")
    st.divider()

    st.subheader("Capabilities")
    st.markdown("""
    - Sentiment Analysis
    - Emotion Detection
    - Topic Classification
    - Keyword Extraction
    - Social Media Monitoring
    - Real-Time Insights
    """)

    st.divider()

    st.subheader("Technology")
    st.markdown("""
    - FastAPI
    - Streamlit
    - Transformers
    - NLP Models
    - Python
    """)

# =====================================================
# HERO SECTION
# =====================================================

st.markdown("""
<div class="hero">
    <h1>Melsenti Intelligence</h1>
    <p>
    Monitor public conversations, detect sentiment, identify emotions, extract keywords, 
    and uncover trending topics from social media content using advanced AI architecture.
    </p>
</div>
""", unsafe_allow_html=True)

# =====================================================
# MAIN IMPLEMENTATION (TABS INTERFACE)
# =====================================================

tab1, tab2 = st.tabs(["Analyze", "Analytics"])

# ----------------- TAB 1: ANALYZE -----------------
with tab1:
    # Top Quick KPI cards inside Analyze View
    m1, m2, m3 = st.columns(3)
    with m1:
        st.markdown('<div class="metric-card"><div class="custom-metric-val">AI</div><div class="custom-metric-lbl">Sentiment Intelligence</div></div>', unsafe_allow_html=True)
    with m2:
        st.markdown('<div class="metric-card"><div class="custom-metric-val">NLP</div><div class="custom-metric-lbl">Emotion Detection</div></div>', unsafe_allow_html=True)
    with m3:
        st.markdown('<div class="metric-card"><div class="custom-metric-val">RT</div><div class="custom-metric-lbl">Real-Time Analysis</div></div>', unsafe_allow_html=True)

    st.write("")
    st.subheader("Analyze Social Media Content")

    text = st.text_area(
        "Enter content to analyze:",
        height=200,
        placeholder="Example:\nI absolutely love the new iPhone update. The battery life is incredible and the camera quality is amazing."
    )

    analyze_button = st.button("🚀 Analyze Content")

    if analyze_button:
        if not text.strip():
            st.warning("Please enter social media content.")
        else:
            try:
                with st.spinner("Analyzing content with AI models..."):
                    response = requests.post(
                        f"{BACKEND_URL}/analyze",
                        json={"text": text},
                        timeout=60
                    )
                    response.raise_for_status()
                    result = response.json()

                st.success("Analysis Complete")

                # Result Header Card
                st.markdown('<div class="result-card"><h3>📊 Analysis Insight Dashboard</h3></div>', unsafe_allow_html=True)
                st.write("")

                col1, col2 = st.columns(2)

                with col1:
                    sentiment = result.get("sentiment", {})
                    st.metric("Sentiment", sentiment.get("label", "Unknown"))
                    st.metric("Score", f"{sentiment.get('score', 0):.2%}")

                with col2:
                    emotion = result.get("emotion", {})
                    st.metric("Emotion", emotion.get("label", "Unknown"))
                    st.metric("Score", f"{emotion.get('score', 0):.2%}")

                # Detected Topics Segment with custom pill layouts
                st.divider()
                st.subheader("🏷️ Detected Topics")
                topics = result.get("topics", [])
                if topics:
                    html_topics = ""
                    for topic in topics:
                        html_topics += f'<span class="topic-pill">{topic}</span>'
                    st.markdown(html_topics, unsafe_allow_html=True)
                else:
                    st.info("No topics detected.")

                # Keywords Segment with custom pill layouts
                st.divider()
                st.subheader("🔑 Extracted Keywords")
                keywords = result.get("keywords", [])
                if keywords:
                    html_keywords = ""
                    for keyword in keywords:
                        html_keywords += f'<span class="keyword-pill">{keyword}</span>'
                    st.markdown(html_keywords, unsafe_allow_html=True)
                else:
                    st.info("No keywords extracted.")

            except requests.exceptions.Timeout:
                st.error("Backend timeout. Check if FastAPI is running.")
            except requests.exceptions.ConnectionError:
                st.error("Could not connect to backend server.")
            except Exception as e:
                st.error(f"Unexpected error: {str(e)}")


# ----------------- TAB 2: ANALYTICS -----------------
with tab2:
    st.subheader("Platform Analytics")
    
    try:
        with st.spinner("Fetching platform analytics..."):
            response = requests.get(f"{BACKEND_URL}/analytics", timeout=60)
            response.raise_for_status()
            data = response.json()
        
        # Display Total Posts Counter
        st.metric("Total Posts", data.get("total_posts", 0))
        
        # Split Visualization Charts into clean layouts
        chart_col1, chart_col2 = st.columns(2)
        
        with chart_col1:
            sentiment_dist = data.get("sentiment_distribution", {})
            fig1 = px.pie(
                names=list(sentiment_dist.keys()),
                values=list(sentiment_dist.values()),
                title="Sentiment Distribution",
                color_discrete_sequence=px.colors.qualitative.Safe
            )
            fig1.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig1, use_container_width=True)

        with chart_col2:
            emotion_dist = data.get("emotion_distribution", {})
            fig2 = px.bar(
                x=list(emotion_dist.keys()),
                y=list(emotion_dist.values()),
                title="Emotion Distribution",
                labels={'x': 'Emotion', 'y': 'Count'},
                color_discrete_sequence=['#EA580C']
            )
            fig2.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
            st.plotly_chart(fig2, use_container_width=True)
            
        st.divider()
        
        # Top Topics Visualization spanning full width dynamically
        top_topics = data.get("top_topics", {})
        fig3 = px.bar(
            x=list(top_topics.keys()),
            y=list(top_topics.values()),
            title="Top Topics",
            labels={'x': 'Topics', 'y': 'Occurrences'},
            color_discrete_sequence=['#1E293B']
        )
        fig3.update_layout(plot_bgcolor="rgba(0,0,0,0)", paper_bgcolor="rgba(0,0,0,0)")
        st.plotly_chart(fig3, use_container_width=True)
        
    except requests.exceptions.Timeout:
        st.error("Backend timeout fetching historical analytics.")
    except requests.exceptions.ConnectionError:
        st.error("Could not connect to backend server for processing stats.")
    except Exception as e:
        st.error(f"Failed to fetch processing analytics metrics: {str(e)}")


# =====================================================
# FEATURE CARDS (Maintained below the Dynamic Content)
# =====================================================

st.write("")
st.divider()
st.write("")

f1, f2, f3 = st.columns(3)

with f1:
    st.markdown("""
    <div class="feature-card">
        <h3>📈 Sentiment Tracking</h3>
        <p>Understand how users feel about products, brands, marketing campaigns, and business services natively.</p>
    </div>
    """, unsafe_allow_html=True)

with f2:
    st.markdown("""
    <div class="feature-card">
        <h3>😊 Emotion Recognition</h3>
        <p>Detect core contextual metrics such as joy, anger, sadness, fear, and unexpected surprise in structural text.</p>
    </div>
    """, unsafe_allow_html=True)

with f3:
    st.markdown("""
    <div class="feature-card">
        <h3>🏷️ Topic Discovery</h3>
        <p>Automatically isolate trending market discussions, contextual keywords, and high-priority subjects instantly.</p>
    </div>
    """, unsafe_allow_html=True)

# =====================================================
# FOOTER
# =====================================================

st.markdown("""
<div class="footer">
    Built with ❤️ using Streamlit, FastAPI and Transformers AI<br>
    A Web Service by Mohammed Parvez Musharaf<br>
    <strong>© 2026 Melsenti Social Media Intelligence Platform</strong>
</div>
""", unsafe_allow_html=True)