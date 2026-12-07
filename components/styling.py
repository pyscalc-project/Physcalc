"""PhysCalc - Application Styling"""

import streamlit as st


LIGHT_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    padding: 2rem;
    border-radius: 20px;
    background: linear-gradient(120deg, #102d55, #2563eb);
    color: white;
    margin-bottom: 1.5rem;
}

.hero h1 {
    font-size: 2.5rem;
    font-weight: 800;
    margin-bottom: .4rem;
}

.hero p {
    color: #dbeafe;
    font-size: 1rem;
}

.metric-card {
    padding: 1.2rem;
    border: 1px solid #e2e8f0;
    border-radius: 16px;
    background: #ffffff;
    margin-bottom: 1rem;
}

.result-card {
    background: #eff6ff;
    border: 1px solid #bfdbfe;
    border-radius: 16px;
    padding: 1.5rem;
    margin-top: 1rem;
}

.result-value {
    font-size: 2rem;
    font-weight: 800;
    color: #1d4ed8;
    overflow-wrap: anywhere;
}

.formula-card {
    background: #f8fafc;
    border-left: 4px solid #2563eb;
    padding: 1rem;
    border-radius: 8px;
    margin: 1rem 0;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

div[data-testid="stMetric"] {
    background: #f8fafc;
    padding: 14px;
    border-radius: 12px;
}

section[data-testid="stSidebar"] {
    border-right: 1px solid #e2e8f0;
}

footer {
    visibility: hidden;
}
</style>
"""


DARK_CSS = """
<style>
html, body, [class*="css"] {
    color-scheme: dark;
}

.block-container {
    max-width: 1450px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

.hero {
    padding: 2rem;
    border-radius: 20px;
    background: linear-gradient(120deg, #111827, #1e40af);
    color: white;
    margin-bottom: 1.5rem;
}

.metric-card {
    padding: 1.2rem;
    border: 1px solid #334155;
    border-radius: 16px;
    margin-bottom: 1rem;
}

.result-card {
    background: #172554;
    border: 1px solid #1d4ed8;
    border-radius: 16px;
    padding: 1.5rem;
    margin-top: 1rem;
}

.result-value {
    font-size: 2rem;
    font-weight: 800;
    color: #93c5fd;
    overflow-wrap: anywhere;
}

.formula-card {
    background: #1e293b;
    border-left: 4px solid #60a5fa;
    padding: 1rem;
    border-radius: 8px;
    margin: 1rem 0;
}

div.stButton > button {
    border-radius: 10px;
    font-weight: 600;
    min-height: 42px;
}

footer {
    visibility: hidden;
}
</style>
"""


def apply_styling(theme="Light"):
    """Apply the selected PhysCalc appearance."""
    css = DARK_CSS if theme.lower() == "dark" else LIGHT_CSS
    st.markdown(css, unsafe_allow_html=True)


def render_hero(title="PhysCalc", subtitle="Your Class 12 Physics calculation companion"):
    """Render the application hero section."""
    st.markdown(
        f"""
        <div class="hero">
            <h1>⚛️ {title}</h1>
            <p>{subtitle}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


def render_metric_card(title, value, description=""):
    """Render a compact information card."""
    st.markdown(
        f"""
        <div class="metric-card">
            <div style="font-size:0.9rem;color:#64748b">{title}</div>
            <div style="font-size:1.6rem;font-weight:800">{value}</div>
            <div style="font-size:0.8rem;color:#64748b">{description}</div>
        </div>
        """,
        unsafe_allow_html=True
    )