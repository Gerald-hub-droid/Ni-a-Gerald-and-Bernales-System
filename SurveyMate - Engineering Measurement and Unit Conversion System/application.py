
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
    page_title="SurveyMate",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ======================== DESIGN ===========================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #f5f8fc;
}

[data-testid="stSidebar"] {
    background: #10243a;
}

[data-testid="stSidebar"] * {
    color: #ffffff;
}

.hero {
    background: linear-gradient(120deg, #10243a, #176080);
    padding: 28px;
    border-radius: 16px;
    color: white;
    margin-bottom: 24px;
}

.hero h1 {
    color: white;
    font-size: 34px;
    margin: 0;
    font-weight: 800;
}

.hero p {
    color: #dceaf3;
    margin-top: 6px;
}

div[data-testid="stMetric"] {
    background: white !important;
    border: 1px solid #d8e1eb !important;
    padding: 18px !important;
    border-radius: 14px !important;
    box-shadow: 0 2px 8px rgba(16,36,58,.06);
}

div[data-testid="stMetric"] label,
div[data-testid="stMetric"] p,
div[data-testid="stMetric"] [data-testid="stMetricLabel"] {
    color: #334155 !important;
    opacity: 1 !important;
    font-weight: 600 !important;
}

div[data-testid="stMetric"] [data-testid="stMetricValue"],
div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
    color: #10243a !important;
    opacity: 1 !important;
    font-weight: 800 !important;
}

.result-card {
    background: #e8f3f8;
    border: 1px solid #c8e0ec;
    border-radius: 12px;
    padding: 20px;
    margin: 12px 0;
}

.formula-card {
    background: white;
    border-left: 5px solid #176080;
    padding: 15px;
    border-radius: 8px;
    margin: 10px 0;
}

.small-note {
    color: #64748b;
    font-size: 13px;
}

/* =========================================
   IMPROVED TEXT VISIBILITY
========================================= */

/* Main page text */
.stApp,
.stApp p,
.stApp li,
.stApp span,
.stApp label,
.stMarkdown {
    color: #172B4D !important;
    font-size: 16px;
    font-weight: 500;
}

/* Main headings */
h1 {
    color: #102A43 !important;
    font-size: 36px !important;
    font-weight: 800 !important;
}

h2 {
    color: #163A63 !important;
    font-size: 28px !important;
    font-weight: 750 !important;
}

h3 {
    color: #1D4E89 !important;
    font-size: 22px !important;
    font-weight: 700 !important;
}

