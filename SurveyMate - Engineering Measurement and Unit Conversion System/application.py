
import streamlit as st
import pandas as pd
import math
from datetime import datetime

# ==========================================================
# SURVEYMATE
# Engineering Measurement and Unit Conversion System
# BES 212 - Computer Fundamentals and Programming
# ==========================================================

st.set_page_config(
    page_title="SurveyMate | Engineering System",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================================
# PROFESSIONAL DESIGN SYSTEM
# ==========================================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

:root {
    --navy: #10243A;
    --navy-light: #193B59;
    --teal: #087F8C;
    --teal-light: #E6F5F5;
    --background: #F3F6FA;
    --surface: #FFFFFF;
    --text: #172B43;
    --muted: #53677D;
    --border: #D9E2EC;
}

/* Main application */
html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: var(--background);
    color: var(--text);
}

/* Main content */
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: var(--navy);
}

section[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    border-radius: 8px;
    padding: 7px 9px;
}

section[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #244761;
}

/* Sidebar branding */
.sidebar-brand {
    padding: 12px 5px 18px 5px;
}

.sidebar-brand h2 {
    color: #FFFFFF !important;
    font-size: 25px;
    font-weight: 800;
    margin-bottom: 4px;
}

.sidebar-brand p {
    color: #B8D0E0 !important;
    font-size: 11px;
    letter-spacing: 1.5px;
    font-weight: 600;
}

