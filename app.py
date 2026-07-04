# ============================================================
# app.py
# Complete Version with Vibrant Colors - No Loading Animations
# ============================================================

import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
import uuid
from io import BytesIO

from retriever import retrieve_sources
from ai_engine import analyze_innovation

# PDF
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.lib import colors


# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="Cognitive AI Innovation Analyzer",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="collapsed"
)


# ============================================================
# VIBRANT CSS WITH MULTIPLE COLORS
# ============================================================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

html, body, [data-testid="stAppViewContainer"] {
    background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
    color: white;
    font-family: 'Inter', sans-serif;
}

/* Animated gradient background */
[data-testid="stAppViewContainer"]::before {
    content: '';
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    background: radial-gradient(circle at 20% 50%, rgba(56, 189, 248, 0.1) 0%, transparent 50%),
                radial-gradient(circle at 80% 80%, rgba(167, 139, 250, 0.1) 0%, transparent 50%);
    pointer-events: none;
    z-index: 0;
}

.hero-title{
    text-align: center;
    font-size: 3.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #38bdf8, #a78bfa, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    margin-bottom: 0.5rem;
    animation: fadeInDown 0.8s ease-out;
}

.hero-sub{
    text-align: center;
    color: #cbd5e1;
    margin-bottom: 2rem;
    font-size: 1.2rem;
    animation: fadeInUp 0.8s ease-out;
}

