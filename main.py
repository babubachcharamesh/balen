import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import time
import base64
from PIL import Image
import requests
from io import BytesIO

# Page Configuration - MUST BE FIRST
st.set_page_config(
    page_title="Balen Shah | The Revolution",
    page_icon="🇳🇵",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Custom CSS with advanced styling, animations, and effects
st.html("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Orbitron:wght@400;700;900&family=Rajdhani:wght@300;500;700&display=swap');

    :root {
        --primary: #FF6B35;
        --secondary: #004E89;
        --accent: #FFD23F;
        --dark: #1A1A2E;
        --light: #EAEAEA;
    }

    .main {
        background: linear-gradient(135deg, #1A1A2E 0%, #16213E 50%, #0F3460 100%);
        color: #EAEAEA;
    }

    h1, h2, h3 {
        font-family: 'Orbitron', sans-serif !important;
        text-transform: uppercase;
        letter-spacing: 2px;
    }

    .hero-title {
        font-size: 5rem !important;
        background: linear-gradient(45deg, #FF6B35, #FFD23F, #FF6B35);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        animation: gradient 3s ease infinite;
        text-shadow: 0 0 30px rgba(255,107,53,0.5);
    }

    @keyframes gradient {
        0% { background-position: 0% 50%; }
        50% { background-position: 100% 50%; }
        100% { background-position: 0% 50%; }
    }

    .subtitle {
        font-family: 'Rajdhani', sans-serif;
        font-size: 1.5rem;
        color: #FFD23F;
        letter-spacing: 4px;
    }

    .card {
        background: rgba(255,255,255,0.05);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(255,255,255,0.1);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem 0;
        transition: all 0.3s ease;
        box-shadow: 0 8px 32px 0 rgba(0,0,0,0.37);
    }

    .card:hover {
        transform: translateY(-10px);
        box-shadow: 0 20px 60px rgba(255,107,53,0.3);
        border-color: #FF6B35;
    }

    .stat-card {
        background: linear-gradient(135deg, rgba(255,107,53,0.2), rgba(0,78,137,0.2));
        border-left: 5px solid #FF6B35;
    }

    .timeline-item {
        border-left: 3px solid #FFD23F;
        padding-left: 2rem;
        margin: 2rem 0;
        position: relative;
        transition: all 0.3s ease;
    }

    .timeline-item:hover {
        border-left-width: 6px;
        padding-left: 2.5rem;
        background: rgba(255,210,63,0.05);
    }

    .timeline-item::before {
        content: '';
        position: absolute;
        left: -8px;
        top: 0;
        width: 16px;
        height: 16px;
        background: #FF6B35;
        border-radius: 50%;
        box-shadow: 0 0 20px #FF6B35;
    }

    .year-badge {
        position: absolute;
        left: -15px;
        top: 0;
        background: #FFD23F;
        color: #1A1A2E;
        padding: 2px 10px;
        font-weight: bold;
        font-family: 'Orbitron', sans-serif;
        transform: rotate(-5deg);
    }

    .achievement-badge {
        background: linear-gradient(45deg, #FFD23F, #FF6B35);
        color: #1A1A2E;
        padding: 0.3rem 0.8rem;
        border-radius: 15px;
        font-size: 0.8rem;
        font-weight: bold;
        margin: 0.2rem;
        display: inline-block;
    }

    .quote-box {
        background: rgba(255,107,53,0.1);
        border-left: 5px solid #FF6B35;
        padding: 2rem;
        font-style: italic;
        font-size: 1.3rem;
        border-radius: 0 20px 20px 0;
        margin: 2rem 0;
        position: relative;
        overflow: hidden;
    }

    .quote-box::before {
        content: '"';
        font-size: 6rem;
        position: absolute;
        top: -20px;
        left: 10px;
        color: rgba(255,107,53,0.2);
        font-family: serif;
    }

    .metric-value {
        font-size: 3rem;
        font-weight: 900;
        background: linear-gradient(45deg, #FF6B35, #FFD23F);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-family: 'Orbitron', sans-serif;
    }

    .stButton>button {
        background: linear-gradient(45deg, #FF6B35, #FFD23F);
        color: #1A1A2E;
        border: none;
        padding: 1rem 2rem;
        border-radius: 30px;
        font-weight: bold;
        font-family: 'Orbitron', sans-serif;
        text-transform: uppercase;
        letter-spacing: 2px;
        transition: all 0.3s ease;
        width: 100%;
    }

    .stButton>button:hover {
        transform: scale(1.05);
        box-shadow: 0 10px 30px rgba(255,107,53,0.5);
    }

    .comparison-table {
        background: rgba(255,255,255,0.05);
        border-radius: 20px;
        overflow: hidden;
    }

    .comparison-table th {
        background: linear-gradient(45deg, #FF6B35, #004E89);
        padding: 1rem;
        text-align: left;
    }

    .comparison-table td {
        padding: 1rem;
        border-bottom: 1px solid rgba(255,255,255,0.1);
    }

    .progress-bar {
        height: 10px;
        background: rgba(255,255,255,0.1);
        border-radius: 10px;
        overflow: hidden;
        margin: 1rem 0;
    }

    .progress-fill {
        height: 100%;
        background: linear-gradient(90deg, #FF6B35, #FFD23F);
        border-radius: 10px;
        transition: width 2s ease;
    }

    .floating {
        animation: float 6s ease-in-out infinite;
    }

    @keyframes float {
        0% { transform: translateY(0px); }
        50% { transform: translateY(-20px); }
        100% { transform: translateY(0px); }
    }

    .glitch {
        position: relative;
        animation: glitch 2s infinite;
    }

    @keyframes glitch {
        0% { transform: translate(0); }
        20% { transform: translate(-2px, 2px); }
        40% { transform: translate(-2px, -2px); }
        60% { transform: translate(2px, 2px); }
        80% { transform: translate(2px, -2px); }
        100% { transform: translate(0); }
    }

    .pulse-ring {
        position: relative;
    }

    .pulse-ring::before {
        content: '';
        position: absolute;
        left: 50%;
        top: 50%;
        transform: translate(-50%, -50%);
        width: 100%;
        height: 100%;
        border-radius: 50%;
        border: 2px solid #FF6B35;
        animation: pulse 2s infinite;
    }

    @keyframes pulse {
        0% { transform: translate(-50%, -50%) scale(1); opacity: 1; }
        100% { transform: translate(-50%, -50%) scale(1.5); opacity: 0; }
    }

    .social-icon {
        font-size: 2rem;
        margin: 0 1rem;
        transition: all 0.3s ease;
        cursor: pointer;
    }

    .social-icon:hover {
        transform: scale(1.2) rotate(10deg);
        color: #FF6B35;
    }

    .hidden-content {
        max-height: 0;
        overflow: hidden;
        transition: max-height 0.5s ease;
    }

    .hidden-content.show {
        max-height: 1000px;
    }

    .parallax-bg {
        background-attachment: fixed;
        background-position: center;
        background-repeat: no-repeat;
        background-size: cover;
    }

    .neon-text {
        text-shadow: 0 0 10px #FF6B35, 0 0 20px #FF6B35, 0 0 30px #FF6B35;
    }

    .grid-pattern {
        background-image: linear-gradient(rgba(255,255,255,0.05) 1px, transparent 1px),
                          linear-gradient(90deg, rgba(255,255,255,0.05) 1px, transparent 1px);
        background-size: 50px 50px;
    }

    .audio-visualizer {
        display: flex;
        align-items: end;
        height: 50px;
        gap: 3px;
    }

    .audio-bar {
        width: 6px;
        background: linear-gradient(to top, #FF6B35, #FFD23F);
        border-radius: 3px;
        animation: equalizer 1s ease-in-out infinite;
    }

    @keyframes equalizer {
        0%, 100% { height: 20%; }
        50% { height: 100%; }
    }

    .sticky-nav {
        position: fixed;
        top: 0;
        left: 0;
        right: 0;
        background: rgba(26,26,46,0.95);
        backdrop-filter: blur(10px);
        z-index: 1000;
        padding: 1rem 2rem;
        border-bottom: 1px solid rgba(255,107,53,0.3);
    }

    .section-divider {
        height: 2px;
        background: linear-gradient(90deg, transparent, #FF6B35, #FFD23F, #FF6B35, transparent);
        margin: 4rem 0;
        border: none;
    }

    .tag-cloud {
        display: flex;
        flex-wrap: wrap;
        gap: 1rem;
        justify-content: center;
    }

    .tag {
        background: rgba(255,255,255,0.1);
        padding: 0.5rem 1rem;
        border-radius: 20px;
        font-size: 0.9rem;
        transition: all 0.3s ease;
        cursor: pointer;
    }

    .tag:hover {
        background: #FF6B35;
        transform: scale(1.1) rotate(-3deg);
    }

    .counter-box {
        text-align: center;
        padding: 2rem;
        background: rgba(0,0,0,0.3);
        border-radius: 20px;
        border: 1px solid rgba(255,107,53,0.3);
    }

    .live-indicator {
        display: inline-flex;
        align-items: center;
        gap: 0.5rem;
        color: #00FF88;
        font-weight: bold;
    }

    .live-dot {
        width: 10px;
        height: 10px;
        background: #00FF88;
        border-radius: 50%;
        animation: blink 1s infinite;
    }

    @keyframes blink {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.3; }
    }
""")

# Initialize session state for interactive features
if 'animation_triggered' not in st.session_state:
    st.session_state.animation_triggered = False
if 'selected_tab' not in st.session_state:
    st.session_state.selected_tab = "overview"
if 'scroll_position' not in st.session_state:
    st.session_state.scroll_position = 0

# Navigation with smooth scrolling
st.html("""
<div style="position: fixed; top: 0; left: 0; right: 0; background: rgba(26,26,46,0.95); backdrop-filter: blur(10px); z-index: 1000; padding: 1rem; border-bottom: 1px solid rgba(255,107,53,0.3);">
<div style="max-width: 1400px; margin: 0 auto; display: flex; justify-content: space-between; align-items: center;">
<div style="font-family: 'Orbitron', sans-serif; font-size: 1.5rem; color: #FF6B35; font-weight: bold;">
BALEN<span style="color: #FFD23F;">.NP</span>
</div>
<div style="display: flex; gap: 2rem;">
<a href="#hero" style="color: #EAEAEA; text-decoration: none; font-family: 'Rajdhani', sans-serif; font-weight: 500;">Home</a>
<a href="#journey" style="color: #EAEAEA; text-decoration: none; font-family: 'Rajdhani', sans-serif; font-weight: 500;">Journey</a>
<a href="#achievements" style="color: #EAEAEA; text-decoration: none; font-family: 'Rajdhani', sans-serif; font-weight: 500;">Impact</a>
<a href="#election" style="color: #EAEAEA; text-decoration: none; font-family: 'Rajdhani', sans-serif; font-weight: 500;">2026 Victory</a>
<a href="#multimedia" style="color: #EAEAEA; text-decoration: none; font-family: 'Rajdhani', sans-serif; font-weight: 500;">Multimedia</a>
</div>
</div>
</div>
<div style="height: 80px;"></div>
""")

# HERO SECTION with particle effect background
st.html('<div id="hero"></div>')
hero_col1, hero_col2 = st.columns([2, 1])

with hero_col1:
    st.html("""
<div style="padding: 3rem 0;">
<div class="live-indicator" style="margin-bottom: 1rem;">
<div class="live-dot"></div>
<span>PRIME MINISTER ELECT 2026</span>
</div>
<h1 class="hero-title glitch">BALENDRA<br>SHAH</h1>
<p class="subtitle">The Voice of New Nepal</p>
<p style="font-size: 1.2rem; line-height: 1.8; margin: 2rem 0; font-family: 'Rajdhani', sans-serif;">
From underground rapper to Mayor of Kathmandu, and now poised to become Nepal's <strong>youngest Prime Minister</strong> 
and <strong>first Madhesi leader</strong> to hold the office. A revolution led by Gen Z, for Gen Z.
</p>
<div style="display: flex; gap: 1rem; margin-top: 2rem;">
<div class="counter-box" style="flex: 1;">
<div class="metric-value">35</div>
<div style="color: #FFD23F;">Years Old</div>
</div>
<div class="counter-box" style="flex: 1;">
<div class="metric-value">125</div>
<div style="color: #FFD23F;">Seats Won</div>
</div>
<div class="counter-box" style="flex: 1;">
<div class="metric-value">68K+</div>
<div style="color: #FFD23F;">Victory Margin</div>
</div>
</div>
</div>
""")

with hero_col2:
    # Animated profile visualization using Plotly
    fig = go.Figure()

    # Create animated rings
    theta = np.linspace(0, 2*np.pi, 100)
    for i in range(3):
        r = 0.8 + i * 0.15
        x = r * np.cos(theta + i * np.pi/3)
        y = r * np.sin(theta + i * np.pi/3)
        # Define colors for the rings
        colors_rgb = ['255,107,53', '255,210,63', '0,78,137']

        fig.add_trace(go.Scatter(
            x=x, y=y,
            mode='lines',
            line=dict(color=['#FF6B35', '#FFD23F', '#004E89'][i], width=3),
            fill='toself',
            fillcolor=f'rgba({colors_rgb[i]},0.1)',
            showlegend=False,
            hoverinfo='skip'
        ))

    fig.add_trace(go.Scatter(
        x=[0], y=[0],
        mode='markers+text',
        marker=dict(size=80, color='#FF6B35', symbol='circle'),
        text=['BS'],
        textposition='middle center',
        textfont=dict(size=30, color='white', family='Orbitron'),
        showlegend=False
    ))

    fig.update_layout(
        showlegend=False,
        paper_bgcolor='rgba(0,0,0,0)',
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        yaxis=dict(showgrid=False, showticklabels=False, zeroline=False),
        height=400,
        margin=dict(l=0, r=0, t=0, b=0)
    )

    st.plotly_chart(fig, use_container_width=True)

    # Official Music Video: Nepal Haseko
    st.video("https://www.youtube.com/watch?v=lCJRnlXy6SM")
    st.html("""
    <p style="text-align: center; color: #FFD23F; font-family: 'Orbitron'; margin-top: 1rem;">
        ♪ NOW PLAYING: NEPAL HASEKO (OFFICIAL VIDEO) ♪
    </p>
    """)

st.html('<div class="section-divider"></div>')

# QUICK STATS DASHBOARD
st.markdown("## 🚀 THE BALEN EFFECT")
stats_cols = st.columns(4)

with stats_cols[0]:
    st.html("""
<div class="card stat-card">
<div style="font-size: 0.9rem; color: #FFD23F; margin-bottom: 0.5rem;">VICTORY MARGIN</div>
<div class="metric-value">49,614</div>
<div style="font-size: 0.8rem; opacity: 0.8;">Votes over KP Sharma Oli</div>
<div class="progress-bar">
<div class="progress-fill" style="width: 78%;"></div>
</div>
</div>
""")

with stats_cols[1]:
    st.html("""
<div class="card stat-card">
<div style="font-size: 0.9rem; color: #FFD23F; margin-bottom: 0.5rem;">RSP SEATS</div>
<div class="metric-value">125/165</div>
<div style="font-size: 0.8rem; opacity: 0.8;">Direct election seats</div>
<div class="progress-bar">
<div class="progress-fill" style="width: 75%;"></div>
</div>
</div>
""")

with stats_cols[2]:
    st.html("""
<div class="card stat-card">
<div style="font-size: 0.9rem; color: #FFD23F; margin-bottom: 0.5rem;">YOUTH VOTE</div>
<div class="metric-value">60%</div>
<div style="font-size: 0.8rem; opacity: 0.8;">Voter turnout 2026</div>
<div class="progress-bar">
<div class="progress-fill" style="width: 60%;"></div>
</div>
</div>
""")

with stats_cols[3]:
    st.html("""
<div class="card stat-card">
<div style="font-size: 0.9rem; color: #FFD23F; margin-bottom: 0.5rem;">WOMEN MPs</div>
<div class="metric-value">13</div>
<div style="font-size: 0.8rem; opacity: 0.8;">From RSP (of 16 fielded)</div>
<div class="progress-bar">
<div class="progress-fill" style="width: 81%;"></div>
</div>
</div>
""")

st.html('<div class="section-divider"></div>')

# INTERACTIVE TIMELINE
st.html('<div id="journey"></div>')
st.markdown("## ⏱️ THE JOURNEY: From Beats to Ballots")

timeline_data = [
    {
        "year": "1990",
        "title": "Born in Kathmandu",
        "desc": "Born April 27, 1990, to a Maithili-speaking Madheshi family with Buddhist roots. Family originally from Mahottari District.",
        "icon": "👶",
        "achievements": ["Kathmandu Native", "Madhesi Heritage"]
    },
    {
        "year": "2012",
        "title": "Engineering & Early Rap",
        "desc": "Completed Civil Engineering from Himalayan Whitehouse International College. Started rapping in 2012, addressing social issues.",
        "icon": "🎓",
        "achievements": ["Civil Engineering Degree", "Started Rap Career"]
    },
    {
        "year": "2013",
        "title": "Raw Barz Champion",
        "desc": "Won the popular YouTube battle rap series 'Raw Barz', gaining national recognition for sharp lyrics against corruption.",
        "icon": "🏆",
        "achievements": ["Raw Barz Winner", "National Recognition"]
    },
    {
        "year": "2015-2021",
        "title": "Structural Engineer & Artist",
        "desc": "Earned Master's in Structural Engineering from Visvesvaraya Technological University, India. Continued music with hits like 'Balidan'.",
        "icon": "🏗️",
        "achievements": ["Masters Degree", "Balidan Hit Song"]
    },
    {
        "year": "2022",
        "title": "Mayor of Kathmandu",
        "desc": "Elected as first independent Mayor of Kathmandu in May 2022. Shocked political establishment with landslide victory.",
        "icon": "🗳️",
        "achievements": ["Historic Independent Win", "Mayor of Capital"]
    },
    {
        "year": "2022-2026",
        "title": "Transformative Mayor",
        "desc": "Implemented aggressive urban reforms: waste management, anti-encroachment drives, road expansion, and digital governance.",
        "icon": "🏛️",
        "achievements": ["Cleaned Kathmandu", "Built Infrastructure", "Digital Reforms"]
    },
    {
        "year": "2025",
        "title": "Gen-Z Revolution",
        "desc": "Youth protests toppled KP Sharma Oli government. Balen's song 'Nepal Haseko' became protest anthem with 10M+ views.",
        "icon": "✊",
        "achievements": ["Protest Anthem", "Youth Movement Leader"]
    },
    {
        "year": "2026",
        "title": "Prime Minister Elect",
        "desc": "Led RSP to historic victory with 124 seats. Defeated four-time PM Oli by 49,614 votes. Set to be youngest PM and first Madhesi leader.",
        "icon": "👑",
        "achievements": ["Landslide Victory", "Historic Mandate", "New Nepal"]
    }
]

for item in timeline_data:
    with st.container():
        st.html(f"""
<div class="timeline-item">
<div class="year-badge">{item['year']}</div>
<h3 style="color: #FFD23F; margin: 0.5rem 0;">{item['icon']} {item['title']}</h3>
<p style="font-size: 1.1rem; line-height: 1.6; margin: 0.5rem 0;">{item['desc']}</p>
<div style="margin-top: 1rem;">
{''.join([f'<span class="achievement-badge">{ach}</span>' for ach in item['achievements']])}
</div>
</div>
""")

st.html('<div class="section-divider"></div>')

# MAYORAL ACHIEVEMENTS DETAILED
st.html('<div id="achievements"></div>')
st.markdown("## 🏗️ MAYORAL TRANSFORMATION: Kathmandu Reborn")

# Create tabs for different achievement categories
tabs = st.tabs(["🧹 Urban Cleanup", "🛣️ Infrastructure", "🏛️ Governance", "⚡ Impact Metrics"])

with tabs[0]:
    col1, col2 = st.columns([3, 2])
    with col1:
        st.html("""
<div class="card">
<h3 style="color: #FF6B35;">The Great Cleanup</h3>
<ul style="font-size: 1.1rem; line-height: 2;">
<li><strong>Waste Management Revolution:</strong> Cleared decades-old garbage piles from city streets</li>
<li><strong>Regular Collection:</strong> Established consistent waste pickup schedules across all 32 wards</li>
<li><strong>Landfill Crisis Management:</strong> Addressed Sisdol-Bancharedanda landfill issues</li>
<li><strong>River Cleaning:</strong> Removed tons of waste from Bagmati River and tributaries</li>
<li><strong>Public Toilets:</strong> Constructed modern public toilets in high-traffic areas</li>
</ul>
</div>
""")

    with col2:
        # Waste reduction visualization
        waste_data = pd.DataFrame({
            'Month': ['Jan 2023', 'Jun 2023', 'Jan 2024', 'Jun 2024', 'Jan 2025'],
            'Waste Collected (tons)': [1200, 2800, 3500, 4200, 4800],
            'Recycling Rate (%)': [5, 12, 18, 25, 32]
        })

        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=waste_data['Month'],
            y=waste_data['Waste Collected (tons)'],
            name='Waste Collected',
            marker_color='#FF6B35'
        ))
        fig.add_trace(go.Scatter(
            x=waste_data['Month'],
            y=waste_data['Recycling Rate (%)'] * 100,  # Scale for visibility
            name='Recycling Rate (x100)',
            mode='lines+markers',
            line=dict(color='#FFD23F', width=3),
            yaxis='y2'
        ))

        fig.update_layout(
            title='Waste Management Progress',
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)',
            font=dict(color='white'),
            yaxis=dict(title='Tons', gridcolor='rgba(255,255,255,0.1)'),
            yaxis2=dict(title='Recycling %', overlaying='y', side='right', gridcolor='rgba(255,255,255,0.1)'),
            legend=dict(orientation='h', yanchor='bottom', y=1.02)
        )
        st.plotly_chart(fig, use_container_width=True)

with tabs[1]:
    col1, col2 = st.columns(2)

    with col1:
        st.html("""
<div class="card">
<h3 style="color: #FF6B35;">Road & Bridge Infrastructure</h3>
<div style="margin: 1rem 0;">
<div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
<span>Koteshwor-Kalanki Road Widening</span>
<span style="color: #00FF88;">✓ Completed</span>
</div>
<div class="progress-bar"><div class="progress-fill" style="width: 100%;"></div></div>
</div>
<div style="margin: 1rem 0;">
<div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
<span>Dhumbarahi-Baluwatar Bridge</span>
<span style="color: #00FF88;">✓ Completed</span>
</div>
<div class="progress-bar"><div class="progress-fill" style="width: 100%;"></div></div>
</div>
<div style="margin: 1rem 0;">
<div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
<span>Stormwater Drainage Systems</span>
<span style="color: #FFD23F;">85% Done</span>
</div>
<div class="progress-bar"><div class="progress-fill" style="width: 85%;"></div></div>
</div>
<div style="margin: 1rem 0;">
<div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
<span>LED Street Lighting</span>
<span style="color: #00FF88;">✓ Completed</span>
</div>
<div class="progress-bar"><div class="progress-fill" style="width: 100%;"></div></div>
</div>
</div>
""")

    with col2:
        st.html("""
<div class="card">
<h3 style="color: #FF6B35;">Anti-Encroachment Drive</h3>
<ul style="font-size: 1rem; line-height: 1.8;">
<li>🏗️ <strong>Illegal Structures Demolished:</strong> 500+ buildings on public land</li>
<li>🛕 <strong>Religious Structures:</strong> Removed illegal temple encroachments</li>
<li>🚶 <strong>Sidewalk Restoration:</strong> Cleared 50+ km of pedestrian walkways</li>
<li>🏞️ <strong>Public Land Recovery:</strong> 200+ ropani reclaimed</li>
<li>🚫 <strong>Parking Removal:</strong> Eliminated sidewalk parking in core areas</li>
</ul>
<div style="background: rgba(255,107,53,0.2); padding: 1rem; border-radius: 10px; margin-top: 1rem;">
<strong style="color: #FFD23F;">Controversy:</strong> Heavy-handed approach criticized for lacking rehabilitation plans for squatters and street vendors.
</div>
</div>
""")

with tabs[2]:
    st.html("""
<div class="grid-pattern" style="padding: 2rem; border-radius: 20px;">
<div style="display: grid; grid-template-columns: repeat(auto-fit, minmax(300px, 1fr)); gap: 1.5rem;">
<div class="card">
<h4>💻 Digital Transformation</h4>
<ul>
<li>Online tax payment system launched</li>
<li>Digital building permit processing</li>
<li>Transparent online budget publication</li>
<li>E-governance at ward offices</li>
</ul>
</div>
<div class="card">
<h4>💰 Revenue Revolution</h4>
<ul>
<li>Increased municipal revenue by 40%</li>
<li>Reduced tax leakage through digitization</li>
<li>Property tax reform implemented</li>
<li>Transparent financial reporting</li>
</ul>
</div>
<div class="card">
<h4>👥 Decentralization</h4>
<ul>
<li>Strengthened 32 ward offices</li>
<li>Local service delivery improvement</li>
<li>Ward-level budget autonomy</li>
<li>Community participation programs</li>
</ul>
</div>
<div class="card">
<h4>🌳 Green Initiatives</h4>
<ul>
<li>Public park renovations</li>
<li>Tree plantation drives</li>
<li>Heritage site conservation</li>
<li>Green building incentives</li>
</ul>
</div>
</div>
</div>
""")

with tabs[3]:
    # Impact metrics with gauges
    metrics = {
        'Waste Collection Efficiency': 85,
        'Revenue Increase': 40,
        'Road Expansion': 65,
        'Digital Services': 90,
        'Public Satisfaction': 78
    }

    cols = st.columns(len(metrics))
    for idx, (metric, value) in enumerate(metrics.items()):
        with cols[idx]:
            fig = go.Figure(go.Indicator(
                mode="gauge+number",
                value=value,
                domain={'x': [0, 1], 'y': [0, 1]},
                title={'text': metric, 'font': {'size': 14, 'color': 'white'}},
                gauge={
                    'axis': {'range': [None, 100], 'tickcolor': "white"},
                    'bar': {'color': "#FF6B35"},
                    'bgcolor': "rgba(255,255,255,0.1)",
                    'borderwidth': 2,
                    'bordercolor': "gray",
                    'steps': [
                        {'range': [0, 50], 'color': 'rgba(255,0,0,0.2)'},
                        {'range': [50, 75], 'color': 'rgba(255,255,0,0.2)'},
                        {'range': [75, 100], 'color': 'rgba(0,255,0,0.2)'}
                    ],
                    'threshold': {
                        'line': {'color': "red", 'width': 4},
                        'thickness': 0.75,
                        'value': 90
                    }
                }
            ))
            fig.update_layout(
                paper_bgcolor='rgba(0,0,0,0)',
                height=250,
                margin=dict(l=20, r=20, t=50, b=20)
            )
            st.plotly_chart(fig, use_container_width=True)

st.html('<div class="section-divider"></div>')

# 2026 ELECTION LANDSLIDE
st.html('<div id="election"></div>')
st.markdown("## 🗳️ 2026 EARTHQUAKE: The Political Reset")

col1, col2 = st.columns([2, 3])

with col1:
    st.html("""
<div class="card" style="background: linear-gradient(135deg, rgba(255,107,53,0.3), rgba(0,78,137,0.3));">
<h2 style="color: #FFD23F; text-align: center;">JHAPA-5 RESULTS</h2>
<div style="text-align: center; margin: 2rem 0;">
<div style="font-size: 4rem; font-weight: bold; color: #FF6B35;">68,348</div>
<div style="font-size: 1.2rem;">Balendra Shah (RSP)</div>
</div>
<div style="text-align: center; margin: 2rem 0; opacity: 0.7;">
<div style="font-size: 3rem; font-weight: bold;">18,734</div>
<div style="font-size: 1rem;">K.P. Sharma Oli (CPN-UML)</div>
</div>
<div style="background: #FFD23F; color: #1A1A2E; padding: 1rem; border-radius: 10px; text-align: center; font-weight: bold;">
MARGIN: 49,614 VOTES (72.6%)
</div>
</div>
<div class="quote-box">
"We want him to lead a new revolution focused on youth power, new thinking and new reforms."
<div style="text-align: right; margin-top: 1rem; font-size: 0.9rem; color: #FFD23F;">
— Shubha Khadgi, 24, Kathmandu Voter
</div>
</div>
""")

with col2:
    # Election results visualization
    election_data = pd.DataFrame({
        'Party': ['RSP', 'Nepali Congress', 'CPN-UML', 'NCP', 'Others'],
        'Seats': [125, 17, 8, 7, 9],
        'Color': ['#FF6B35', '#004E89', '#DC143C', '#8B0000', '#666666']
    })

    fig = px.pie(
        election_data,
        values='Seats',
        names='Party',
        color='Party',
        color_discrete_map={
            'RSP': '#FF6B35',
            'Nepali Congress': '#004E89',
            'CPN-UML': '#DC143C',
            'NCP': '#8B0000',
            'Others': '#666666'
        },
        hole=0.4
    )

    fig.update_traces(
        textposition='inside',
        textinfo='label+percent',
        textfont_size=14,
        marker=dict(line=dict(color='#1A1A2E', width=2))
    )

    fig.update_layout(
        title={
            'text': 'House of Representatives Distribution (165 Direct Seats)',
            'font': {'size': 20, 'color': 'white', 'family': 'Orbitron'},
            'x': 0.5
        },
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        showlegend=False,
        height=500,
        annotations=[dict(
            text='RSP<br>DOMINANCE',
            x=0.5, y=0.5,
            font_size=20,
            font_family='Orbitron',
            font_color='#FFD23F',
            showarrow=False
        )]
    )

    st.plotly_chart(fig, use_container_width=True)

# Major upsets table
st.markdown("### 💥 The Old Guard Falls")
upsets_data = pd.DataFrame({
    'Defeated Leader': [
        'K.P. Sharma Oli',
        'Gagan Thapa',
        'Shekhar Koirala',
        'Bimalendra Nidhi',
        'Shankar Pokharel',
        'Bishnu Paudel',
        'Upendra Yadav',
        'Devraj Ghimire',
        'Mahesh Basnet'
    ],
    'Party': ['CPN-UML', 'NC', 'NC', 'NC', 'CPN-UML', 'CPN-UML', 'JSP','CPN-UML', 'CPN-UML'],
    'Position': [
        '4-time PM, Party Chairman',
        'NC President, PM Candidate',
        'Senior NC Leader',
        'Senior NC Leader',
        'UML General Secretary',
        'UML Vice President',
        'Madhesh Leader',
        'Chairman of Parliament',
        'Secretary of CPN-UML'
    ],
    'Defeated By': [
        'Balen Shah (RSP)',
        'Amaresh Singh (RSP)',
        'Rubina Acharya (RSP)',
        'Manish Jha (RSP)',
        'Bipin Kumar Acharya (RSP)',
        'Sulabh Kharel (RSP)',
        'Amar Kant Chaudhary (RSP)',
        'Indira Rana Magar (RSP)',
        'Rajiv Khatri (RSP)'
    ]
})

st.html(f"""
<style>
    .upset-table {{
        width: 100%;
        border-collapse: collapse;
        margin: 2rem 0;
        font-family: 'Rajdhani', sans-serif;
    }}
    .upset-table th {{
        background: #FF6B35;
        color: white;
        padding: 1rem;
        text-align: left;
    }}
    .upset-table td {{
        padding: 1rem;
        border-bottom: 1px solid rgba(255,255,255,0.1);
        background: rgba(255,255,255,0.05);
    }}
    .upset-table tr:hover td {{
        background: rgba(255,107,53,0.2);
    }}
</style>
<table class="upset-table">
    <tr>
        <th>Defeated Leader</th>
        <th>Party</th>
        <th>Previous Position</th>
        <th>Defeated By</th>
    </tr>
{"".join([f"<tr><td><strong>{row['Defeated Leader']}</strong></td><td>{row['Party']}</td><td>{row['Position']}</td><td style='color: #FFD23F;'>{row['Defeated By']}</td></tr>" for _, row in upsets_data.iterrows()])}
</table>
""")

st.html('<div class="section-divider"></div>')

# MULTIMEDIA ARCHIVE SECTION
st.html('<div id="multimedia"></div>')
st.markdown("## 🎬 MULTIMEDIA ARCHIVE: The Cultural Impact")

multi_tabs = st.tabs(["🎵 Popular Music", "🎙️ Interviews", "📢 Key Speeches"])

with multi_tabs[0]:
    # Row 1: Music
    m1_col1, m1_col2 = st.columns(2)
    with m1_col1:
        st.video("https://www.youtube.com/watch?v=VZfKqojCmeg")
        st.html('<p style="text-align: center; color: #FF6B35; font-family: \'Orbitron\';">BALIDAN (OFFICIAL MUSIC VIDEO)</p>')
    with m1_col2:
        st.video("https://www.youtube.com/watch?v=cQb4UxF7DL8")
        st.html('<p style="text-align: center; color: #FF6B35; font-family: \'Orbitron\';">AAM NEPALI BUWA (2024 REMAKE)</p>')

    # Row 2: Music
    m2_col1, m2_col2 = st.columns(2)
    with m2_col1:
        st.video("https://www.youtube.com/watch?v=qrNRYmDkDbQ")
        st.html('<p style="text-align: center; color: #FF6B35; font-family: \'Orbitron\';">LOCAL THITO (OFFICIAL VIDEO)</p>')
    with m2_col2:
        st.video("https://www.youtube.com/watch?v=5XkszPOC2Dg")
        st.html('<p style="text-align: center; color: #FF6B35; font-family: \'Orbitron\';">MARPHA KO MADIRA (FT. SWACHIT SHAKYA)</p>')

    # Row 3: Music (Center-aligned)
    m3_col1, m3_col2, m3_col3 = st.columns([1, 2, 1])
    with m3_col2:
        st.video("https://www.youtube.com/watch?v=1M_14H8Z87Y")
        st.html('<p style="text-align: center; color: #FF6B35; font-family: \'Orbitron\';">MAN YO UDYO (OFFICIAL VIDEO)</p>')

with multi_tabs[1]:
    # Row 1: Interviews
    i1_col1, i1_col2 = st.columns(2)
    with i1_col1:
        st.video("https://www.youtube.com/watch?v=UQBWAuoppkw")
        st.html('<p style="text-align: center; color: #FFD23F; font-family: \'Orbitron\';">ON AIR WITH SANJAY #114</p>')
    with i1_col2:
        st.video("https://www.youtube.com/watch?v=K_I9S-R0H6U")
        st.html('<p style="text-align: center; color: #FFD23F; font-family: \'Orbitron\';">PARADYGM PODCAST #025</p>')

    # Row 2: Interviews
    i2_col1, i2_col2 = st.columns(2)
    with i2_col1:
        st.video("https://www.youtube.com/watch?v=_r8eL5hY_yE")
        st.html('<p style="text-align: center; color: #FFD23F; font-family: \'Orbitron\';">MO OF EVERYTHING INTERVIEW</p>')
    with i2_col2:
        st.video("https://www.youtube.com/watch?v=W-4kE0x501o")
        st.html('<p style="text-align: center; color: #FFD23F; font-family: \'Orbitron\';">BHUSAN DAHAL ON BALEN SHAH</p>')

with multi_tabs[2]:
    # Row 1: Speeches
    s1_col1, s1_col2 = st.columns(2)
    with s1_col1:
        st.video("https://www.youtube.com/watch?v=-rNDnlSICJI")
        st.html('<p style="text-align: center; color: #00FF88; font-family: \'Orbitron\';">JANAKPUR DECLARATION (MAITHILI)</p>')
    with s1_col2:
        st.video("https://www.youtube.com/watch?v=5Vv0F0z4v7g")
        st.html('<p style="text-align: center; color: #00FF88; font-family: \'Orbitron\';">KATHMANDU MAYOR VICTORY SPEECH</p>')

    # Row 2: Speeches
    s2_col1, s2_col2 = st.columns(2)
    with s2_col1:
        st.video("https://www.youtube.com/watch?v=3wJ0Z9z5oP0")
        st.html('<p style="text-align: center; color: #00FF88; font-family: \'Orbitron\';">DHANGADHI REVOLUTION SPEECH</p>')
    with s2_col2:
        st.video("https://www.youtube.com/watch?v=lCJRnlXy6SM")
        st.html('<p style="text-align: center; color: #00FF88; font-family: \'Orbitron\';">NEPAL HASEKO (ANTHEM PERFORMANCE)</p>')

st.html('<div class="section-divider"></div>')

# MUSIC CAREER SECTION
st.markdown("## 🎵 The Sound of Revolution")

music_col1, music_col2 = st.columns([1, 2])

with music_col1:
        st.html("""
<div class="card floating">
<h3 style="color: #FFD23F; text-align: center;">DISCOGRAPHY</h3>
<div style="margin: 1.5rem 0;">
<div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem; border-left: 4px solid #FF6B35;">
<div style="font-weight: bold; color: #FF6B35;">Nepal Haseko (2025)</div>
<div style="font-size: 0.9rem; opacity: 0.8;">Protest Anthem • 10M+ Views</div>
</div>
<div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem; border-left: 4px solid #FFD23F;">
<div style="font-weight: bold; color: #FFD23F;">Balidan (Sacrifice)</div>
<div style="font-size: 0.9rem; opacity: 0.8;">Anti-Corruption Hit</div>
</div>
<div style="background: rgba(255,255,255,0.1); padding: 1rem; border-radius: 10px; margin-bottom: 1rem; border-left: 4px solid #004E89;">
<div style="font-weight: bold; color: #004E89;">Raw Barz Battles</div>
<div style="font-size: 0.9rem; opacity: 0.8;">2013 Champion</div>
</div>
</div>
</div>
""")

with music_col2:
    # Lyrics analysis word cloud simulation
    st.html("""
<div class="card">
<h3 style="color: #FF6B35; margin-bottom: 1rem;">LYRICS THEMES</h3>
<div class="tag-cloud">
<span class="tag" style="font-size: 1.5rem; color: #FF6B35;">CORRUPTION</span>
<span class="tag" style="font-size: 1.3rem; color: #FFD23F;">YOUTH POWER</span>
<span class="tag" style="font-size: 1.4rem; color: #00FF88;">REVOLUTION</span>
<span class="tag" style="font-size: 1.2rem; color: #FF6B35;">NEPAL</span>
<span class="tag" style="font-size: 1.1rem; color: #FFD23F;">CHANGE</span>
<span class="tag" style="font-size: 1.3rem; color: #00FF88;">JUSTICE</span>
<span class="tag" style="font-size: 1.0rem; color: #FF6B35;">POLITICS</span>
<span class="tag" style="font-size: 1.2rem; color: #FFD23F;">DREAMS</span>
<span class="tag" style="font-size: 1.4rem; color: #00FF88;">RESISTANCE</span>
<span class="tag" style="font-size: 1.1rem; color: #FF6B35;">FREEDOM</span>
<span class="tag" style="font-size: 1.3rem; color: #FFD23F;">FUTURE</span>
<span class="tag" style="font-size: 1.2rem; color: #00FF88;">UNITY</span>
</div>
<div style="margin-top: 2rem; padding: 1rem; background: rgba(0,0,0,0.3); border-radius: 10px;">
<p style="font-style: italic; text-align: center; font-size: 1.1rem;">
"Music was my weapon against injustice before politics became my battlefield."
</p>
</div>
</div>
""")

st.html('<div class="section-divider"></div>')

# IDENTITY & REPRESENTATION
st.markdown("## 🙏 Identity: Son of Madhesh")

id_col1, id_col2 = st.columns(2)

with id_col1:
    st.html("""
<div class="card">
<h3 style="color: #FFD23F;">Breaking Barriers</h3>
<p style="font-size: 1.1rem; line-height: 1.8;">
Balen Shah represents a historic milestone as the <strong>first Madhesi leader</strong> set to become Prime Minister
of Nepal. The Madhesi community, comprising roughly one-third of Nepal's population from the southern Terai plains,
has long been marginalized in the country's power structure dominated by hill elites.
</p>
<div style="background: rgba(255,107,53,0.2); padding: 1rem; border-radius: 10px; margin-top: 1rem;">
<strong style="color: #FF6B35;">Historic Significance:</strong><br>
• First Madhesi PM<br>
• Youngest PM in parliamentary history<br>
• First independent to reach top office<br>
• Gen Z leadership representation
</div>
</div>
""")

with id_col2:
    # Demographics visualization
    demo_data = pd.DataFrame({
        'Community': ['Hill Brahmin/Chhetri', 'Madhesi', 'Janajati', 'Dalit', 'Muslim', 'Others'],
        'Population %': [31, 33, 28, 5, 2, 1],
        'Previous PMs': [45, 0, 8, 0, 0, 0]
    })

    fig = make_subplots(rows=1, cols=2, specs=[[{'type':'domain'}, {'type':'domain'}]],
                        subplot_titles=('Population Share', 'Previous Prime Ministers'))

    fig.add_trace(go.Pie(
        labels=demo_data['Community'],
        values=demo_data['Population %'],
        hole=.3,
        marker_colors=['#004E89', '#FF6B35', '#FFD23F', '#00FF88', '#DC143C', '#666666'],
        name="Population"
    ), row=1, col=1)

    fig.add_trace(go.Pie(
        labels=demo_data['Community'],
        values=demo_data['Previous PMs'],
        hole=.3,
        marker_colors=['#004E89', '#FF6B35', '#FFD23F', '#00FF88', '#DC143C', '#666666'],
        name="PMs"
    ), row=1, col=2)

    fig.update_layout(
        title_text="Representation Gap in Nepali Politics",
        paper_bgcolor='rgba(0,0,0,0)',
        font=dict(color='white'),
        height=400,
        showlegend=False
    )

    st.plotly_chart(fig, use_container_width=True)

st.html('<div class="section-divider"></div>')

# FUTURE OUTLOOK
st.markdown("## 🔮 The New Nepal: Challenges Ahead")

challenges = st.columns(4)
challenge_data = [
    ("🏛️", "Governance", "Delivering on anti-corruption promises with limited institutional support"),
    ("🌏", "Geopolitics", "Balancing relations with India and China while maintaining independence"),
    ("💰", "Economy", "Addressing youth unemployment and economic stagnation"),
    ("⚖️", "Justice", "Implementing Gen-Z protest commission recommendations")
]

for idx, (icon, title, desc) in enumerate(challenge_data):
    with challenges[idx]:
        st.html(f"""
<div class="card" style="text-align: center; height: 250px;">
<div style="font-size: 3rem; margin-bottom: 1rem;">{icon}</div>
<h4 style="color: #FF6B35;">{title}</h4>
<p style="font-size: 0.9rem; opacity: 0.9;">{desc}</p>
</div>
""")

# Interactive poll
st.markdown("### 📊 What should be Balen's top priority as PM?")
priority = st.radio(
    "Select your priority:",
    ["Anti-Corruption Drive", "Economic Reform", "Education & Health", "Infrastructure", "Foreign Policy"],
    horizontal=True,
    label_visibility="collapsed"
)

if st.button("🗳️ SUBMIT VOTE", use_container_width=True):
    st.balloons()
    st.success(f"Thank you for voting! You selected: **{priority}**")
    st.html("""
<div style="background: linear-gradient(90deg, #FF6B35, #FFD23F); padding: 1rem; border-radius: 10px; color: #1A1A2E; font-weight: bold; text-align: center;">
Join the 15 million Nepalis who demanded change in 2026!
</div>
""")

st.html('<div class="section-divider"></div>')

# FOOTER
st.html("""
<div style="text-align: center; padding: 3rem 0; background: rgba(0,0,0,0.3); border-radius: 20px; margin-top: 2rem;">
<h2 style="color: #FFD23F; font-family: 'Orbitron', sans-serif;">BALENDRA SHAH</h2>
<p style="font-size: 1.2rem; color: #FF6B35; margin: 1rem 0;">Prime Minister Elect of Nepal | The Revolution Continues</p>
<div style="margin: 2rem 0;">
<span class="social-icon">📘</span>
<span class="social-icon">🐦</span>
<span class="social-icon">📸</span>
<span class="social-icon">🎵</span>
</div>
<p style="opacity: 0.6; font-size: 0.9rem; margin-top: 2rem;">
Data compiled from Election Commission of Nepal, Kathmandu Metropolitan City, and international media reports (2022-2026).<br>
Last updated: March 2026
</p>
<div style="margin-top: 2rem; font-family: 'Orbitron', sans-serif; color: #FFD23F;">
<span style="font-size: 2rem;">जय नेपाल</span> • <span style="font-size: 2rem;">JAI NEPAL</span>
</div>
</div>
""")

# Add JavaScript for smooth scrolling and animations
st.html("""
<script>
    // Smooth scrolling for navigation links
    document.querySelectorAll('a[href^="#"]').forEach(anchor => {
        anchor.addEventListener('click', function (e) {
            e.preventDefault();
            document.querySelector(this.getAttribute('href')).scrollIntoView({
                behavior: 'smooth'
            });
        });
    });

    // Add animation on scroll
    const observerOptions = {
        threshold: 0.1
    };

    const observer = new IntersectionObserver((entries) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                entry.target.style.opacity = '1';
                entry.target.style.transform = 'translateY(0)';
            }
        });
    }, observerOptions);

    document.querySelectorAll('.card, .timeline-item').forEach((el) => {
        el.style.opacity = '0';
        el.style.transform = 'translateY(20px)';
        el.style.transition = 'all 0.6s ease';
        observer.observe(el);
    });
</script>
""")

# Sidebar with additional info (collapsed by default)
with st.sidebar:
    st.html("""
<div style="text-align: center; padding: 2rem 0;">
<h2 style="color: #FF6B35; font-family: 'Orbitron', sans-serif;">BALEN.NP</h2>
<p style="color: #FFD23F; font-size: 0.9rem;">Interactive Political Archive</p>
</div>
""")

    st.markdown("### Quick Facts")
    st.info("""
    - **Full Name:** Balendra Shah
    - **Born:** April 27, 1990 (Age 35)
    - **Birthplace:** Kathmandu, Nepal
    - **Ethnicity:** Maithili Madhesi
    - **Education:** M.Tech Structural Engineering
    - **Party:** Rastriya Swatantra Party (RSP)
    - **Current Role:** Prime Minister Elect
    """)

    st.markdown("### Latest Updates")
    st.success("✅ March 2026: Historic election victory")
    st.success("✅ Defeated 4-time PM Oli by 49K+ votes")
    st.success("✅ RSP wins 125 seats (75% majority)")

    st.markdown("---")
    st.caption("Built with ❤️ using Streamlit | Data: March 2026")

# Hide Streamlit branding
hide_streamlit_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {visibility: hidden;}
</style>
"""
st.html(hide_streamlit_style)