/* Sidebar text */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] span,
section[data-testid="stSidebar"] label {
    color: #172B4D !important;
    font-size: 15px !important;
    font-weight: 600 !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stRadio label,
.stCheckbox label {
    color: #102A43 !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}

/* Input text */
.stTextInput input,
.stNumberInput input,
.stSelectbox div,
.stTextArea textarea {
    color: #102A43 !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

/* Buttons */
.stButton button {
    color: #FFFFFF !important;
    font-weight: 700 !important;
    font-size: 15px !important;
}

/* Metric labels and values */
[data-testid="stMetricLabel"] {
    color: #DCEBFA !important;
    font-size: 15px !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
    font-size: 32px !important;
    font-weight: 800 !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    color: #102A43 !important;
    font-size: 14px !important;
}

/* Captions and helper text */
.stCaption,
[data-testid="stCaptionContainer"] {
    color: #52667A !important;
    font-size: 13px !important;
    font-weight: 500 !important;
}

/* Placeholder text */
input::placeholder,
textarea::placeholder {
    color: #718096 !important;
    opacity: 1 !important;
}

/* =========================================
   SURVEY MATE - TEXT VISIBILITY FIX
========================================= */

/* General text */
.stApp {
    color: #172B4D;
}

.stApp p,
.stApp li,
.stApp label,
.stMarkdown,
.stMarkdown p,
.stMarkdown li {
    color: #172B4D !important;
}

/* Headings */
.stApp h1,
.stApp h2,
.stApp h3,
.stApp h4 {
    color: #102A43 !important;
    font-weight: 800 !important;
}

/* Sidebar */
section[data-testid="stSidebar"] p,
section[data-testid="stSidebar"] label,
section[data-testid="stSidebar"] span {
    color: #172B4D !important;
}

/* Input labels */
.stTextInput label,
.stNumberInput label,
.stSelectbox label,
.stTextArea label,
.stRadio label,
.stCheckbox label {
    color: #102A43 !important;
    font-weight: 700 !important;
}

/* Input fields */
.stTextInput input,
.stNumberInput input,
.stTextArea textarea,
.stSelectbox input {
    color: #172B4D !important;
    background-color: #FFFFFF !important;
}

/* Dropdown text */
.stSelectbox div[data-baseweb="select"] {
    color: #172B4D !important;
}

/* Buttons */
.stButton button {
    color: #FFFFFF !important;
    font-weight: 700 !important;
}

/* Metrics - dark text for light cards */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #263E59 !important;
    font-weight: 700 !important;
}

[data-testid="stMetricValue"],
[data-testid="stMetricValue"] div {
    color: #102A43 !important;
    font-weight: 800 !important;
}

/* Captions */
[data-testid="stCaptionContainer"],
.stCaption {
    color: #52667A !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    color: #172B4D !important;
}

/* Placeholder */
input::placeholder,
textarea::placeholder {
    color: #718096 !important;
    opacity: 1 !important;
}
</style>
""", unsafe_allow_html=True)


# ====================== SESSION STATE ======================

if "records" not in st.session_state:
    st.session_state.records = []

if "selected_record" not in st.session_state:
    st.session_state.selected_record = None


# ====================== HELPER FUNCTIONS ====================

def add_record(category, calculation, inputs, result, unit, formula):
    """Save a calculation to session history."""

    record = {
        "ID": len(st.session_state.records) + 1,
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "Category": category,
        "Calculation": calculation,
        "Inputs": inputs,
        "Formula": formula,
        "Result": float(result),
        "Unit": unit
    }

    st.session_state.records.append(record)


def get_dataframe():
    """Convert saved records into a DataFrame."""

    columns = [
        "ID", "Timestamp", "Category", "Calculation",
        "Inputs", "Formula", "Result", "Unit"
    ]

    return pd.DataFrame(
        st.session_state.records,
        columns=columns
    )


def convert_temperature(value, source, target):
    """Convert temperature through Celsius."""

    if source == "Celsius (°C)":
        celsius = value
    elif source == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if target == "Celsius (°C)":
        return celsius
    elif target == "Fahrenheit (°F)":
        return celsius * 9 / 5 + 32
    else:
        return celsius + 273.15


def validate_positive(values, labels):
    """Validate positive measurements."""

    for value, label in zip(values, labels):
        if not math.isfinite(value) or value <= 0:
            st.warning(f"{label} must be greater than zero.")
            return False

    return True


def display_result(result, unit, formula, steps, decimals):
    """Display a calculation result."""

    st.markdown(
        f"""
        <div class="result-card">
            <p style="color:#176080;font-weight:700;">
                CALCULATION RESULT
            </p>
            <h1 style="color:#10243a;">
                {result:,.{decimals}f} {unit}
            </h1>
        </div>
        """,
        unsafe_allow_html=True
    )

    with st.expander("View formula and solution", expanded=True):
        st.markdown(f"**Formula:** `{formula}`")
        st.write("**Solution:**")

        for step in steps:
            st.write(f"- {step}")


# ======================== UNIT DATABASE ======================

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
        "Cubic foot (ft³)": 0.0283168466,
        "US gallon (gal)": 0.0037854118
    },

    "Mass": {
        "Gram (g)": 0.001,
        "Kilogram (kg)": 1,
        "Metric ton (t)": 1000,
        "Pound (lb)": 0.45359237,
        "Ounce (oz)": 0.0283495231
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

    "Temperature": {
        "Celsius (°C)": None,
        "Fahrenheit (°F)": None,
        "Kelvin (K)": None
    }
}


# ======================== SIDEBAR ============================

with st.sidebar:

    st.markdown("# 📐 SurveyMate")
    st.caption("ENGINEERING MEASUREMENT SYSTEM")

    st.divider()

    page = st.radio(
        "MAIN NAVIGATION",
        [
            "Dashboard",
            "Unit Converter",
            "Measurement Calculator",
            "Records & History",
            "Data Management",
            "About"
        ]
    )

    st.divider()

    st.caption("BES 212")
    st.caption("Computer Fundamentals and Programming")
    st.caption("Python + Streamlit")


# ======================== HEADER =============================

st.markdown("""
<div class="hero">
    <h1>SurveyMate</h1>
    <p>Engineering Measurement and Unit Conversion System</p>
</div>
""", unsafe_allow_html=True)


# =============================================================
# 1. DASHBOARD
# =============================================================

if page == "Dashboard":

    st.title("Dashboard")
    st.caption("Overview of your engineering calculations and activities.")

    df = get_dataframe()

    total = len(df)

    categories = (
        df["Category"].nunique()
        if not df.empty else 0
    )

    latest = (
        df["Timestamp"].iloc[-1]
        if not df.empty else "No activity"
    )

    c1, c2, c3 = st.columns(3)

    c1.metric("Total Calculations", total)
    c2.metric("Categories Used", categories)
    c3.metric("System Status", "Active")

    st.divider()

    left, right = st.columns([1.4, 1])

    with left:

        st.subheader("Calculation Activity")

        if not df.empty:

            chart = (
                df.groupby("Category")
                .size()
                .reset_index(name="Calculations")
                .set_index("Category")
            )

            st.bar_chart(chart)

        else:
            st.info("Your calculation chart will appear here.")

    with right:

        st.subheader("Calculation Summary")

        if not df.empty:

            summary = (
                df.groupby("Category")
                .size()
                .reset_index(name="Total")
            )

            st.dataframe(
                summary,
                use_container_width=True,
                hide_index=True
            )

        else:
            st.info("No calculations recorded yet.")

    st.divider()

    st.subheader("Recent Activity")

    if not df.empty:

        st.dataframe(
            df.tail(8).iloc[::-1],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Start using the calculator or converter to create records.")

    st.caption(f"Latest activity: {latest}")


# =============================================================
# 2. UNIT CONVERTER
# =============================================================

elif page == "Unit Converter":

    st.title("Unit Converter")
    st.caption("Convert common engineering measurements.")

    category = st.selectbox(
        "Select measurement category",
        list(UNIT_FACTORS.keys())
    )

    units = list(UNIT_FACTORS[category].keys())

    st.divider()

    a, b, c = st.columns(3)

    with a:
        value = st.number_input(
            "Enter value",
            value=1.0,
            format="%.8f"
        )

    with b:
        source = st.selectbox(
            "Convert from",
            units,
            key="convert_source"
        )

    with c:
        target = st.selectbox(
            "Convert to",
            units,
            index=min(1, len(units) - 1),
            key="convert_target"
        )

    decimals = st.select_slider(
        "Decimal precision",
        options=[2, 3, 4, 5, 6, 7, 8],
        value=4
    )

    if st.button("Convert Measurement", type="primary"):

        if not math.isfinite(value):
            st.error("Enter a valid finite number.")

        else:

            if category == "Temperature":

                converted = convert_temperature(
                    value, source, target
                )

                if target == "Kelvin (K)" and converted < 0:
                    st.error("Temperature cannot be below absolute zero.")
                    converted = None

            else:

                converted = (
                    value
                    * UNIT_FACTORS[category][source]
                    / UNIT_FACTORS[category][target]
                )

            if converted is not None:

                if not math.isfinite(converted):
                    st.error("Conversion result is outside the supported range.")

                else:

                    display_result(
                        converted,
                        target,
                        f"{source} → {target}",
                        [
                            f"Original value: {value} {source}",
                            f"Converted value: {converted} {target}"
                        ],
                        decimals
                    )

                    add_record(
                        "Unit Conversion",
                        category,
                        f"{value} {source} to {target}",
                        converted,
                        target,
                        f"{source} → {target}"
                    )

                    st.success("Conversion saved to history.")


# =============================================================
# 3. MEASUREMENT CALCULATOR
# =============================================================

elif page == "Measurement Calculator":

    st.title("Measurement Calculator")
    st.caption("Calculate 2D and 3D geometric measurements.")

    dimension = st.radio(
        "Select calculation type",
        ["2D Calculations", "3D Calculations"],
        horizontal=True
    )

    decimals = st.selectbox(
        "Decimal precision",
        [2, 3, 4, 5, 6],
        index=2,
        key="calc_precision"
    )

    st.divider()

    result = None
    unit = ""
    formula = ""
    steps = []
    inputs = ""
    calculation = ""

    # ---------------------- 2D -------------------------------

    if dimension == "2D Calculations":

        calculation = st.selectbox(
            "Select 2D shape",
            [
                "Rectangle Area",
                "Square Area",
                "Triangle Area",
                "Circle Area",
                "Trapezoid Area",
                "Rectangle Perimeter",
                "Circle Circumference"
            ]
        )

        st.markdown("### Measurement Inputs")

        if calculation == "Rectangle Area":

            a, b = st.columns(2)

            length = a.number_input("Length (m)", min_value=0.0, value=1.0)
            width = b.number_input("Width (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([length, width], ["Length", "Width"]):

                    result = length * width
                    unit = "m²"
                    formula = "A = L × W"

                    steps = [
                        f"A = {length} × {width}",
                        f"A = {result} m²"
                    ]

                    inputs = f"Length={length} m; Width={width} m"

        elif calculation == "Square Area":

            side = st.number_input("Side length (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([side], ["Side length"]):

                    result = side ** 2
                    unit = "m²"
                    formula = "A = s²"

                    steps = [
                        f"A = {side}²",
                        f"A = {result} m²"
                    ]

                    inputs = f"Side={side} m"

        elif calculation == "Triangle Area":

            a, b = st.columns(2)

            base = a.number_input("Base (m)", min_value=0.0, value=1.0)
            height = b.number_input("Height (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([base, height], ["Base", "Height"]):

                    result = 0.5 * base * height
                    unit = "m²"
                    formula = "A = ½ × b × h"

                    steps = [
                        f"A = 0.5 × {base} × {height}",
                        f"A = {result} m²"
                    ]

                    inputs = f"Base={base} m; Height={height} m"

        elif calculation == "Circle Area":

            radius = st.number_input("Radius (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([radius], ["Radius"]):

                    result = math.pi * radius ** 2
                    unit = "m²"
                    formula = "A = πr²"

                    steps = [
                        f"A = π × {radius}²",
                        f"A = {result} m²"
                    ]

                    inputs = f"Radius={radius} m"

        elif calculation == "Trapezoid Area":

            a, b = st.columns(2)

            upper = a.number_input("Upper base (m)", min_value=0.0, value=1.0)
            lower = b.number_input("Lower base (m)", min_value=0.0, value=2.0)

            height = st.number_input("Height (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive(
                    [upper, lower, height],
                    ["Upper base", "Lower base", "Height"]
                ):

                    result = 0.5 * (upper + lower) * height
                    unit = "m²"
                    formula = "A = ½(a + b)h"

                    steps = [
                        f"A = 0.5 × ({upper} + {lower}) × {height}",
                        f"A = {result} m²"
                    ]

                    inputs = f"Upper={upper}; Lower={lower}; Height={height} m"

        elif calculation == "Rectangle Perimeter":

            a, b = st.columns(2)

            length = a.number_input("Length (m)", min_value=0.0, value=1.0)
            width = b.number_input("Width (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([length, width], ["Length", "Width"]):

                    result = 2 * (length + width)
                    unit = "m"
                    formula = "P = 2(L + W)"

                    steps = [
                        f"P = 2({length} + {width})",
                        f"P = {result} m"
                    ]

                    inputs = f"Length={length}; Width={width} m"

        elif calculation == "Circle Circumference":

            radius = st.number_input("Radius (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([radius], ["Radius"]):

                    result = 2 * math.pi * radius
                    unit = "m"
                    formula = "C = 2πr"

                    steps = [
                        f"C = 2 × π × {radius}",
                        f"C = {result} m"
                    ]

                    inputs = f"Radius={radius} m"

    # ---------------------- 3D -------------------------------

    else:

        calculation = st.selectbox(
            "Select 3D solid",
            [
                "Cube Volume",
                "Rectangular Prism Volume",
                "Cylinder Volume",
                "Sphere Volume",
                "Cone Volume"
            ]
        )

        st.markdown("### Measurement Inputs")

        if calculation == "Cube Volume":

            side = st.number_input("Side length (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([side], ["Side length"]):

                    result = side ** 3
                    unit = "m³"
                    formula = "V = s³"

                    steps = [
                        f"V = {side}³",
                        f"V = {result} m³"
                    ]

                    inputs = f"Side={side} m"

        elif calculation == "Rectangular Prism Volume":

            a, b, c = st.columns(3)

            length = a.number_input("Length (m)", min_value=0.0, value=1.0)
            width = b.number_input("Width (m)", min_value=0.0, value=1.0)
            height = c.number_input("Height (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive(
                    [length, width, height],
                    ["Length", "Width", "Height"]
                ):

                    result = length * width * height
                    unit = "m³"
                    formula = "V = L × W × H"

                    steps = [
                        f"V = {length} × {width} × {height}",
                        f"V = {result} m³"
                    ]

                    inputs = f"L={length}; W={width}; H={height} m"

        elif calculation == "Cylinder Volume":

            a, b = st.columns(2)

            radius = a.number_input("Radius (m)", min_value=0.0, value=1.0)
            height = b.number_input("Height (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([radius, height], ["Radius", "Height"]):

                    result = math.pi * radius ** 2 * height
                    unit = "m³"
                    formula = "V = πr²h"

                    steps = [
                        f"V = π × {radius}² × {height}",
                        f"V = {result} m³"
                    ]

                    inputs = f"Radius={radius}; Height={height} m"

        elif calculation == "Sphere Volume":

            radius = st.number_input("Radius (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([radius], ["Radius"]):

                    result = (4 / 3) * math.pi * radius ** 3
                    unit = "m³"
                    formula = "V = ⁴⁄₃πr³"

                    steps = [
                        f"V = (4/3) × π × {radius}³",
                        f"V = {result} m³"
                    ]

                    inputs = f"Radius={radius} m"

        elif calculation == "Cone Volume":

            a, b = st.columns(2)

            radius = a.number_input("Radius (m)", min_value=0.0, value=1.0)
            height = b.number_input("Height (m)", min_value=0.0, value=1.0)

            if st.button("Calculate", type="primary"):

                if validate_positive([radius, height], ["Radius", "Height"]):

                    result = (1 / 3) * math.pi * radius ** 2 * height
                    unit = "m³"
                    formula = "V = ⅓πr²h"

                    steps = [
                        f"V = (1/3) × π × {radius}² × {height}",
                        f"V = {result} m³"
                    ]

                    inputs = f"Radius={radius}; Height={height} m"

    if result is not None:

        if math.isfinite(result):

            display_result(
                result,
                unit,
                formula,
                steps,
                decimals
            )

            add_record(
                "Measurement Calculator",
                calculation,
                inputs,
                result,
                unit,
                formula
            )

            st.success("Calculation saved to Records & History.")

        else:
            st.error("The result is outside the supported numeric range.")


# =============================================================
# 4. RECORDS & HISTORY
# =============================================================

elif page == "Records & History":

    st.title("Records & History")
    st.caption("Search, filter, inspect, and manage saved calculations.")

    df = get_dataframe()

    if df.empty:

        st.info("No saved calculations are available.")

    else:

        a, b = st.columns(2)

        search = a.text_input(
            "Search records",
            placeholder="Search calculation or inputs..."
        )

        categories = ["All"] + sorted(df["Category"].unique().tolist())

        selected_category = b.selectbox(
            "Filter by category",
            categories
        )

        filtered = df.copy()

        if selected_category != "All":
            filtered = filtered[
                filtered["Category"] == selected_category
            ]

        if search.strip():

            mask = (
                filtered["Calculation"].str.contains(
                    search, case=False, na=False
                )
                |
                filtered["Inputs"].str.contains(
                    search, case=False, na=False
                )
                |
                filtered["Formula"].str.contains(
                    search, case=False, na=False
                )
            )

            filtered = filtered[mask]

        st.metric("Matching Records", len(filtered))

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.subheader("View Calculation Details")

        if not filtered.empty:

            record_ids = filtered["ID"].tolist()

            selected_id = st.selectbox(
                "Select record ID",
                record_ids
            )

            record = next(
                item for item in st.session_state.records
                if item["ID"] == selected_id
            )

            with st.container(border=True):

                st.markdown(f"**{record['Calculation']}**")

                st.write("Category:", record["Category"])
                st.write("Date:", record["Timestamp"])
                st.write("Inputs:", record["Inputs"])
                st.write("Formula:", record["Formula"])
                st.write(
                    "Result:",
                    f"{record['Result']:,.6f} {record['Unit']}"
                )

            st.subheader("Delete Records")

            if st.button("Delete Selected Record", type="secondary"):

                st.session_state.records = [
                    item for item in st.session_state.records
                    if item["ID"] != selected_id
                ]

                st.rerun()

        if st.button("Clear All Records"):

            st.session_state.records = []
            st.rerun()


# =============================================================
# 5. DATA MANAGEMENT
# =============================================================

elif page == "Data Management":

    st.title("Data Management")
    st.caption("Import and export SurveyMate calculation records.")

    df = get_dataframe()

    st.subheader("Export Records")

    st.write(f"Available records: {len(df)}")

    st.download_button(
        "⬇️ Download All Records (CSV)",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="surveymate_records.csv",
        mime="text/csv",
        disabled=df.empty
    )

    st.divider()

    st.subheader("Import Records")

    uploaded = st.file_uploader(
        "Upload a SurveyMate CSV file",
        type=["csv"]
    )

    if uploaded is not None:

        try:

            imported = pd.read_csv(uploaded)

            required_columns = [
                "Timestamp", "Category", "Calculation",
                "Inputs", "Formula", "Result", "Unit"
            ]

            missing = [
                col for col in required_columns
                if col not in imported.columns
            ]

            if missing:

                st.error(
                    "Missing columns: " + ", ".join(missing)
                )

            else:

                imported["Result"] = pd.to_numeric(
                    imported["Result"],
                    errors="coerce"
                )

                if imported["Result"].isna().any():

                    st.error("Some imported results are not valid numbers.")

                elif not imported["Result"].map(math.isfinite).all():

                    st.error("The CSV contains non-finite results.")

                else:

                    st.success("CSV structure validated.")

                    st.dataframe(
                        imported[required_columns].head(10),
                        use_container_width=True
                    )

                    if st.button("Import Valid Records", type="primary"):

                        for _, row in imported.iterrows():

                            new_id = (
                                max(
                                    [
                                        r["ID"]
                                        for r in st.session_state.records
                                    ],
                                    default=0
                                ) + 1
                            )

                            st.session_state.records.append({
                                "ID": new_id,
                                "Timestamp": str(row["Timestamp"]),
                                "Category": str(row["Category"]),
                                "Calculation": str(row["Calculation"]),
                                "Inputs": str(row["Inputs"]),
                                "Formula": str(row["Formula"]),
                                "Result": float(row["Result"]),
                                "Unit": str(row["Unit"])
                            })

                        st.success(
                            f"Successfully imported {len(imported)} records."
                        )

                        st.rerun()

        except Exception as error:

            st.error(f"Unable to process CSV: {error}")

    st.divider()

    st.info(
        "SurveyMate uses session storage. Download your records "
        "as CSV to keep a permanent copy outside the current session."
    )


# =============================================================
# 6. ABOUT
# =============================================================

elif page == "About":

    st.title("About SurveyMate")

    st.markdown("""
    SurveyMate is an Engineering Measurement and Unit Conversion
    System developed as a practical programming project for
    BES 212 – Computer Fundamentals and Programming.

    The application provides tools for engineering measurement,
    mathematical computations, unit conversions, and calculation
    record management.
    """)

    st.divider()

    st.subheader("Project Objectives")

    objectives = [
        "Provide accurate engineering measurement calculations.",
        "Simplify conversion between commonly used measurement units.",
        "Perform 2D and 3D geometric computations.",
        "Maintain organized calculation records.",
        "Demonstrate practical Python programming and data handling."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.divider()

    st.subheader("Project Information")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown("**Project Title**")
        st.write("SurveyMate")

        st.markdown("**Course**")
        st.write("BES 212")

    with c2:
        st.markdown("**System Type**")
        st.write("Engineering Mini-System")

        st.markdown("**Development Tools**")
        st.write("Python, Streamlit, Pandas")

    st.divider()

    st.subheader("Development Team")

    team = [
        {
            "name": "Niña Grace Nazareno",
            "role": "UI/UX & Layout Lead"
        },
        {
            "name": "Gerald Brandon A. Seriño",
            "role": "Logic & Core Programmer"
        },
        {
            "name": "Christian James T. Bernales",
            "role": "Data, Deployment & QA Lead"
        }
    ]

    for member in team:

        with st.container(border=True):

            a, b = st.columns([1, 4])

            a.markdown("### 👤")

            b.markdown(f"**{member['name']}**")
            b.caption(member["role"])

    st.divider()

    st.subheader("Technologies Used")

    st.write(
        "🐍 Python  •  Streamlit  •  Pandas  •  GitHub"
    )

    st.caption(
        "SurveyMate is an educational engineering computation "
        "system. Verify calculations and engineering assumptions "
        "before applying results to actual engineering projects."
    )


# ========================= FOOTER ============================

st.divider()

st.markdown(
    """
    <div style="text-align:center;color:#718096;padding:10px;">
        <b>SurveyMate</b><br>
        Engineering Measurement and Unit Conversion System<br>
        BES 212 • Computer Fundamentals and Programming
    </div>
    """,
    unsafe_allow_html=True
)