@keyframes fadeInDown {
    from {
        opacity: 0;
        transform: translateY(-20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes fadeInUp {
    from {
        opacity: 0;
        transform: translateY(20px);
    }
    to {
        opacity: 1;
        transform: translateY(0);
    }
}

@keyframes pulse {
    0%, 100% {
        transform: scale(1);
    }
    50% {
        transform: scale(1.05);
    }
}

@keyframes float {
    0%, 100% {
        transform: translateY(0px);
    }
    50% {
        transform: translateY(-5px);
    }
}

.glass-card{
    background: rgba(255, 255, 255, 0.08);
    backdrop-filter: blur(10px);
    padding: 1.8rem;
    border-radius: 24px;
    border: 1px solid rgba(255, 255, 255, 0.15);
    margin-bottom: 1.5rem;
    transition: all 0.3s ease;
    animation: fadeInUp 0.6s ease-out;
}

.glass-card:hover {
    transform: translateY(-5px);
    background: rgba(255, 255, 255, 0.12);
    border-color: rgba(56, 189, 248, 0.4);
    box-shadow: 0 10px 30px rgba(56, 189, 248, 0.2);
}

.section-head{
    font-size: 1.8rem;
    font-weight: 700;
    margin-top: 2.5rem;
    margin-bottom: 1.5rem;
    padding-left: 1rem;
    border-left: 5px solid;
    border-image: linear-gradient(135deg, #38bdf8, #a78bfa, #f472b6);
    border-image-slice: 1;
    animation: fadeInRight 0.6s ease-out;
}

@keyframes fadeInRight {
    from {
        opacity: 0;
        transform: translateX(-20px);
    }
    to {
        opacity: 1;
        transform: translateX(0);
    }
}

.badge-high{
    background: linear-gradient(135deg, #064e3b, #065f46);
    color: #34d399;
    padding: 12px 24px;
    border-radius: 999px;
    display: inline-block;
    font-weight: 700;
    font-size: 1.1rem;
    box-shadow: 0 0 20px rgba(52, 211, 153, 0.3);
    animation: pulse 2s infinite;
}

.badge-medium{
    background: linear-gradient(135deg, #78350f, #92400e);
    color: #fbbf24;
    padding: 12px 24px;
    border-radius: 999px;
    display: inline-block;
    font-weight: 700;
    font-size: 1.1rem;
    box-shadow: 0 0 20px rgba(251, 191, 36, 0.3);
}

.badge-low{
    background: linear-gradient(135deg, #7f1d1d, #991b1b);
    color: #f87171;
    padding: 12px 24px;
    border-radius: 999px;
    display: inline-block;
    font-weight: 700;
    font-size: 1.1rem;
    box-shadow: 0 0 20px rgba(248, 113, 113, 0.3);
}

.relevance-badge {
    background: rgba(56,189,248,0.2);
    backdrop-filter: blur(5px);
    padding: 6px 14px;
    border-radius: 20px;
    font-size: 0.9rem;
    display: inline-block;
    margin-left: 12px;
    font-weight: 600;
    transition: all 0.3s ease;
}

.relevance-badge:hover {
    transform: scale(1.05);
}

.metric-card {
    background: linear-gradient(135deg, rgba(56,189,248,0.1), rgba(167,139,250,0.1));
    backdrop-filter: blur(10px);
    padding: 1.2rem;
    border-radius: 20px;
    text-align: center;
    border: 1px solid rgba(56,189,248,0.2);
    transition: all 0.3s ease;
}

.metric-card:hover {
    transform: translateY(-3px);
    background: linear-gradient(135deg, rgba(56,189,248,0.15), rgba(167,139,250,0.15));
    box-shadow: 0 5px 20px rgba(56,189,248,0.2);
}

.metric-label {
    font-size: 0.9rem;
    color: #cbd5e1;
    margin-bottom: 0.5rem;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    font-size: 2rem;
    font-weight: 800;
    background: linear-gradient(135deg, #38bdf8, #a78bfa);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.stButton > button {
    background: linear-gradient(135deg, #38bdf8, #a78bfa);
    color: white;
    font-size: 1.1rem;
    font-weight: 600;
    padding: 0.75rem 2rem;
    border-radius: 50px;
    border: none;
    transition: all 0.3s ease;
    width: 100%;
}

.stButton > button:hover {
    transform: translateY(-2px);
    box-shadow: 0 10px 25px rgba(56, 189, 248, 0.4);
}

.stTextInput > div > div > input, .stTextArea > div > div > textarea, .stSelectbox > div > div {
    background: rgba(255, 255, 255, 0.1);
    backdrop-filter: blur(10px);
    color: white;
    border: 1px solid rgba(56, 189, 248, 0.3);
    border-radius: 12px;
    font-size: 1rem;
}

.stTextInput > div > div > input:focus, .stTextArea > div > div > textarea:focus {
    border-color: #38bdf8;
    box-shadow: 0 0 0 2px rgba(56, 189, 248, 0.2);
}

.stTabs [data-baseweb="tab-list"] {
    gap: 1rem;
    background: rgba(255, 255, 255, 0.05);
    padding: 0.5rem;
    border-radius: 50px;
}

.stTabs [data-baseweb="tab"] {
    background: transparent;
    border-radius: 50px;
    padding: 0.5rem 1.5rem;
    font-size: 1.1rem;
    font-weight: 600;
    transition: all 0.3s ease;
}

.stTabs [data-baseweb="tab"]:hover {
    background: rgba(56, 189, 248, 0.2);
}

.stTabs [data-baseweb="tab"][aria-selected="true"] {
    background: linear-gradient(135deg, #38bdf8, #a78bfa);
    color: white;
}

.similarity-card {
    background: linear-gradient(135deg, rgba(56,189,248,0.15), rgba(167,139,250,0.15));
    backdrop-filter: blur(10px);
    border-radius: 20px;
    padding: 1.5rem;
    text-align: center;
    border: 1px solid rgba(56,189,248,0.3);
    margin-bottom: 1rem;
    transition: all 0.3s ease;
}

.similarity-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 10px 30px rgba(56,189,248,0.2);
}

.similarity-score {
    font-size: 2.5rem;
    font-weight: 800;
    background: linear-gradient(135deg, #38bdf8, #f472b6);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
}

.success-message {
    background: linear-gradient(135deg, rgba(52, 211, 153, 0.2), rgba(16, 185, 129, 0.1));
    border-left: 4px solid #34d399;
    padding: 1rem;
    border-radius: 12px;
}

.warning-message {
    background: linear-gradient(135deg, rgba(251, 191, 36, 0.2), rgba(245, 158, 11, 0.1));
    border-left: 4px solid #fbbf24;
    padding: 1rem;
    border-radius: 12px;
}

.error-message {
    background: linear-gradient(135deg, rgba(248, 113, 113, 0.2), rgba(239, 68, 68, 0.1));
    border-left: 4px solid #f87171;
    padding: 1rem;
    border-radius: 12px;
}

.color-badge {
    display: inline-block;
    width: 12px;
    height: 12px;
    border-radius: 50%;
    margin-right: 8px;
}

.divider {
    height: 2px;
    background: linear-gradient(90deg, #38bdf8, #a78bfa, #f472b6);
    margin: 2rem 0;
}

/* Scrollbar styling */
::-webkit-scrollbar {
    width: 10px;
    height: 10px;
}

::-webkit-scrollbar-track {
    background: rgba(255, 255, 255, 0.05);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb {
    background: linear-gradient(135deg, #38bdf8, #a78bfa);
    border-radius: 10px;
}

::-webkit-scrollbar-thumb:hover {
    background: linear-gradient(135deg, #a78bfa, #f472b6);
}

/* Simple animation for icons */
.float-icon {
    display: inline-block;
    animation: float 3s ease-in-out infinite;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# HEADER
# ============================================================
col1, col2, col3 = st.columns([1, 2, 1])
with col2:
    st.markdown(f"""
    <div style="text-align:center;">
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite;">🧠</span>
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite 0.5s;">🚀</span>
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite 1s;">💡</span>
    </div>
    """, unsafe_allow_html=True)

st.markdown("""
<div class="hero-title">Cognitive AI Innovation Analyzer</div>
<div class="hero-sub">
Analyze patents, research papers, and products using Explainable AI
</div>
<div class="divider"></div>
""", unsafe_allow_html=True)


# ============================================================
# HELPER FUNCTIONS
# ============================================================
def gauge_chart(value, title, color):
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=value,
        title={"text": title, "font": {"size": 16, "color": "white"}},
        number={"font": {"size": 24, "color": "white"}},
        gauge={
            "axis": {"range": [0,100], "tickfont": {"size": 12, "color": "white"}},
            "bar": {"color": color},
            "steps": [
                {"range":[0,33],"color":"rgba(239,68,68,0.15)"},
                {"range":[33,66],"color":"rgba(245,158,11,0.15)"},
                {"range":[66,100],"color":"rgba(16,185,129,0.15)"}
            ],
            "threshold": {
                "line": {"color": "red", "width": 4},
                "thickness": 0.75,
                "value": value
            }
        }
    ))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color":"white"},
        height=280
    )
    return fig


def radar_chart(matched, missing):
    categories = ["Novelty","Market Fit","Tech Depth","Scalability","Feasibility"]

    match_score = min(len(matched)*20,100)
    miss_score = min(len(missing)*15,100)

    your_vals = [match_score,85,90-miss_score,80,88]
    market_vals = [75,70,75,75,70]

    fig = go.Figure()

    fig.add_trace(go.Scatterpolar(
        r=your_vals+[your_vals[0]],
        theta=categories+[categories[0]],
        fill='toself',
        name='Your Innovation',
        line=dict(color='#38bdf8', width=3),
        marker=dict(color='#38bdf8', size=8),
        fillcolor='rgba(56, 189, 248, 0.2)'
    ))

    fig.add_trace(go.Scatterpolar(
        r=market_vals+[market_vals[0]],
        theta=categories+[categories[0]],
        fill='toself',
        name='Existing Market',
        line=dict(color='#f472b6', width=3, dash='dash'),
        marker=dict(color='#f472b6', size=8),
        fillcolor='rgba(244, 114, 182, 0.1)'
    ))

    fig.update_layout(
        polar=dict(
            radialaxis=dict(visible=True, range=[0,100], tickfont=dict(size=12, color="white")),
            angularaxis=dict(tickfont=dict(size=13, color="white", weight="bold"))
        ),
        paper_bgcolor="rgba(0,0,0,0)",
        font={"color":"white", "size": 13},
        height=450,
        legend=dict(font=dict(size=13), bgcolor="rgba(0,0,0,0.5)")
    )
    return fig


def comparison_chart(ai):
    labels = ["Innovation Score","Confidence","Similarity"]
    sim_map = {"Low":25,"Medium":55,"High":85}
    values = [
        ai["innovation_score"],
        ai["confidence"],
        sim_map.get(ai["similarity_level"],50)
    ]

    fig = px.bar(
        x=values,
        y=labels,
        orientation='h',
        text=values,
        color=values,
        color_continuous_scale='Viridis'
    )
    fig.update_traces(texttemplate='%{text}%', textposition='outside', textfont=dict(size=14, color="white"))
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color":"white", "size": 14},
        height=350,
        xaxis=dict(title="Score (%)", tickfont=dict(size=12), gridcolor="rgba(255,255,255,0.1)"),
        yaxis=dict(tickfont=dict(size=13))
    )
    return fig


def generate_pdf(ai, title, category):
    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        rightMargin=20*mm,
        leftMargin=20*mm,
        topMargin=20*mm,
        bottomMargin=20*mm
    )

    styles = getSampleStyleSheet()

    h1 = ParagraphStyle(
        "h1",
        parent=styles["Heading1"],
        textColor=colors.HexColor("#0ea5e9"),
        fontSize=18,
        spaceAfter=20
    )

    body = ParagraphStyle(
        "body",
        parent=styles["Normal"],
        fontSize=11,
        leading=16
    )

    elements = []

    elements.append(Paragraph("Cognitive AI Innovation Report", h1))
    elements.append(Spacer(1,10))
    elements.append(Paragraph(f"<b>Title:</b> {title}", body))
    elements.append(Paragraph(f"<b>Category:</b> {category}", body))
    elements.append(Spacer(1,10))

    elements.append(Paragraph(f"<b>Innovation Score:</b> {ai['innovation_score']}", body))
    elements.append(Paragraph(f"<b>Confidence:</b> {ai['confidence']}%", body))
    elements.append(Paragraph(f"<b>Novelty:</b> {ai['novelty']}", body))
    elements.append(Paragraph(f"<b>Similarity Level:</b> {ai['similarity_level']}", body))
    elements.append(Spacer(1,10))

    summary = ai.get("summary", {})
    for section, points in summary.items():
        elements.append(Paragraph(f"<b>{section}</b>", body))
        for p in points:
            elements.append(Paragraph(f"• {p}", body))

    doc.build(elements)
    buffer.seek(0)
    return buffer


def calculate_overall_similarity(patents, research, products):
    """Calculate overall similarity score based on all sources"""
    total_scores = 0
    count = 0
    
    if patents:
        patent_scores = sum(p.get("relevance_score", 0) for p in patents) / len(patents)
        total_scores += patent_scores
        count += 1
    
    if research:
        research_scores = sum(r.get("relevance_score", 0) for r in research) / len(research)
        total_scores += research_scores
        count += 1
    
    if products:
        product_scores = sum(p.get("relevance_score", 0) for p in products) / len(products)
        total_scores += product_scores
        count += 1
    
    if count > 0:
        overall = total_scores / count
        return round(overall, 1)
    return 0


def get_similarity_level(score):
    """Get similarity level based on score"""
    if score >= 70:
        return "High", "#34d399"
    elif score >= 40:
        return "Medium", "#fbbf24"
    else:
        return "Low", "#f87171"


# ============================================================
# INPUT SECTION
# ============================================================
with st.container():
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    
    col1, col2 = st.columns([2,1])
    
    with col1:
        st.markdown('<span style="font-size: 1.2rem;">✨</span> Innovation Title', unsafe_allow_html=True)
        title = st.text_input("", placeholder="e.g., Smart Wearable for Health Monitoring", label_visibility="collapsed")
    
    with col2:
        st.markdown('<span style="font-size: 1.2rem;">📂</span> Category', unsafe_allow_html=True)
        category = st.selectbox(
            "",
            ["Hardware","Software","Healthcare","BioTech","CleanTech","FinTech","AI/ML","Robotics"],
            label_visibility="collapsed"
        )
    
    st.markdown('<span style="font-size: 1.2rem;">💡</span> Innovation Description', unsafe_allow_html=True)
    desc = st.text_area("", height=150, 
                        placeholder="Describe your innovation in detail...",
                        label_visibility="collapsed")
    
    analyze = st.button("🚀 Analyze Innovation", use_container_width=True)
    
    st.markdown('</div>', unsafe_allow_html=True)


# ============================================================
# MAIN ANALYSIS
# ============================================================
if analyze:
    if not title.strip() or not desc.strip():
        st.markdown('<div class="warning-message">⚠ Please enter title and description.</div>', unsafe_allow_html=True)
        st.stop()

    with st.spinner("🔍 Scanning patents, research papers, products..."):
        retrieved = retrieve_sources(title, category, desc)

    with st.spinner("🧠 Running Explainable AI analysis..."):
        ai = analyze_innovation(title, category, desc, retrieved)

    if "error" in ai:
        st.markdown(f'<div class="error-message">❌ {ai["error"]}</div>', unsafe_allow_html=True)
        st.stop()
    
    # Calculate overall similarity
    overall_similarity_score = calculate_overall_similarity(
        retrieved.get("patents", []),
        retrieved.get("research", []),
        retrieved.get("ecommerce", [])
    )
    similarity_level, similarity_color = get_similarity_level(overall_similarity_score)
    
    # ========================================================
    # OVERALL SIMILARITY METRIC
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #38bdf8;">🎯 Overall Similarity Analysis</div>', unsafe_allow_html=True)
    
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.markdown(f"""
        <div class="similarity-card">
            <div class="similarity-score">{overall_similarity_score}/10</div>
            <div class="metric-label">Overall Similarity Score</div>
            <div style="margin-top:10px;">
                <span class="relevance-badge" style="background:{similarity_color}20; color:{similarity_color}">
                    {similarity_level} Similarity
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col2:
        st.markdown(f"""
        <div class="similarity-card">
            <div class="similarity-score">{ai.get('innovation_score', 0)}</div>
            <div class="metric-label">Innovation Score</div>
            <div style="margin-top:10px;">
                <span class="relevance-badge" style="background:#38bdf820; color:#38bdf8">
                    🎯 Target
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col3:
        st.markdown(f"""
        <div class="similarity-card">
            <div class="similarity-score">{ai.get('confidence', 0)}%</div>
            <div class="metric-label">AI Confidence</div>
            <div style="margin-top:10px;">
                <span class="relevance-badge" style="background:#a78bfa20; color:#a78bfa">
                    🤖 AI Trust
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with col4:
        novelty_color = "#34d399" if ai.get('novelty') == "High" else "#fbbf24" if ai.get('novelty') == "Medium" else "#f87171"
        st.markdown(f"""
        <div class="similarity-card">
            <div class="similarity-score">{ai.get('novelty', 'N/A')}</div>
            <div class="metric-label">Novelty Level</div>
            <div style="margin-top:10px;">
                <span class="relevance-badge" style="background:{novelty_color}20; color:{novelty_color}">
                    ✨ Unique
                </span>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # RETRIEVED SOURCES WITH RELEVANCE SCORES
    # ========================================================
    st.markdown(
        f'<div class="section-head" style="border-left-color: #a78bfa;">🔗 Retrieved Intelligence Sources</div>',
        unsafe_allow_html=True
    )
    
    tab1, tab2, tab3 = st.tabs([
        f"📑 Patents",
        f"📚 Research Papers",
        f"🛒 Market Products"
    ])
    
    # =========================
    # PATENTS TAB WITH RELEVANCE
    # =========================
    with tab1:
        patents = retrieved.get("patents", [])
        
        if patents:
            st.markdown(f'<p style="color:#38bdf8;">🎯 Found {len(patents)} relevant patents with relevance scores</p>', unsafe_allow_html=True)
            
            for i, item in enumerate(patents, 1):
                patent_id = item.get("patent_id", "N/A")
                relevance_score = item.get("relevance_score", 0)
                
                if relevance_score >= 70:
                    relevance_color = "#34d399"
                    relevance_text = "High Relevance"
                elif relevance_score >= 40:
                    relevance_color = "#fbbf24"
                    relevance_text = "Medium Relevance"
                else:
                    relevance_color = "#94a3b8"
                    relevance_text = "Low Relevance"
                
                st.markdown(f"""
                <div class="glass-card" style="border-left: 4px solid {relevance_color};">
                    <h4 style="color:#38bdf8; display:inline-block; font-size:1.3rem;">📄 {i}. {item['title']}</h4>
                    <span class="relevance-badge" style="background:{relevance_color}20; color:{relevance_color}">
                        {relevance_text}: {relevance_score}%
                    </span>
                    <p style="margin-top:12px;">
                        <span class="color-badge" style="background:#f472b6;"></span>
                        <b>Patent ID:</b> <code style="font-size:0.95rem; background:rgba(255,255,255,0.1); padding:2px 6px; border-radius:6px;">{patent_id}</code>
                    </p>
                    <p style="font-size:1rem; line-height:1.5; color:#cbd5e1;">{item.get('snippet', 'No description available')}</p>
                    <a href="{item['link']}" target="_blank" style="color:#38bdf8; text-decoration:none; font-weight:600;">🔗 View Patent on Official Database →</a>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="warning-message">🔍 No exact patent matches found. Try refining your search terms or check alternative patent databases.</div>', unsafe_allow_html=True)
    
    # =========================
    # RESEARCH TAB WITH RELEVANCE
    # =========================
    with tab2:
        research = retrieved.get("research", [])
        
        if research:
            st.markdown(f'<p style="color:#a78bfa;">📚 Found {len(research)} research papers with relevance scores</p>', unsafe_allow_html=True)
            
            for i, item in enumerate(research, 1):
                doi = item.get("doi", "N/A")
                relevance_score = item.get("relevance_score", 0)
                
                if relevance_score >= 70:
                    relevance_color = "#34d399"
                    relevance_text = "High Relevance"
                elif relevance_score >= 40:
                    relevance_color = "#fbbf24"
                    relevance_text = "Medium Relevance"
                else:
                    relevance_color = "#94a3b8"
                    relevance_text = "Low Relevance"
                
                st.markdown(f"""
                <div class="glass-card" style="border-left: 4px solid {relevance_color};">
                    <h4 style="color:#a78bfa; font-size:1.3rem;">📚 {i}. {item['title']}</h4>
                    <span class="relevance-badge" style="background:{relevance_color}20; color:{relevance_color}">
                        {relevance_text}: {relevance_score}%
                    </span>
                    <p style="margin-top:12px;">
                        <span class="color-badge" style="background:#34d399;"></span>
                        <b>DOI:</b> <code style="font-size:0.95rem; background:rgba(255,255,255,0.1); padding:2px 6px; border-radius:6px;">{doi}</code>
                    </p>
                    <p style="font-size:1rem; line-height:1.5; color:#cbd5e1;">{item.get('snippet', 'No abstract available')}</p>
                    <a href="{item['link']}" target="_blank" style="color:#a78bfa; text-decoration:none; font-weight:600;">🔗 View Research Paper →</a>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="warning-message">📚 No research papers found. Try searching on Google Scholar or arXiv.org</div>', unsafe_allow_html=True)
    
    # =========================
    # PRODUCTS TAB WITH RELEVANCE
    # =========================
    with tab3:
        products = retrieved.get("ecommerce", [])
        
        if products:
            st.markdown(f'<p style="color:#34d399;">🛒 Found {len(products)} related products with relevance scores</p>', unsafe_allow_html=True)
            
            for i, item in enumerate(products, 1):
                sku = item.get("sku", "N/A")
                relevance_score = item.get("relevance_score", 0)
                
                if relevance_score >= 70:
                    relevance_color = "#34d399"
                    relevance_text = "High Relevance"
                elif relevance_score >= 40:
                    relevance_color = "#fbbf24"
                    relevance_text = "Medium Relevance"
                else:
                    relevance_color = "#94a3b8"
                    relevance_text = "Low Relevance"
                
                st.markdown(f"""
                <div class="glass-card" style="border-left: 4px solid {relevance_color};">
                    <h4 style="color:#34d399; font-size:1.3rem;">🛒 {i}. {item['title']}</h4>
                    <span class="relevance-badge" style="background:{relevance_color}20; color:{relevance_color}">
                        {relevance_text}: {relevance_score}%
                    </span>
                    <p style="margin-top:12px;">
                        <span class="color-badge" style="background:#fbbf24;"></span>
                        <b>SKU/ASIN:</b> <code style="font-size:0.95rem; background:rgba(255,255,255,0.1); padding:2px 6px; border-radius:6px;">{sku}</code>
                    </p>
                    <p style="font-size:1rem; line-height:1.5; color:#cbd5e1;">{item.get('snippet', 'No product description available')}</p>
                    <a href="{item['link']}" target="_blank" style="color:#34d399; text-decoration:none; font-weight:600;">🔗 View Product →</a>
                </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown('<div class="success-message">✨ No product results found. Your innovation might be truly novel!</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # METRICS
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #f472b6;">📊 Innovation Metrics Dashboard</div>', unsafe_allow_html=True)
    
    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🏆 Innovation Score</div>
            <div class="metric-value">{ai['innovation_score']}/100</div>
            <div style="margin-top:8px;">
                <div style="background:rgba(56,189,248,0.2); height:6px; border-radius:3px; overflow:hidden;">
                    <div style="background:linear-gradient(90deg, #38bdf8, #a78bfa); width:{ai['innovation_score']}%; height:100%;"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with m2:
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🎯 AI Confidence</div>
            <div class="metric-value">{ai['confidence']}%</div>
            <div style="margin-top:8px;">
                <div style="background:rgba(167,139,250,0.2); height:6px; border-radius:3px; overflow:hidden;">
                    <div style="background:linear-gradient(90deg, #a78bfa, #f472b6); width:{ai['confidence']}%; height:100%;"></div>
                </div>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    with m3:
        similarity_map = {"Low": "🔴", "Medium": "🟡", "High": "🟢"}
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">🔄 Similarity Level</div>
            <div class="metric-value">{ai['similarity_level']}</div>
            <div style="margin-top:8px; font-size:1.5rem;">{similarity_map.get(ai['similarity_level'], '⚪')}</div>
        </div>
        """, unsafe_allow_html=True)
    
    with m4:
        novelty_icon = "🚀" if ai['novelty'] == "High" else "📊" if ai['novelty'] == "Medium" else "⚠️"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">💡 Novelty Status</div>
            <div class="metric-value">{ai['novelty']}</div>
            <div style="margin-top:8px; font-size:1.5rem;">{novelty_icon}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # AI SUMMARY
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #34d399;">🧠 Explainable AI Insights</div>', unsafe_allow_html=True)
    
    summary = ai.get("summary", {})
    
    sections = [
        ("🚀 Novelty Assessment", "Novelty Assessment", "#38bdf8"),
        ("🔍 Novelty Justification", "Novelty Justification", "#a78bfa"),
        ("🛠 Improvement Opportunities", "Improvement Opportunities", "#f472b6"),
        ("📈 Strategic Recommendations", "Strategic Recommendations", "#34d399"),
    ]
    
    for ui_title, key, color in sections:
        st.markdown(f"""
        <div class="glass-card" style="border-left: 4px solid {color};">
            <h3 style="color:{color};">{ui_title}</h3>
        """, unsafe_allow_html=True)
        
        points = summary.get(key, [])
        
        if points:
            for point in points:
                st.markdown(f"<p style='margin:10px 0; color:#cbd5e1;'>• {point}</p>", unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#94a3b8;">No insights available.</p>', unsafe_allow_html=True)
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # TECHNOLOGY ANALYSIS
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #fbbf24;">⚙ Technology Match Analysis</div>', unsafe_allow_html=True)
    
    tc1, tc2 = st.columns(2)
    
    with tc1:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:#34d399;">✅ Matched Technologies</h3>
        """, unsafe_allow_html=True)
        if ai.get("matched_tech"):
            for tech in ai["matched_tech"]:
                st.markdown(f"<p style='color:#34d399; margin:8px 0;'>✓ {tech}</p>", unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#94a3b8;">No matched technologies detected. Your solution might be unique!</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    with tc2:
        st.markdown("""
        <div class="glass-card">
            <h3 style="color:#f87171;">❌ Unique / Missing Technologies</h3>
        """, unsafe_allow_html=True)
        if ai.get("missing_tech"):
            for tech in ai["missing_tech"]:
                st.markdown(f"<p style='color:#f87171; margin:8px 0;'>✗ {tech}</p>", unsafe_allow_html=True)
        else:
            st.markdown('<p style="color:#34d399;">No missing technologies found. Comprehensive solution!</p>', unsafe_allow_html=True)
        st.markdown('</div>', unsafe_allow_html=True)
    
    # ========================================================
    # EXISTING COMPANIES
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #f472b6;">🏢 Existing Companies Using Similar Technology</div>', unsafe_allow_html=True)
    
    if ai.get("existing_companies"):
        cols = st.columns(3)
        company_colors = ["#38bdf8", "#a78bfa", "#f472b6", "#34d399", "#fbbf24", "#f87171"]
        for idx, company in enumerate(ai["existing_companies"]):
            with cols[idx % 3]:
                st.markdown(f"<p style='color:{company_colors[idx % len(company_colors)]}; margin:8px 0;'>🏢 {company}</p>", unsafe_allow_html=True)
    else:
        st.markdown('<div class="success-message">🎯 No matching companies identified. Potential market opportunity!</div>', unsafe_allow_html=True)
    
    # ========================================================
    # CITATIONS
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #94a3b8;">📚 Citations & References</div>', unsafe_allow_html=True)
    
    if ai.get("citations"):
        for cite in ai["citations"]:
            st.markdown(f"<p style='color:#cbd5e1; margin:8px 0;'>📖 {cite}</p>", unsafe_allow_html=True)
    else:
        st.markdown('<p style="color:#94a3b8;">No citations available.</p>', unsafe_allow_html=True)
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # CHARTS
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #38bdf8;">📈 Interactive Analytics Dashboard</div>', unsafe_allow_html=True)
    
    c1, c2, c3 = st.columns(3)
    
    with c1:
        st.plotly_chart(
            gauge_chart(ai["innovation_score"], "Innovation Score", "#38bdf8"),
            use_container_width=True
        )
    
    with c2:
        st.plotly_chart(
            gauge_chart(ai["confidence"], "Confidence Score", "#a78bfa"),
            use_container_width=True
        )
    
    with c3:
        st.plotly_chart(
            comparison_chart(ai),
            use_container_width=True
        )
    
    st.plotly_chart(
        radar_chart(
            ai.get("matched_tech", []),
            ai.get("missing_tech", [])
        ),
        use_container_width=True
    )
    
    st.markdown('<div class="divider"></div>', unsafe_allow_html=True)
    
    # ========================================================
    # PDF EXPORT
    # ========================================================
    st.markdown(f'<div class="section-head" style="border-left-color: #f472b6;">📄 Export Report</div>', unsafe_allow_html=True)
    
    pdf_file = generate_pdf(ai, title, category)
    
    col1, col2, col3 = st.columns([1,2,1])
    with col2:
        st.download_button(
            label="📄 Download Innovation Report PDF",
            data=pdf_file,
            file_name=f"innovation_report_{uuid.uuid4().hex[:6]}.pdf",
            mime="application/pdf",
            use_container_width=True
        )

# ============================================================
# EMPTY STATE
# ============================================================
else:
    st.markdown(f"""
    <div style="text-align:center; padding:2rem;">
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite;">🔍</span>
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite 0.5s;">🧠</span>
        <span style="font-size: 3rem; display: inline-block; animation: float 3s ease-in-out infinite 1s;">💡</span>
    </div>
    """, unsafe_allow_html=True)
    
    st.markdown("""
    <div class="glass-card" style="text-align:center;">
        <h3 style="color:#38bdf8; font-size:1.8rem;">🚀 Ready to Analyze Innovation</h3>
        <p style="color:#94a3b8; font-size:1.1rem;">
        Enter your innovation title and description above to begin AI-powered novelty analysis.
        </p>
        <div class="divider" style="margin: 1rem 0;"></div>
        <div style="display: flex; justify-content: center; gap: 2rem; flex-wrap: wrap;">
            <div><span style="color:#38bdf8;">📑</span> Patent Search</div>
            <div><span style="color:#a78bfa;">📚</span> Research Papers</div>
            <div><span style="color:#34d399;">🛒</span> Market Products</div>
            <div><span style="color:#f472b6;">🧠</span> AI Analysis</div>
        </div>
        <p style="color:#64748b; font-size:1rem; margin-top:1rem;">
        The system will search multiple databases to assess your innovation's uniqueness.
        </p>
    </div>
    """, unsafe_allow_html=True)