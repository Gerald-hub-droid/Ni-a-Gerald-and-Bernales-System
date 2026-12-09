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
    /* High-contrast metric cards */
    div[data-testid="stMetric"] {
        background: #ffffff !important;
        border: 1px solid #d8e1eb !important;
        padding: 16px 18px !important;
        border-radius: 14px !important;
        box-shadow: 0 2px 8px rgba(16, 36, 58, 0.06);
    }
    div[data-testid="stMetric"] [data-testid="stMetricLabel"],
    div[data-testid="stMetric"] [data-testid="stMetricLabel"] *,
    div[data-testid="stMetric"] label,
    div[data-testid="stMetric"] p {
        color: #334155 !important;
        opacity: 1 !important;
        font-weight: 600 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"],
    div[data-testid="stMetric"] [data-testid="stMetricValue"] *,
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] {
        color: #10243a !important;
        opacity: 1 !important;
        font-weight: 800 !important;
    }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] {
        font-size: 2.15rem !important;
        line-height: 1.2 !important;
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
            "Project Cost Estimator",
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
    st.markdown('<p class="section-note">Overview of calculations and project estimates recorded in this session.</p>', unsafe_allow_html=True)

    df = records_dataframe()
    total_records = len(df)
    total_cost = sum(item["Total Cost"] for item in st.session_state.cost_items)
    categories_used = df["Category"].nunique() if not df.empty else 0

    c1, c2, c3 = st.columns(3)
    c1.metric("Saved Calculations", total_records)
    c2.metric("Calculation Categories", categories_used)
    c3.metric("Estimated Project Cost", f"₱{total_cost:,.2f}")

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
    q3.info("**Cost Estimator**\n\nEstimate project materials and total expenses.")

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

# ======================== PROJECT COST ESTIMATOR ==============
elif page == "Project Cost Estimator":
    st.subheader("Project Cost Estimator")
    st.markdown('<p class="section-note">Estimate material expenses by entering the quantity and unit price of each item.</p>', unsafe_allow_html=True)

    with st.form("cost_item_form", clear_on_submit=True):
        a, b, c = st.columns(3)
        item_name = a.text_input("Material / item name", placeholder="e.g. Cement")
        quantity = b.number_input("Quantity", min_value=0.0, value=1.0, step=1.0)
        unit_price = c.number_input("Unit price (₱)", min_value=0.0, value=0.0, step=10.0)
        submitted = st.form_submit_button("Add item", type="primary")

    if submitted:
        if not item_name.strip():
            st.warning("Please enter a material or item name.")
        elif quantity <= 0:
            st.warning("Quantity must be greater than zero.")
        else:
            st.session_state.cost_items.append({
                "Item": item_name.strip(),
                "Quantity": quantity,
                "Unit Price (₱)": unit_price,
                "Total Cost": quantity * unit_price
            })
            st.success(f"{item_name.strip()} added to the estimate.")

    if st.session_state.cost_items:
        cost_df = pd.DataFrame(st.session_state.cost_items)
        total = cost_df["Total Cost"].sum()
        contingency = st.number_input("Contingency allowance (%)", min_value=0.0, max_value=100.0, value=5.0, step=0.5)
        allowance = total * contingency / 100
        col1, col2, col3 = st.columns(3)
        col1.metric("Materials Subtotal", f"₱{total:,.2f}")
        col2.metric("Contingency", f"₱{allowance:,.2f}")
        col3.metric("Estimated Total", f"₱{total + allowance:,.2f}")
        st.dataframe(cost_df, use_container_width=True, hide_index=True)
        st.bar_chart(cost_df.set_index("Item")[["Total Cost"]], use_container_width=True)
        st.download_button(
            "⬇️ Download Bill of Materials (CSV)",
            data=cost_df.to_csv(index=False).encode("utf-8"),
            file_name="surveymate_bill_of_materials.csv",
            mime="text/csv"
        )
        if st.button("Clear cost estimate"):
            st.session_state.cost_items = []
            st.rerun()
    else:
        st.info("Add your first material above to start a project estimate.")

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
        "review calculation records, and estimate basic project material costs."
    )
    st.markdown("### Project Information")
    info1, info2 = st.columns(2)
    info1.markdown("**System Title**\n\nSurveyMate")
    info2.markdown("**System Type**\n\nEngineering Measurement and Unit Conversion System")
    st.markdown("### Group Members")
    st.info(
        "Replace these placeholders with your actual group members' names and assigned roles before your final presentation."
    )
    team = pd.DataFrame([
        {"Member": "Member 1 – Name", "Primary Role": "UI/UX & Layout Lead"},
        {"Member": "Member 2 – Name", "Primary Role": "Logic & Core Programmer"},
        {"Member": "Member 3 – Name", "Primary Role": "Data, Deployment & QA Lead"}
    ])
    st.dataframe(team, use_container_width=True, hide_index=True)
    st.markdown("### Technologies Used")
    st.write("Python • Streamlit • Pandas")
    st.markdown("### Important Notes")
    st.caption(
        "This mini-system is intended for educational and preliminary estimation purposes. "
        "Verify engineering assumptions, units, and results before using them in real projects."
    )

# ----------------------------- FOOTER -------------------------
st.divider()
st.caption("SurveyMate • Engineering Measurement and Unit Conversion System • BES 212")
