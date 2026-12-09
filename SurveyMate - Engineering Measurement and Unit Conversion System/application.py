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

    html, body, [class*="css"], [data-testid="stAppViewContainer"] {
        font-family: 'Inter', sans-serif;
    }
    .stApp, [data-testid="stAppViewContainer"] {
        background: #F4F7FB;
        color: #172B4D;
    }
    [data-testid="stHeader"] { background: rgba(244,247,251,.95); }

    /* Main content typography: dark text on the light page background. */
    .main p, .main li, .main label, .main .stMarkdown,
    .main [data-testid="stCaptionContainer"] {
        color: #243B53;
    }
    .main h1, .main h2, .main h3, .main h4,
    .main [data-testid="stHeading"] {
        color: #102A43 !important;
        font-weight: 800 !important;
    }
    .main .stCaption, .main [data-testid="stCaptionContainer"] {
        color: #52667A !important;
    }

    /* Sidebar: white text on a dark navy background. */
    [data-testid="stSidebar"] {
        background: #102A43;
    }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3,
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span,
    [data-testid="stSidebar"] small,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: #F7FAFC !important;
    }
    [data-testid="stSidebar"] [data-testid="stCaptionContainer"] {
        color: #D5E2F0 !important;
    }

    .hero {
        padding: 1.6rem 1.8rem;
        border-radius: 18px;
        background: linear-gradient(120deg, #102A43, #176B87);
        color: #FFFFFF;
        margin-bottom: 1.2rem;
    }
    .hero h1 { color: #FFFFFF !important; margin: 0; font-size: 2.15rem; }
    .hero p { color: #EAF4FA !important; margin: .4rem 0 0 0; }
    .section-note { color: #425B76 !important; font-size: .98rem; }

    /* Metrics: dark text on white cards. */
    div[data-testid="stMetric"] {
        background: #FFFFFF !important;
        border: 1px solid #CBD5E1 !important;
        padding: 16px 18px !important;
        border-radius: 14px !important;
        box-shadow: 0 2px 8px rgba(16,42,67,.07);
    }
    div[data-testid="stMetric"] [data-testid="stMetricLabel"],
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] *,
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] p {
        color: #334E68 !important;
        opacity: 1 !important;
        font-weight: 700 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"],
    div[data-testid="stMetric"] [data-testid="stMetricValue"] * {
        color: #102A43 !important;
        opacity: 1 !important;
        font-weight: 800 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 2rem !important;
        line-height: 1.2 !important;
    }

    /* Inputs: white surface, dark entered text, readable labels. */
    .main [data-testid="stTextInput"] label,
    .main [data-testid="stNumberInput"] label,
    .main [data-testid="stSelectbox"] label,
    .main [data-testid="stTextArea"] label,
    .main [data-testid="stRadio"] label,
    .main [data-testid="stFileUploader"] label,
    .main [data-testid="stCheckbox"] label {
        color: #17324D !important;
        font-weight: 700 !important;
    }
    .main input, .main textarea {
        color: #102A43 !important;
        background: #FFFFFF !important;
        -webkit-text-fill-color: #102A43 !important;
    }
    .main input::placeholder, .main textarea::placeholder {
        color: #718096 !important;
        -webkit-text-fill-color: #718096 !important;
        opacity: 1 !important;
    }
    .main [data-baseweb="select"] > div {
        background: #FFFFFF !important;
        color: #102A43 !important;
        border-color: #AAB8C7 !important;
    }
    .main [data-baseweb="select"] * { color: #102A43 !important; }
    [data-baseweb="popover"] [role="option"] {
        color: #102A43 !important;
        background: #FFFFFF !important;
    }

    /* Buttons: white text only on the blue button surface. */
    .main .stButton button, .main .stDownloadButton button,
    .main [data-testid="stFormSubmitButton"] button {
        background: #176B87 !important;
        color: #FFFFFF !important;
        border: 1px solid #176B87 !important;
        font-weight: 700 !important;
    }
    .main .stButton button:hover, .main .stDownloadButton button:hover {
        background: #12566D !important;
        border-color: #12566D !important;
        color: #FFFFFF !important;
    }

    .result {
        background: #E8F4F8;
        border: 1px solid #B8DCE7;
        border-left: 6px solid #176B87;
        padding: 16px 20px;
        border-radius: 12px;
        color: #17324D !important;
    }
    .result b, .result h2 { color: #102A43 !important; }
    .small-muted { color: #52667A !important; font-size: .88rem; }

    /* Tables and dataframe containers. */
    [data-testid="stDataFrame"], [data-testid="stTable"] {
        border: 1px solid #D5DEE8;
        border-radius: 10px;
    }
    [data-testid="stAlert"] p { color: inherit; }
</style>
""", unsafe_allow_html=True)

# ---------------------- SESSION STATE ------------------------
if "records" not in st.session_state:
    st.session_state.records = []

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
        "Length": {
            "Millimeter (mm)": 0.001, "Centimeter (cm)": 0.01,
            "Meter (m)": 1, "Kilometer (km)": 1000,
            "Inch (in)": 0.0254, "Foot (ft)": 0.3048,
            "Yard (yd)": 0.9144, "Mile (mi)": 1609.344
        },
        "Area": {
            "Square millimeter (mm²)": 0.000001,
            "Square centimeter (cm²)": 0.0001,
            "Square meter (m²)": 1, "Hectare (ha)": 10000,
            "Square kilometer (km²)": 1000000,
            "Square inch (in²)": 0.00064516,
            "Square foot (ft²)": 0.09290304
        },
        "Volume": {
            "Milliliter (mL)": 0.000001, "Liter (L)": 0.001,
            "Cubic centimeter (cm³)": 0.000001,
            "Cubic meter (m³)": 1, "Cubic foot (ft³)": 0.0283168466,
            "US gallon (gal)": 0.0037854118
        },
        "Mass": {
            "Gram (g)": 0.001, "Kilogram (kg)": 1,
            "Metric ton (t)": 1000, "Pound (lb)": 0.45359237,
            "Ounce (oz)": 0.0283495231
        },
        "Force": {
            "Newton (N)": 1, "Kilonewton (kN)": 1000,
            "Pound-force (lbf)": 4.4482216153
        },
        "Pressure": {
            "Pascal (Pa)": 1, "Kilopascal (kPa)": 1000,
            "Megapascal (MPa)": 1000000, "Bar": 100000,
            "Atmosphere (atm)": 101325, "psi": 6894.757293
        },
        "Energy": {
            "Joule (J)": 1, "Kilojoule (kJ)": 1000,
            "Megajoule (MJ)": 1000000,
            "Watt-hour (Wh)": 3600, "Kilowatt-hour (kWh)": 3600000
        },
        "Power": {
            "Watt (W)": 1, "Kilowatt (kW)": 1000,
            "Megawatt (MW)": 1000000, "Horsepower (hp)": 745.699872
        }
    }
    return factors[category][unit]

def convert_temperature(value, from_unit, to_unit):
    """Convert temperature using Celsius as the intermediate scale."""
    if from_unit == "Celsius (°C)":
        celsius = value
    elif from_unit == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9
    else:
        celsius = value - 273.15

    if to_unit == "Celsius (°C)":
        return celsius
    if to_unit == "Fahrenheit (°F)":
        return (celsius * 9 / 5) + 32
    return celsius + 273.15

# --------------------------- SIDEBAR --------------------------
with st.sidebar:
    st.markdown("## 📐 SurveyMate")
    st.caption("ENGINEERING MEASUREMENT SYSTEM")
    st.divider()
    page = st.radio(
        "NAVIGATION",
        [
            "Dashboard",
            "Engineering Calculator",
            "Unit Converter",
            "Measurement Records",
            "Data Management",
            "About Team"
        ],
        label_visibility="visible"
    )
    st.divider()
    st.caption("BES 212 • Python & Streamlit")
    st.caption("Engineering Mini-System")

# --------------------------- HEADER ---------------------------
st.markdown("""
<div class="hero">
    <h1>SurveyMate</h1>
    <p>Engineering Measurement and Unit Conversion System</p>
</div>
""", unsafe_allow_html=True)

# =========================== DASHBOARD ========================
if page == "Dashboard":
    st.subheader("System Dashboard")
    st.markdown('<p class="section-note">Overview of calculations and unit conversions recorded in this session.</p>', unsafe_allow_html=True)

    df = records_dataframe()
    total_records = len(df)
    categories_used = df["Category"].nunique() if not df.empty else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Saved Calculations", total_records)
    c2.metric("Calculation Categories", categories_used)
    c3.metric("Latest Result", f"{df.iloc[-1]['Result']:,.3f} {df.iloc[-1]['Unit']}" if not df.empty else "—")

    st.markdown("### Recent Activity")
    if df.empty:
        st.info("No calculations yet. Open Engineering Calculator or Unit Converter to get started.")
    else:
        st.dataframe(df.tail(8).iloc[::-1], use_container_width=True, hide_index=True)

    st.markdown("### Calculations by Category")
    if df.empty:
        st.caption("A chart will appear after you save your first calculation.")
    else:
        chart_data = df.groupby("Category").size().reset_index(name="Number of Calculations")
        st.bar_chart(chart_data.set_index("Category"), use_container_width=True)

    st.markdown("### Quick Start")
    q1, q2, q3 = st.columns(3)
    q1.info("**Engineering Calculator**\n\nCalculate stress, strain, area, volume, pressure, and electrical values.")
    q2.info("**Unit Converter**\n\nConvert common engineering measurement units.")
    q3.info("**Measurement Records**\n\nReview, search, filter, and download saved calculations.")

# ===================== ENGINEERING CALCULATOR =================
elif page == "Engineering Calculator":
    st.subheader("Engineering Calculator")
    st.markdown('<p class="section-note">Select a formula, enter the required measurements, and save the result to your calculation history.</p>', unsafe_allow_html=True)

    formula = st.selectbox(
        "Select calculation",
        [
            "Rectangle Area", "Triangle Area", "Circle Area",
            "Rectangular Prism Volume", "Cylinder Volume",
            "Stress", "Strain", "Fluid Pressure",
            "Ohm's Law - Voltage", "Electrical Power"
        ]
    )
    decimals = st.selectbox("Decimal places", [2, 3, 4, 5, 6], index=2)
    st.divider()

    result = None
    result_unit = ""
    input_summary = ""

    if formula == "Rectangle Area":
        a, b = st.columns(2)
        length = a.number_input("Length (m)", min_value=0.0, value=0.0, step=0.1)
        width = b.number_input("Width (m)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate area", type="primary"):
            if length <= 0 or width <= 0:
                st.warning("Length and width must be greater than zero.")
            else:
                result = length * width
                result_unit = "m²"
                input_summary = f"Length={length} m; Width={width} m"

    elif formula == "Triangle Area":
        a, b = st.columns(2)
        base = a.number_input("Base (m)", min_value=0.0, value=0.0, step=0.1)
        height = b.number_input("Height (m)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate area", type="primary"):
            if base <= 0 or height <= 0:
                st.warning("Base and height must be greater than zero.")
            else:
                result = 0.5 * base * height
                result_unit = "m²"
                input_summary = f"Base={base} m; Height={height} m"

    elif formula == "Circle Area":
        radius = st.number_input("Radius (m)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate area", type="primary"):
            if radius <= 0:
                st.warning("Radius must be greater than zero.")
            else:
                result = math.pi * radius ** 2
                result_unit = "m²"
                input_summary = f"Radius={radius} m"

    elif formula == "Rectangular Prism Volume":
        a, b, c = st.columns(3)
        length = a.number_input("Length (m)", min_value=0.0, value=0.0, step=0.1)
        width = b.number_input("Width (m)", min_value=0.0, value=0.0, step=0.1)
        height = c.number_input("Height (m)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate volume", type="primary"):
            if min(length, width, height) <= 0:
                st.warning("All dimensions must be greater than zero.")
            else:
                result = length * width * height
                result_unit = "m³"
                input_summary = f"L={length} m; W={width} m; H={height} m"

    elif formula == "Cylinder Volume":
        a, b = st.columns(2)
        radius = a.number_input("Radius (m)", min_value=0.0, value=0.0, step=0.1)
        height = b.number_input("Height (m)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate volume", type="primary"):
            if radius <= 0 or height <= 0:
                st.warning("Radius and height must be greater than zero.")
            else:
                result = math.pi * radius ** 2 * height
                result_unit = "m³"
                input_summary = f"Radius={radius} m; Height={height} m"

    elif formula == "Stress":
        a, b = st.columns(2)
        force = a.number_input("Applied force (N)", min_value=0.0, value=0.0, step=10.0)
        area = b.number_input("Cross-sectional area (m²)", min_value=0.0, value=0.0, format="%.6f")
        if st.button("Calculate stress", type="primary"):
            if area <= 0:
                st.warning("Area must be greater than zero to avoid division by zero.")
            else:
                result = force / area
                result_unit = "Pa"
                input_summary = f"Force={force} N; Area={area} m²"

    elif formula == "Strain":
        a, b = st.columns(2)
        change = a.number_input("Change in length (m)", min_value=0.0, value=0.0, format="%.6f")
        original = b.number_input("Original length (m)", min_value=0.0, value=0.0, format="%.6f")
        if st.button("Calculate strain", type="primary"):
            if original <= 0:
                st.warning("Original length must be greater than zero.")
            else:
                result = change / original
                result_unit = "dimensionless"
                input_summary = f"Change={change} m; Original={original} m"

    elif formula == "Fluid Pressure":
        a, b = st.columns(2)
        density = a.number_input("Fluid density (kg/m³)", min_value=0.0, value=0.0, step=10.0)
        depth = b.number_input("Depth (m)", min_value=0.0, value=0.0, step=0.1)
        gravity = st.number_input("Gravitational acceleration (m/s²)", min_value=0.0, value=9.81, step=0.01)
        if st.button("Calculate pressure", type="primary"):
            if density <= 0 or depth < 0 or gravity <= 0:
                st.warning("Enter a positive density and gravity, and a non-negative depth.")
            else:
                result = density * gravity * depth
                result_unit = "Pa"
                input_summary = f"Density={density} kg/m³; Depth={depth} m; g={gravity} m/s²"

    elif formula == "Ohm's Law - Voltage":
        a, b = st.columns(2)
        current = a.number_input("Current (A)", min_value=0.0, value=0.0, step=0.1)
        resistance = b.number_input("Resistance (Ω)", min_value=0.0, value=0.0, step=1.0)
        if st.button("Calculate voltage", type="primary"):
            result = current * resistance
            result_unit = "V"
            input_summary = f"Current={current} A; Resistance={resistance} Ω"

    elif formula == "Electrical Power":
        a, b = st.columns(2)
        voltage = a.number_input("Voltage (V)", min_value=0.0, value=0.0, step=1.0)
        current = b.number_input("Current (A)", min_value=0.0, value=0.0, step=0.1)
        if st.button("Calculate power", type="primary"):
            result = voltage * current
            result_unit = "W"
            input_summary = f"Voltage={voltage} V; Current={current} A"

    if result is not None:
        if math.isfinite(result):
            st.markdown(
                f'<div class="result"><b>Calculated Result</b><h2>{format_value(result, decimals)} {result_unit}</h2></div>',
                unsafe_allow_html=True
            )
            add_record("Engineering", formula, input_summary, result, result_unit)
            st.success("Calculation saved to Measurement Records.")
        else:
            st.error("The result is outside the supported numeric range.")

    with st.expander("Formula reference"):
        formula_notes = {
            "Rectangle Area": "A = length × width",
            "Triangle Area": "A = ½ × base × height",
            "Circle Area": "A = πr²",
            "Rectangular Prism Volume": "V = length × width × height",
            "Cylinder Volume": "V = πr²h",
            "Stress": "σ = F / A",
            "Strain": "ε = change in length / original length",
            "Fluid Pressure": "P = ρgh (gauge pressure due to fluid depth)",
            "Ohm's Law - Voltage": "V = I × R",
            "Electrical Power": "P = V × I"
        }
        st.write(formula_notes[formula])
        st.caption("Check that all entered quantities use the units shown beside each input.")

# =========================== CONVERTER =========================
elif page == "Unit Converter":
    st.subheader("Engineering Unit Converter")
    st.markdown('<p class="section-note">Convert values between commonly used engineering units.</p>', unsafe_allow_html=True)

    category = st.selectbox(
        "Measurement category",
        ["Length", "Area", "Volume", "Mass", "Force", "Pressure", "Energy", "Power", "Temperature"]
    )
    if category == "Temperature":
        units = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]
    else:
        units = list({
            "Length": ["Millimeter (mm)", "Centimeter (cm)", "Meter (m)", "Kilometer (km)", "Inch (in)", "Foot (ft)", "Yard (yd)", "Mile (mi)"],
            "Area": ["Square millimeter (mm²)", "Square centimeter (cm²)", "Square meter (m²)", "Hectare (ha)", "Square kilometer (km²)", "Square inch (in²)", "Square foot (ft²)"],
            "Volume": ["Milliliter (mL)", "Liter (L)", "Cubic centimeter (cm³)", "Cubic meter (m³)", "Cubic foot (ft³)", "US gallon (gal)"],
            "Mass": ["Gram (g)", "Kilogram (kg)", "Metric ton (t)", "Pound (lb)", "Ounce (oz)"],
            "Force": ["Newton (N)", "Kilonewton (kN)", "Pound-force (lbf)"],
            "Pressure": ["Pascal (Pa)", "Kilopascal (kPa)", "Megapascal (MPa)", "Bar", "Atmosphere (atm)", "psi"],
            "Energy": ["Joule (J)", "Kilojoule (kJ)", "Megajoule (MJ)", "Watt-hour (Wh)", "Kilowatt-hour (kWh)"],
            "Power": ["Watt (W)", "Kilowatt (kW)", "Megawatt (MW)", "Horsepower (hp)"]
        }[category])

    a, b, c = st.columns([1, 1, 1])
    value = a.number_input("Value to convert", value=1.0, format="%.8f")
    from_unit = b.selectbox("From unit", units, key="from_unit")
    to_unit = c.selectbox("To unit", units, index=1 if len(units) > 1 else 0, key="to_unit")
    decimals = st.selectbox("Result decimal places", [2, 3, 4, 6, 8], index=2)

    if st.button("Convert measurement", type="primary"):
        if category == "Temperature":
            converted = convert_temperature(value, from_unit, to_unit)
            valid = not (to_unit == "Kelvin (K)" and converted < 0)
        else:
            converted = value * conversion_factor(category, from_unit) / conversion_factor(category, to_unit)
            valid = True

        if not valid:
            st.error("The result is below absolute zero and is not physically valid.")
        elif not math.isfinite(converted):
            st.error("Unable to calculate a finite conversion result.")
        else:
            st.markdown(
                f'<div class="result"><b>Conversion Result</b><h2>{format_value(value, decimals)} {from_unit} = {format_value(converted, decimals)} {to_unit}</h2></div>',
                unsafe_allow_html=True
            )
            add_record("Unit Conversion", category, f"{value} {from_unit} to {to_unit}", converted, to_unit)
            st.success("Conversion saved to Measurement Records.")

# ======================== MEASUREMENT RECORDS =================
elif page == "Measurement Records":
    st.subheader("Measurement Records")
    st.markdown('<p class="section-note">Review and filter calculations saved during this app session.</p>', unsafe_allow_html=True)

    df = records_dataframe()
    if df.empty:
        st.info("There are no saved records yet.")
    else:
        f1, f2 = st.columns(2)
        category_options = ["All"] + sorted(df["Category"].unique().tolist())
        selected_category = f1.selectbox("Filter by category", category_options)
        search_text = f2.text_input("Search calculation or input")
        filtered = df.copy()
        if selected_category != "All":
            filtered = filtered[filtered["Category"] == selected_category]
        if search_text.strip():
            mask = (
                filtered["Calculation"].str.contains(search_text, case=False, na=False)
                | filtered["Input Summary"].str.contains(search_text, case=False, na=False)
            )
            filtered = filtered[mask]

        st.metric("Matching Records", len(filtered))
        st.dataframe(filtered.iloc[::-1], use_container_width=True, hide_index=True)
        csv_data = filtered.to_csv(index=False).encode("utf-8")
        st.download_button(
            "⬇️ Download displayed records (CSV)",
            data=csv_data,
            file_name="surveymate_measurement_records.csv",
            mime="text/csv"
        )
        if st.button("Clear all calculation records", type="secondary"):
            st.session_state.records = []
            st.rerun()


# ======================== DATA MANAGEMENT =====================
elif page == "Data Management":
    st.subheader("Data Management")
    st.markdown('<p class="section-note">Export your session records or import a previously exported SurveyMate CSV file.</p>', unsafe_allow_html=True)

    df = records_dataframe()
    st.markdown("### Export calculation records")
    st.download_button(
        "⬇️ Export all calculation records",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="surveymate_all_records.csv",
        mime="text/csv",
        disabled=df.empty
    )

    st.markdown("### Import calculation records")
    uploaded = st.file_uploader("Choose a SurveyMate records CSV file", type=["csv"])
    if uploaded is not None:
        try:
            imported = pd.read_csv(uploaded)
            missing = [column for column in RECORD_COLUMNS if column not in imported.columns]
            if missing:
                st.error("This CSV is missing required columns: " + ", ".join(missing))
            else:
                st.dataframe(imported[RECORD_COLUMNS].head(10), use_container_width=True)
                if st.button("Import valid records"):
                    for _, row in imported[RECORD_COLUMNS].iterrows():
                        st.session_state.records.append({
                            "Timestamp": str(row["Timestamp"]),
                            "Category": str(row["Category"]),
                            "Calculation": str(row["Calculation"]),
                            "Input Summary": str(row["Input Summary"]),
                            "Result": float(row["Result"]),
                            "Unit": str(row["Unit"])
                        })
                    st.success(f"Imported {len(imported)} records.")
                    st.rerun()
        except Exception as exc:
            st.error(f"Unable to read this CSV file: {exc}")

    st.caption("Note: session records are kept while this app session is active. Export your CSV to retain a copy.")

# ============================== ABOUT =========================
elif page == "About Team":
    st.subheader("About SurveyMate")
    st.write(
        "SurveyMate is an engineering measurement and unit conversion mini-system "
        "developed for BES 212 – Computer Fundamentals and Programming. It helps "
        "users perform selected engineering calculations, convert measurement units, "
        "and review calculation records."
    )
    st.markdown("### Project Information")
    info1, info2 = st.columns(2)
    info1.markdown("**System Title**\n\nSurveyMate")
    info2.markdown("**System Type**\n\nEngineering Measurement and Unit Conversion System")
    st.markdown("### Group Members")
    team = pd.DataFrame([
        {"Member": "Niña Grace Nazareno", "Primary Role": "UI/UX & Layout Lead"},
        {"Member": "Gerald Brandon A. Seriño", "Primary Role": "Logic & Core Programmer"},
        {"Member": "Christian James T. Bernales", "Primary Role": "Data, Deployment & QA Lead"}
    ])
    st.dataframe(team, use_container_width=True, hide_index=True)
    st.markdown("### Technologies Used")
    st.write("Python • Streamlit • Pandas")
    st.markdown("### Important Notes")
    st.caption(
        "This mini-system is intended for educational and preliminary engineering calculations. "
        "Verify formulas, assumptions, units, and results before using them in actual engineering work."
    )

# ----------------------------- FOOTER -------------------------
st.divider()
st.caption("SurveyMate • Engineering Measurement and Unit Conversion System • BES 212")
