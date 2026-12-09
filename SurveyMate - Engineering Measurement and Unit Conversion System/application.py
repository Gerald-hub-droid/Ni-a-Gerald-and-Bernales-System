import streamlit as st
import pandas as pd
import math
from datetime import datetime

# ============================================================
# SURVEYMATE
# Engineering Measurement and Unit Conversion System
# BES 212 - Computer Fundamentals and Programming
# ============================================================

st.set_page_config(
    page_title="SurveyMate | Engineering Measurement System",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ------------------------- STYLE -----------------------------
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] { font-family: 'Inter', sans-serif; }
    .main { background: #f7f9fc; }
    [data-testid="stSidebar"] { background: #10243a; }
    [data-testid="stSidebar"] * { color: #f3f6fa !important; }
    .hero {
        padding: 1.5rem 1.7rem; border-radius: 18px;
        background: linear-gradient(120deg,#10243a,#1e5572);
        color: white; margin-bottom: 1.2rem;
    }
    .hero h1 { color: white; margin: 0; font-size: 2.1rem; }
    .hero p { color: #dceaf3; margin: .35rem 0 0 0; }
    .section-note { color: #607286; font-size: .92rem; }
    div[data-testid="stMetric"] {
        background: white; border: 1px solid #e6ebf1;
        padding: 14px 16px; border-radius: 14px;
    }
    .result {
        background: #eaf5f1; border: 1px solid #cce7dc;
        padding: 15px 18px; border-radius: 12px; color: #164b3b;
    }
    .small-muted { color: #718096; font-size: .82rem; }
</style>
""", unsafe_allow_html=True)

# ---------------------- SESSION STATE ------------------------
if "records" not in st.session_state:
    st.session_state.records = []
if "cost_items" not in st.session_state:
    st.session_state.cost_items = []

RECORD_COLUMNS = [
    "Timestamp", "Category", "Calculation", "Input Summary",
    "Result", "Unit"
]

def add_record(category, calculation, input_summary, result, unit):
    """Save one calculation in the current session."""
    st.session_state.records.append({
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Category": category,
        "Calculation": calculation,
        "Input Summary": input_summary,
        "Result": float(result),
        "Unit": unit
    })

def safe_number(value, label, allow_zero=True):
    """Validate numeric input and return a float or None."""
    try:
        number = float(value)
    except (TypeError, ValueError):
        st.error(f"{label} must be a valid number.")
        return None
    if not math.isfinite(number):
        st.error(f"{label} must be a finite number.")
        return None
    if number < 0 or (not allow_zero and number == 0):
        qualifier = "greater than zero" if not allow_zero else "zero or greater"
        st.error(f"{label} must be {qualifier}.")
        return None
    return number

def format_value(value, decimals):
    return f"{value:,.{decimals}f}"

def records_dataframe():
    if not st.session_state.records:
        return pd.DataFrame(columns=RECORD_COLUMNS)
    return pd.DataFrame(st.session_state.records, columns=RECORD_COLUMNS)

def conversion_factor(category, unit):
    """Return factor to convert a unit into its category's base unit."""
    factors = {
        "Length": {}