/* Hero header */
.hero {
    background: linear-gradient(120deg, #10243A, #1D526D);
    border-radius: 18px;
    padding: 30px 34px;
    margin-bottom: 28px;
    box-shadow: 0 8px 24px rgba(16,36,58,0.12);
}

.hero-kicker {
    color: #8DD9D5;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.hero h1 {
    color: #FFFFFF !important;
    font-size: 38px !important;
    font-weight: 800 !important;
    margin: 0 !important;
}

.hero p {
    color: #E2EDF5 !important;
    font-size: 15px;
    margin-top: 8px;
}

/* Headings */
h1, h2, h3, h4 {
    color: var(--navy) !important;
    font-weight: 750 !important;
}

h1 {
    font-size: 32px !important;
}

h2 {
    font-size: 25px !important;
}

h3 {
    font-size: 20px !important;
}

/* Regular text */
.stApp p,
.stApp li,
.stApp label,
.stMarkdown,
.stMarkdown p {
    color: var(--text);
}

.section-description {
    color: var(--muted) !important;
    font-size: 14px;
    margin-top: -8px;
    margin-bottom: 22px;
}

/* Cards */
.info-card {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 20px;
    box-shadow: 0 3px 12px rgba(16,36,58,0.045);
    min-height: 135px;
}

.info-card h3 {
    color: var(--navy) !important;
    font-size: 17px !important;
    margin-bottom: 8px;
}

.info-card p {
    color: var(--muted) !important;
    font-size: 13px;
    line-height: 1.6;
}

.card-icon {
    font-size: 25px;
    margin-bottom: 10px;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: #FFFFFF !important;
    border: 1px solid var(--border) !important;
    border-radius: 14px !important;
    padding: 20px !important;
    box-shadow: 0 3px 12px rgba(16,36,58,0.05);
}

[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] *,
[data-testid="stMetricLabel"] p {
    color: #53677D !important;
    opacity: 1 !important;
    font-size: 13px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] * {
    color: #10243A !important;
    opacity: 1 !important;
    font-size: 29px !important;
    font-weight: 800 !important;
}

/* Inputs */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stTextArea label,
.stRadio label,
.stCheckbox label,
.stMultiSelect label {
    color: #172B43 !important;
    font-size: 14px !important;
    font-weight: 700 !important;
}

.stTextInput input,
.stNumberInput input,
.stTextArea textarea {
    background: #FFFFFF !important;
    color: #172B43 !important;
    border: 1px solid #B8C7D6 !important;
    border-radius: 8px !important;
}

[data-baseweb="select"] > div {
    background: #FFFFFF !important;
    color: #172B43 !important;
    border-color: #B8C7D6 !important;
}

[data-baseweb="select"] * {
    color: #172B43 !important;
}

/* Buttons */
.stButton button,
.stDownloadButton button {
    background: #087F8C !important;
    color: #FFFFFF !important;
    border: 1px solid #087F8C !important;
    border-radius: 9px !important;
    font-weight: 700 !important;
    min-height: 42px;
    transition: 0.2s ease;
}

.stButton button:hover,
.stDownloadButton button:hover {
    background: #06636D !important;
    border-color: #06636D !important;
    color: #FFFFFF !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 10px;
}

/* Results */
.result-panel {
    background: #E7F5F4;
    border: 1px solid #A9DAD6;
    border-left: 5px solid #087F8C;
    border-radius: 12px;
    padding: 20px 24px;
    margin: 16px 0;
}

.result-panel .result-title {
    color: #285A5B !important;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 1px;
}

.result-panel .result-value {
    color: #104B52 !important;
    font-size: 30px;
    font-weight: 800;
    margin-top: 7px;
    overflow-wrap: anywhere;
}

.result-panel .result-detail {
    color: #315F65 !important;
    font-size: 13px;
    margin-top: 5px;
}

/* Formula panel */
.formula-panel {
    background: #FFFFFF;
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 16px 20px;
    margin: 10px 0;
}

.formula-panel strong {
    color: #10243A;
}

/* Dividers */
hr {
    border-color: #D9E2EC !important;
}

/* Captions */
[data-testid="stCaptionContainer"] p,
.stCaption {
    color: #53677D !important;
}

/* Footer */
.footer {
    text-align: center;
    color: #64788B;
    font-size: 12px;
    padding: 25px 0 5px 0;
}

/* Alerts */
[data-testid="stAlert"] p {
    color: #172B43 !important;
}

/* Responsive */
@media (max-width: 768px) {
    .hero {
        padding: 22px;
    }

    .hero h1 {
        font-size: 30px !important;
    }

    .block-container {
        padding-top: 1rem;
    }
}
</style>
""", unsafe_allow_html=True)


# ==========================================================
# SESSION STATE
# ==========================================================

if "records" not in st.session_state:
    st.session_state.records = []

RECORD_COLUMNS = [
    "Timestamp",
    "Category",
    "Calculation",
    "Input Summary",
    "Result",
    "Unit"
]


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def add_record(category, calculation, inputs, result, unit):
    """Save a calculation to the session history."""

    st.session_state.records.append({
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Category": category,
        "Calculation": calculation,
        "Input Summary": inputs,
        "Result": float(result),
        "Unit": unit
    })


def records_dataframe():
    if not st.session_state.records:
        return pd.DataFrame(columns=RECORD_COLUMNS)

    return pd.DataFrame(
        st.session_state.records,
        columns=RECORD_COLUMNS
    )


def format_number(value, decimals=4):
    return f"{value:,.{decimals}f}"


def display_result(title, value, unit, detail=""):
    st.markdown(
        f"""
        <div class="result-panel">
            <div class="result-title">{title.upper()}</div>
            <div class="result-value">{value} {unit}</div>
            <div class="result-detail">{detail}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ==========================================================
# UNIT CONVERSION DATA
# ==========================================================

UNIT_FACTORS = {
    "Length": {
        "Millimeter (mm)": 0.001,
        "Centimeter (cm)": 0.01,
        "Meter (m)": 1,
        "Kilometer (km)": 1000,
        "Inch (in)": 0.0254,
        "Foot (ft)": 0.3048,
        "Yard (yd)": 0.9144,
        "Mile (mi)": 1609.344
    },

    "Area": {
        "Square millimeter (mm²)": 0.000001,
        "Square centimeter (cm²)": 0.0001,
        "Square meter (m²)": 1,
        "Hectare (ha)": 10000,
        "Square kilometer (km²)": 1000000,
        "Square inch (in²)": 0.00064516,
        "Square foot (ft²)": 0.09290304
    },

    "Volume": {
        "Milliliter (mL)": 0.000001,
        "Liter (L)": 0.001,
        "Cubic centimeter (cm³)": 0.000001,
        "Cubic meter (m³)": 1,
        "Cubic foot (ft³)": 0.028316846592,
        "US gallon (gal)": 0.003785411784
    },

    "Mass": {
        "Gram (g)": 0.001,
        "Kilogram (kg)": 1,
        "Metric ton (t)": 1000,
        "Pound (lb)": 0.45359237,
        "Ounce (oz)": 0.028349523125
    },

    "Force": {
        "Newton (N)": 1,
        "Kilonewton (kN)": 1000,
        "Pound-force (lbf)": 4.4482216153
    },

    "Pressure": {
        "Pascal (Pa)": 1,
        "Kilopascal (kPa)": 1000,
        "Megapascal (MPa)": 1000000,
        "Bar": 100000,
        "Atmosphere (atm)": 101325,
        "psi": 6894.757293
    },

    "Energy": {
        "Joule (J)": 1,
        "Kilojoule (kJ)": 1000,
        "Megajoule (MJ)": 1000000,
        "Watt-hour (Wh)": 3600,
        "Kilowatt-hour (kWh)": 3600000
    },

    "Power": {
        "Watt (W)": 1,
        "Kilowatt (kW)": 1000,
        "Megawatt (MW)": 1000000,
        "Horsepower (hp)": 745.699872
    }
}


def convert_temperature(value, source, target):

    if source == "Celsius (°C)":
        celsius = value

    elif source == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9

    else:
        celsius = value - 273.15

    if target == "Celsius (°C)":
        return celsius

    if target == "Fahrenheit (°F)":
        return celsius * 9 / 5 + 32

    return celsius + 273.15


# ==========================================================
# SIDEBAR NAVIGATION
# ==========================================================

with st.sidebar:

    st.markdown("""
    <div class="sidebar-brand">
        <h2>📐 SurveyMate</h2>
        <p>ENGINEERING MEASUREMENT SYSTEM</p>
    </div>
    """, unsafe_allow_html=True)

    st.divider()

    st.caption("MAIN MENU")

    page = st.radio(
        "Navigation",
        [
            "Dashboard",
            "Engineering Calculator",
            "Unit Converter",
            "Measurement Records",
            "Data Management",
            "About Team"
        ],
        label_visibility="collapsed"
    )

    st.divider()

    st.caption("BES 212")
    st.caption("Computer Fundamentals and Programming")
    st.caption("Engineering Mini-System")


# ==========================================================
# APPLICATION HEADER
# ==========================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">ENGINEERING STUDENT TOOLKIT</div>
    <h1>SurveyMate</h1>
    <p>Engineering Measurement and Unit Conversion System</p>
</div>
""", unsafe_allow_html=True)


# ==========================================================
# DASHBOARD
# ==========================================================

if page == "Dashboard":

    st.title("Dashboard")

    st.markdown(
        '<p class="section-description">System overview, calculation statistics, and recent activity.</p>',
        unsafe_allow_html=True
    )

    df = records_dataframe()

    total_records = len(df)
    categories = df["Category"].nunique() if not df.empty else 0

    today = datetime.now().strftime("%Y-%m-%d")

    today_records = (
        len(df[df["Timestamp"].str.startswith(today)])
        if not df.empty else 0
    )

    st.markdown("### System Overview")

    m1, m2, m3 = st.columns(3)

    m1.metric(
        "Total Calculations",
        total_records,
        help="Total calculations and conversions saved."
    )

    m2.metric(
        "Categories Used",
        categories,
        help="Number of different calculation categories."
    )

    m3.metric(
        "Today's Activity",
        today_records,
        help="Calculations saved today."
    )

    st.divider()

    left, right = st.columns([1.5, 1])

    with left:

        st.markdown("### Recent Activity")

        if df.empty:
            st.info(
                "No activity recorded yet. Start by using the Engineering Calculator or Unit Converter."
            )

        else:
            recent = df.tail(8).iloc[::-1]

            st.dataframe(
                recent,
                use_container_width=True,
                hide_index=True
            )

    with right:

        st.markdown("### Calculation Distribution")

        if df.empty:
            st.info("Your chart will appear after your first saved calculation.")

        else:
            chart = (
                df.groupby("Category")
                .size()
                .reset_index(name="Calculations")
                .set_index("Category")
            )

            st.bar_chart(chart)

    st.divider()

    st.markdown("### System Modules")

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown("""
        <div class="info-card">
            <div class="card-icon">🧮</div>
            <h3>Engineering Calculator</h3>
            <p>Calculate geometric measurements, stress, strain, fluid pressure, and electrical values.</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("""
        <div class="info-card">
            <div class="card-icon">📏</div>
            <h3>Unit Converter</h3>
            <p>Convert common engineering measurement units with configurable decimal precision.</p>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown("""
        <div class="info-card">
            <div class="card-icon">📚</div>
            <h3>Measurement Records</h3>
            <p>Search, review, filter, and export your saved calculation history.</p>
        </div>
        """, unsafe_allow_html=True)


# ==========================================================
# ENGINEERING CALCULATOR
# ==========================================================

elif page == "Engineering Calculator":

    st.title("Engineering Calculator")

    st.markdown(
        '<p class="section-description">Perform common engineering calculations using standard mathematical formulas.</p>',
        unsafe_allow_html=True
    )

    formula = st.selectbox(
        "Select calculation",
        [
            "Rectangle Area",
            "Triangle Area",
            "Circle Area",
            "Rectangle Perimeter",
            "Circle Circumference",
            "Rectangular Prism Volume",
            "Cylinder Volume",
            "Sphere Volume",
            "Stress",
            "Strain",
            "Fluid Pressure",
            "Ohm's Law - Voltage",
            "Electrical Power"
        ]
    )

    decimals = st.selectbox(
        "Result precision",
        [2, 3, 4, 5, 6, 8],
        index=2
    )

    st.divider()

    result = None
    unit = ""
    inputs = ""
    formula_text = ""

    if formula == "Rectangle Area":

        c1, c2 = st.columns(2)

        length = c1.number_input(
            "Length (m)",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        width = c2.number_input(
            "Width (m)",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        formula_text = "A = length × width"

        if st.button("Calculate Area", type="primary"):
            if length <= 0 or width <= 0:
                st.error("Both dimensions must be greater than zero.")
            else:
                result = length * width
                unit = "m²"
                inputs = f"Length={length} m; Width={width} m"

    elif formula == "Triangle Area":

        c1, c2 = st.columns(2)

        base = c1.number_input(
            "Base (m)",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        height = c2.number_input(
            "Height (m)",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        formula_text = "A = ½ × base × height"

        if st.button("Calculate Area", type="primary"):
            if base <= 0 or height <= 0:
                st.error("Base and height must be greater than zero.")
            else:
                result = 0.5 * base * height
                unit = "m²"
                inputs = f"Base={base} m; Height={height} m"

    elif formula == "Circle Area":

        radius = st.number_input(
            "Radius (m)",
            min_value=0.0,
            value=1.0,
            step=0.1
        )

        formula_text = "A = πr²"

        if st.button("Calculate Area", type="primary"):
            if radius <= 0:
                st.error("Radius must be greater than zero.")
            else:
                result = math.pi * radius ** 2
                unit = "m²"
                inputs = f"Radius={radius} m"

    elif formula == "Rectangle Perimeter":

        c1, c2 = st.columns(2)

        length = c1.number_input("Length (m)", min_value=0.0, value=1.0)
        width = c2.number_input("Width (m)", min_value=0.0, value=1.0)

        formula_text = "P = 2(length + width)"

        if st.button("Calculate Perimeter", type="primary"):
            if length <= 0 or width <= 0:
                st.error("Both dimensions must be greater than zero.")
            else:
                result = 2 * (length + width)
                unit = "m"
                inputs = f"Length={length} m; Width={width} m"

    elif formula == "Circle Circumference":

        radius = st.number_input("Radius (m)", min_value=0.0, value=1.0)

        formula_text = "C = 2πr"

        if st.button("Calculate Circumference", type="primary"):
            if radius <= 0:
                st.error("Radius must be greater than zero.")
            else:
                result = 2 * math.pi * radius
                unit = "m"
                inputs = f"Radius={radius} m"

    elif formula == "Rectangular Prism Volume":

        c1, c2, c3 = st.columns(3)

        length = c1.number_input("Length (m)", min_value=0.0, value=1.0)
        width = c2.number_input("Width (m)", min_value=0.0, value=1.0)
        height = c3.number_input("Height (m)", min_value=0.0, value=1.0)

        formula_text = "V = length × width × height"

        if st.button("Calculate Volume", type="primary"):
            if min(length, width, height) <= 0:
                st.error("All dimensions must be greater than zero.")
            else:
                result = length * width * height
                unit = "m³"
                inputs = f"L={length} m; W={width} m; H={height} m"

    elif formula == "Cylinder Volume":

        c1, c2 = st.columns(2)

        radius = c1.number_input("Radius (m)", min_value=0.0, value=1.0)
        height = c2.number_input("Height (m)", min_value=0.0, value=1.0)

        formula_text = "V = πr²h"

        if st.button("Calculate Volume", type="primary"):
            if radius <= 0 or height <= 0:
                st.error("Radius and height must be greater than zero.")
            else:
                result = math.pi * radius ** 2 * height
                unit = "m³"
                inputs = f"Radius={radius} m; Height={height} m"

    elif formula == "Sphere Volume":

        radius = st.number_input("Radius (m)", min_value=0.0, value=1.0)

        formula_text = "V = ⁴⁄₃πr³"

        if st.button("Calculate Volume", type="primary"):
            if radius <= 0:
                st.error("Radius must be greater than zero.")
            else:
                result = (4 / 3) * math.pi * radius ** 3
                unit = "m³"
                inputs = f"Radius={radius} m"

    elif formula == "Stress":

        c1, c2 = st.columns(2)

        force = c1.number_input("Applied Force (N)", min_value=0.0, value=100.0)

        area = c2.number_input(
            "Cross-sectional Area (m²)",
            min_value=0.0,
            value=1.0,
            format="%.6f"
        )

        formula_text = "σ = F / A"

        if st.button("Calculate Stress", type="primary"):
            if area <= 0:
                st.error("Area must be greater than zero.")
            else:
                result = force / area
                unit = "Pa"
                inputs = f"Force={force} N; Area={area} m²"

    elif formula == "Strain":

        c1, c2 = st.columns(2)

        change = c1.number_input("Change in Length (m)", min_value=0.0, value=0.1)

        original = c2.number_input("Original Length (m)", min_value=0.0, value=1.0)

        formula_text = "ε = Change in length / Original length"

        if st.button("Calculate Strain", type="primary"):
            if original <= 0:
                st.error("Original length must be greater than zero.")
            else:
                result = change / original
                unit = "dimensionless"
                inputs = f"Change={change} m; Original={original} m"

    elif formula == "Fluid Pressure":

        c1, c2 = st.columns(2)

        density = c1.number_input(
            "Fluid Density (kg/m³)",
            min_value=0.0,
            value=1000.0
        )

        depth = c2.number_input(
            "Fluid Depth (m)",
            min_value=0.0,
            value=1.0
        )

        gravity = st.number_input(
            "Gravitational Acceleration (m/s²)",
            min_value=0.0,
            value=9.81
        )

        formula_text = "P = ρgh"

        if st.button("Calculate Pressure", type="primary"):
            if density <= 0 or gravity <= 0:
                st.error("Density and gravity must be greater than zero.")
            else:
                result = density * gravity * depth
                unit = "Pa"
                inputs = f"Density={density}; Depth={depth}; Gravity={gravity}"

    elif formula == "Ohm's Law - Voltage":

        c1, c2 = st.columns(2)

        current = c1.number_input("Current (A)", min_value=0.0, value=1.0)
        resistance = c2.number_input("Resistance (Ω)", min_value=0.0, value=10.0)

        formula_text = "V = I × R"

        if st.button("Calculate Voltage", type="primary"):
            result = current * resistance
            unit = "V"
            inputs = f"Current={current} A; Resistance={resistance} Ω"

    elif formula == "Electrical Power":

        c1, c2 = st.columns(2)

        voltage = c1.number_input("Voltage (V)", min_value=0.0, value=12.0)
        current = c2.number_input("Current (A)", min_value=0.0, value=1.0)

        formula_text = "P = V × I"

        if st.button("Calculate Power", type="primary"):
            result = voltage * current
            unit = "W"
            inputs = f"Voltage={voltage} V; Current={current} A"

    st.markdown("### Formula Reference")

    st.markdown(
        f"""
        <div class="formula-panel">
            <strong>Formula:</strong> {formula_text}
        </div>
        """,
        unsafe_allow_html=True
    )

    if result is not None:

        if math.isfinite(result):

            display_result(
                "Calculated Result",
                format_number(result, decimals),
                unit,
                f"Calculation: {formula}"
            )

            add_record(
                "Engineering",
                formula,
                inputs,
                result,
                unit
            )

            st.success("Calculation saved to Measurement Records.")

        else:
            st.error("The result is outside the supported numeric range.")


# ==========================================================
# UNIT CONVERTER
# ==========================================================

elif page == "Unit Converter":

    st.title("Unit Converter")

    st.markdown(
        '<p class="section-description">Convert measurements between commonly used engineering units.</p>',
        unsafe_allow_html=True
    )

    category = st.selectbox(
        "Measurement Category",
        list(UNIT_FACTORS.keys()) + ["Temperature"]
    )

    if category == "Temperature":

        units = [
            "Celsius (°C)",
            "Fahrenheit (°F)",
            "Kelvin (K)"
        ]

    else:
        units = list(UNIT_FACTORS[category].keys())

    st.markdown("### Conversion Details")

    c1, c2, c3 = st.columns(3)

    value = c1.number_input(
        "Input Value",
        value=1.0,
        format="%.8f"
    )

    source = c2.selectbox(
        "From Unit",
        units,
        key="source_unit"
    )

    target = c3.selectbox(
        "To Unit",
        units,
        index=1 if len(units) > 1 else 0,
        key="target_unit"
    )

    decimals = st.selectbox(
        "Decimal Precision",
        [2, 3, 4, 6, 8],
        index=2
    )

    st.divider()

    if st.button("Convert Measurement", type="primary"):

        if category == "Temperature":

            converted = convert_temperature(
                value,
                source,
                target
            )

            valid = not (
                target == "Kelvin (K)" and converted < 0
            )

        else:

            converted = (
                value
                * UNIT_FACTORS[category][source]
                / UNIT_FACTORS[category][target]
            )

            valid = True

        if not valid:

            st.error("Temperature cannot be below absolute zero.")

        elif not math.isfinite(converted):

            st.error("The conversion result is not valid.")

        else:

            display_result(
                "Conversion Result",
                format_number(converted, decimals),
                target,
                f"{format_number(value, decimals)} {source} converted to {target}"
            )

            add_record(
                "Unit Conversion",
                category,
                f"{value} {source} to {target}",
                converted,
                target
            )

            st.success("Conversion saved to Measurement Records.")


# ==========================================================
# MEASUREMENT RECORDS
# ==========================================================

elif page == "Measurement Records":

    st.title("Measurement Records")

    st.markdown(
        '<p class="section-description">Review, search, filter, and manage your saved calculations.</p>',
        unsafe_allow_html=True
    )

    df = records_dataframe()

    if df.empty:

        st.info("No calculation records available yet.")

    else:

        c1, c2 = st.columns(2)

        categories = ["All"] + sorted(
            df["Category"].dropna().unique().tolist()
        )

        selected_category = c1.selectbox(
            "Filter by Category",
            categories
        )

        search = c2.text_input(
            "Search Records",
            placeholder="Search calculation or measurement..."
        )

        filtered = df.copy()

        if selected_category != "All":

            filtered = filtered[
                filtered["Category"] == selected_category
            ]

        if search.strip():

            mask = (
                filtered["Calculation"].str.contains(
                    search,
                    case=False,
                    na=False
                )
                |
                filtered["Input Summary"].str.contains(
                    search,
                    case=False,
                    na=False
                )
            )

            filtered = filtered[mask]

        st.divider()

        st.metric("Matching Records", len(filtered))

        st.dataframe(
            filtered.iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "Download Displayed Records (CSV)",
            data=filtered.to_csv(index=False).encode("utf-8"),
            file_name="surveymate_records.csv",
            mime="text/csv"
        )

        st.markdown("### Record Management")

        if st.button("Clear All Records"):

            st.session_state.records = []

            st.success("All records cleared.")

            st.rerun()


# ==========================================================
# DATA MANAGEMENT
# ==========================================================

elif page == "Data Management":

    st.title("Data Management")

    st.markdown(
        '<p class="section-description">Import and export SurveyMate calculation records using CSV files.</p>',
        unsafe_allow_html=True
    )

    df = records_dataframe()

    st.markdown("### Export Records")

    st.write(
        "Download your saved calculation history for backup or documentation."
    )

    st.download_button(
        "Export All Records (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="surveymate_backup.csv",
        mime="text/csv",
        disabled=df.empty
    )

    st.divider()

    st.markdown("### Import Records")

    uploaded = st.file_uploader(
        "Upload a SurveyMate CSV file",
        type=["csv"]
    )

    if uploaded is not None:

        try:

            imported = pd.read_csv(uploaded)

            missing = [
                col for col in RECORD_COLUMNS
                if col not in imported.columns
            ]

            if missing:

                st.error(
                    "Missing required columns: "
                    + ", ".join(missing)
                )

            else:

                imported = imported[RECORD_COLUMNS].copy()

                imported["Result"] = pd.to_numeric(
                    imported["Result"],
                    errors="coerce"
                )

                imported = imported.dropna(subset=["Result"])

                st.markdown("### Import Preview")

                st.dataframe(
                    imported.head(10),
                    use_container_width=True,
                    hide_index=True
                )

                st.caption(
                    f"{len(imported)} valid records ready for import."
                )

                if st.button("Import Records", type="primary"):

                    existing = st.session_state.records

                    for _, row in imported.iterrows():

                        existing.append({
                            "Timestamp": str(row["Timestamp"]),
                            "Category": str(row["Category"]),
                            "Calculation": str(row["Calculation"]),
                            "Input Summary": str(row["Input Summary"]),
                            "Result": float(row["Result"]),
                            "Unit": str(row["Unit"])
                        })

                    st.success(
                        f"Successfully imported {len(imported)} records."
                    )

                    st.rerun()

        except Exception as exc:

            st.error(f"Unable to import CSV: {exc}")

    st.divider()

    st.markdown("### Data Storage Information")

    st.info(
        "SurveyMate currently uses Streamlit session state. "
        "Records remain available during the active session. "
        "Export your records to CSV to retain a permanent backup."
    )


# ==========================================================
# ABOUT TEAM
# ==========================================================

elif page == "About Team":

    st.title("About SurveyMate")

    st.markdown(
        '<p class="section-description">Project information, development objectives, and team responsibilities.</p>',
        unsafe_allow_html=True
    )

    st.markdown("### Project Overview")

    st.write(
        """
        SurveyMate is an Engineering Measurement and Unit Conversion System
        developed for BES 212 – Computer Fundamentals and Programming.

        The system provides digital tools for performing selected engineering
        calculations, converting measurement units, reviewing calculation
        records, and managing measurement data.

        Its purpose is to make common engineering computations more organized,
        accessible, and convenient for students.
        """
    )

    st.divider()

    st.markdown("### Project Information")

    c1, c2 = st.columns(2)

    with c1:

        st.markdown("""
        <div class="info-card">
            <h3>System Name</h3>
            <p>SurveyMate</p>
            <h3>System Classification</h3>
            <p>Engineering Measurement and Unit Conversion System</p>
        </div>
        """, unsafe_allow_html=True)

    with c2:

        st.markdown("""
        <div class="info-card">
            <h3>Academic Course</h3>
            <p>BES 212 – Computer Fundamentals and Programming</p>
            <h3>Development Platform</h3>
            <p>Python and Streamlit</p>
        </div>
        """, unsafe_allow_html=True)

    st.divider()

    st.markdown("### Development Team")

    team = pd.DataFrame([
        {
            "Team Member": "Niña Grace Nazareno",
            "Assigned Responsibility": "UI/UX & Layout Lead"
        },
        {
            "Team Member": "Gerald Brandon A. Seriño",
            "Assigned Responsibility": "Logic & Core Programmer"
        },
        {
            "Team Member": "Christian James T. Bernales",
            "Assigned Responsibility": "Data, Deployment & QA Lead"
        }
    ])

    st.dataframe(
        team,
        use_container_width=True,
        hide_index=True
    )

    st.divider()

    st.markdown("### Project Objectives")

    objectives = [
        "Provide a convenient engineering unit conversion tool.",
        "Perform selected geometric and engineering calculations.",
        "Maintain searchable calculation records.",
        "Support CSV import and export for data management.",
        "Apply Python programming concepts to a practical engineering system."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.divider()

    st.markdown("### Technologies")

    st.write("Python • Streamlit • Pandas • HTML • CSS")

    st.caption(
        "SurveyMate is an academic engineering support tool. "
        "Verify formulas, assumptions, and results before applying them "
        "to actual engineering work."
    )


# ==========================================================
# FOOTER
# ==========================================================

st.markdown("""
<div class="footer">
    <strong>SurveyMate</strong><br>
    Engineering Measurement and Unit Conversion System<br>
    BES 212 • Computer Fundamentals and Programming
</div>
""", unsafe_allow_html=True)
