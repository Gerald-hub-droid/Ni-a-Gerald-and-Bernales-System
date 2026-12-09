
import streamlit as st
import pandas as pd
import math
import uuid
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# ============================================================
# SURVEYMATE
# Engineering Measurement and Unit Conversion System
# BES 212 - Computer Fundamentals and Programming
# ============================================================

st.set_page_config(
    page_title="SurveyMate | Engineering Workspace",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# CONFIGURATION
# ============================================================

APP_NAME = "SurveyMate"
TIMEZONE = ZoneInfo("Asia/Manila")

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #F5F7FA;
    color: #172B3A;
}

[data-testid="stSidebar"] {
    background: #FFFFFF;
    border-right: 1px solid #E5EAF0;
}

[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #526477;
}

.main-title {
    font-size: 30px;
    font-weight: 800;
    color: #172B3A;
    letter-spacing: -1px;
}

.subtitle {
    font-size: 14px;
    color: #718096;
    margin-top: -5px;
}

.section-title {
    font-size: 19px;
    font-weight: 700;
    color: #172B3A;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: #176B87;
    letter-spacing: -1px;
}

.brand-caption {
    font-size: 10px;
    font-weight: 600;
    color: #8292A5;
    letter-spacing: 1.4px;
}

div[data-testid="stMetric"] {
    background: #FFFFFF;
    padding: 18px;
    border: 1px solid #E5EAF0;
    border-radius: 12px;
}

div[data-testid="stForm"] {
    background: #FFFFFF;
    padding: 20px;
    border: 1px solid #E5EAF0;
    border-radius: 12px;
}

.stButton > button,
.stDownloadButton > button {
    border-radius: 8px;
    font-weight: 600;
    min-height: 40px;
}

div[data-testid="stDataFrame"] {
    border: 1px solid #E5EAF0;
    border-radius: 10px;
    overflow: hidden;
}

hr {
    border-color: #E5EAF0;
}

.result-panel {
    background: #FFFFFF;
    border: 1px solid #DCE5EC;
    border-radius: 12px;
    padding: 20px;
    margin-top: 12px;
}

.result-label {
    color: #718096;
    font-size: 12px;
    font-weight: 600;
    letter-spacing: 1px;
}

.result-value {
    color: #176B87;
    font-size: 27px;
    font-weight: 800;
    margin-top: 5px;
    overflow-wrap: anywhere;
}

.formula-panel {
    background: #FFFFFF;
    border-left: 4px solid #176B87;
    padding: 15px;
    border-radius: 7px;
    margin: 10px 0;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# SESSION STATE
# ============================================================

if "records" not in st.session_state:
    st.session_state.records = []

if "latest_conversion" not in st.session_state:
    st.session_state.latest_conversion = None

if "latest_calculation" not in st.session_state:
    st.session_state.latest_calculation = None


# ============================================================
# GENERAL FUNCTIONS
# ============================================================

def now_ph():
    return datetime.now(TIMEZONE).strftime("%Y-%m-%d %H:%M:%S")


def format_number(value, decimals=4):
    if not math.isfinite(float(value)):
        return "Undefined"

    return f"{value:,.{decimals}f}"


def save_record(operation, category, details, result):
    record = {
        "ID": str(uuid.uuid4()),
        "Date": now_ph(),
        "Operation": operation,
        "Category": category,
        "Details": details,
        "Result": result
    }

    st.session_state.records.append(record)


def records_dataframe():
    return pd.DataFrame(st.session_state.records)


def page_header(title, description):
    st.markdown(
        f'<div class="main-title">{title}</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        f'<div class="subtitle">{description}</div>',
        unsafe_allow_html=True
    )

    st.write("")


# ============================================================
# UNIT CONVERSION DATA
# Base units:
# Length: meter
# Area: square meter
# Volume: cubic meter
# Mass: kilogram
# Speed: meter per second
# Pressure: Pascal
# Energy: Joule
# ============================================================

UNITS = {
    "Length": {
        "Millimeter (mm)": 0.001,
        "Centimeter (cm)": 0.01,
        "Meter (m)": 1.0,
        "Kilometer (km)": 1000.0,
        "Inch (in)": 0.0254,
        "Foot (ft)": 0.3048,
        "Yard (yd)": 0.9144,
        "Mile (mi)": 1609.344
    },

    "Area": {
        "Square millimeter (mm²)": 0.000001,
        "Square centimeter (cm²)": 0.0001,
        "Square meter (m²)": 1.0,
        "Square kilometer (km²)": 1000000.0,
        "Hectare (ha)": 10000.0,
        "Square inch (in²)": 0.00064516,
        "Square foot (ft²)": 0.09290304,
        "Acre": 4046.8564224
    },

    "Volume": {
        "Milliliter (mL)": 0.000001,
        "Liter (L)": 0.001,
        "Cubic centimeter (cm³)": 0.000001,
        "Cubic meter (m³)": 1.0,
        "Cubic inch (in³)": 0.000016387064,
        "Cubic foot (ft³)": 0.028316846592
    },

    "Mass": {
        "Milligram (mg)": 0.000001,
        "Gram (g)": 0.001,
        "Kilogram (kg)": 1.0,
        "Metric ton (t)": 1000.0,
        "Ounce (oz)": 0.028349523125,
        "Pound (lb)": 0.45359237
    },

    "Speed": {
        "Meter/second (m/s)": 1.0,
        "Kilometer/hour (km/h)": 1 / 3.6,
        "Mile/hour (mph)": 0.44704,
        "Foot/second (ft/s)": 0.3048
    },

    "Pressure": {
        "Pascal (Pa)": 1.0,
        "Kilopascal (kPa)": 1000.0,
        "Megapascal (MPa)": 1000000.0,
        "Bar": 100000.0,
        "Atmosphere (atm)": 101325.0,
        "PSI": 6894.757293
    },

    "Energy": {
        "Joule (J)": 1.0,
        "Kilojoule (kJ)": 1000.0,
        "Calorie (cal)": 4.184,
        "Kilocalorie (kcal)": 4184.0,
        "Watt-hour (Wh)": 3600.0,
        "Kilowatt-hour (kWh)": 3600000.0
    }
}

TEMPERATURE_UNITS = [
    "Celsius (°C)",
    "Fahrenheit (°F)",
    "Kelvin (K)"
]


# ============================================================
# UNIT CONVERSION FUNCTIONS
# ============================================================

def convert_temperature(value, source, target):

    if source == target:
        return value

    if source == "Celsius (°C)":
        celsius = value

    elif source == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9

    else:
        celsius = value - 273.15

    if target == "Celsius (°C)":
        return celsius

    elif target == "Fahrenheit (°F)":
        return (celsius * 9 / 5) + 32

    return celsius + 273.15


def convert_units(value, category, source, target):

    value = float(value)

    if not math.isfinite(value):
        raise ValueError("Please enter a valid finite measurement.")

    if category == "Temperature":

        if value < -273.15 and source == "Celsius (°C)":
            raise ValueError("Temperature cannot be below absolute zero.")

        if value < -459.67 and source == "Fahrenheit (°F)":
            raise ValueError("Temperature cannot be below absolute zero.")

        if value < 0 and source == "Kelvin (K)":
            raise ValueError("Kelvin cannot be negative.")

        return convert_temperature(value, source, target)

    if value < 0:
        raise ValueError(
            "Negative measurements are not allowed for this category."
        )

    base_value = value * UNITS[category][source]

    return base_value / UNITS[category][target]


# ============================================================
# GEOMETRIC CALCULATION ENGINE
# ============================================================

def calculate_geometry(shape, values):

    for key, value in values.items():
        if not math.isfinite(float(value)) or value <= 0:
            raise ValueError(
                f"{key} must be greater than zero."
            )

    if shape == "Square":

        s = values["Side"]

        return {
            "Area": s ** 2,
            "Perimeter": 4 * s
        }, {
            "Area": "A = s²",
            "Perimeter": "P = 4s"
        }

    elif shape == "Rectangle":

        l = values["Length"]
        w = values["Width"]

        return {
            "Area": l * w,
            "Perimeter": 2 * (l + w)
        }, {
            "Area": "A = L × W",
            "Perimeter": "P = 2(L + W)"
        }

    elif shape == "Triangle":

        a = values["Side A"]
        b = values["Side B"]
        c = values["Side C"]

        if a + b <= c or a + c <= b or b + c <= a:
            raise ValueError(
                "The entered sides cannot form a valid triangle."
            )

        s = (a + b + c) / 2

        area = math.sqrt(
            s * (s - a) * (s - b) * (s - c)
        )

        return {
            "Area": area,
            "Perimeter": a + b + c
        }, {
            "Area": "A = √[s(s-a)(s-b)(s-c)] (Heron's formula)",
            "Perimeter": "P = a + b + c"
        }

    elif shape == "Circle":

        r = values["Radius"]

        return {
            "Area": math.pi * r ** 2,
            "Circumference": 2 * math.pi * r
        }, {
            "Area": "A = πr²",
            "Circumference": "C = 2πr"
        }

    elif shape == "Cube":

        s = values["Side"]

        return {
            "Surface Area": 6 * s ** 2,
            "Volume": s ** 3
        }, {
            "Surface Area": "SA = 6s²",
            "Volume": "V = s³"
        }

    elif shape == "Rectangular Prism":

        l = values["Length"]
        w = values["Width"]
        h = values["Height"]

        return {
            "Surface Area": 2 * (
                l * w + l * h + w * h
            ),
            "Volume": l * w * h
        }, {
            "Surface Area": "SA = 2(LW + LH + WH)",
            "Volume": "V = L × W × H"
        }

    elif shape == "Cylinder":

        r = values["Radius"]
        h = values["Height"]

        return {
            "Surface Area": 2 * math.pi * r * (r + h),
            "Volume": math.pi * r ** 2 * h
        }, {
            "Surface Area": "SA = 2πr(r + h)",
            "Volume": "V = πr²h"
        }

    elif shape == "Cone":

        r = values["Radius"]
        h = values["Height"]

        slant = math.sqrt(r ** 2 + h ** 2)

        return {
            "Surface Area": math.pi * r * (r + slant),
            "Volume": math.pi * r ** 2 * h / 3
        }, {
            "Surface Area": "SA = πr(r + l)",
            "Volume": "V = πr²h / 3"
        }

    elif shape == "Sphere":

        r = values["Radius"]

        return {
            "Surface Area": 4 * math.pi * r ** 2,
            "Volume": (4 / 3) * math.pi * r ** 3
        }, {
            "Surface Area": "SA = 4πr²",
            "Volume": "V = 4πr³ / 3"
        }

    raise ValueError("Unsupported geometric shape.")


def result_unit(label, unit):

    if label in ["Area", "Surface Area"]:
        return f"{unit}²"

    if label == "Volume":
        return f"{unit}³"

    return unit


# ============================================================
# SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown(
        '<div class="brand">📐 SurveyMate</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="brand-caption">ENGINEERING WORKSPACE</div>',
        unsafe_allow_html=True
    )

    st.divider()

    pages = [
        "Dashboard",
        "Unit Converter",
        "Measurement Calculator",
        "Records & History",
        "Data Management",
        "About SurveyMate"
    ]

    page = st.radio(
        "MAIN MENU",
        pages,
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("**SYSTEM INFORMATION**")

    st.caption("BES 212")
    st.caption("Python + Streamlit")
    st.caption("Philippine Standard Time")

    st.divider()

    st.caption("SurveyMate © 2026")


# ============================================================
# PAGE 1: DASHBOARD
# ============================================================

if page == "Dashboard":

    page_header(
        "Dashboard",
        "Overview of your engineering measurement activities."
    )

    df = records_dataframe()

    total = len(df)

    conversions = (
        int((df["Operation"] == "Conversion").sum())
        if total else 0
    )

    calculations = (
        int((df["Operation"] == "Calculation").sum())
        if total else 0
    )

    categories = (
        int(df["Category"].nunique())
        if total else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Operations", total)
    c2.metric("Conversions", conversions)
    c3.metric("Calculations", calculations)
    c4.metric("Categories Used", categories)

    st.write("")

    left, right = st.columns([1.4, 1])

    with left:

        st.markdown("### Activity Summary")

        if not df.empty:

            activity = (
                df.groupby("Operation")
                .size()
                .reset_index(name="Operations")
            )

            st.bar_chart(
                activity,
                x="Operation",
                y="Operations"
            )

        else:
            st.info(
                "Your activity chart will appear after your first operation."
            )

    with right:

        st.markdown("### Category Usage")

        if not df.empty:

            category_data = (
                df.groupby("Category")
                .size()
                .reset_index(name="Operations")
            )

            st.bar_chart(
                category_data,
                x="Category",
                y="Operations"
            )

        else:
            st.info("No category data available yet.")

    st.divider()

    st.markdown("### Recent Activities")

    if not df.empty:

        recent = df.tail(5).iloc[::-1]

        st.dataframe(
            recent[
                ["Date", "Operation", "Category", "Details", "Result"]
            ],
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info(
            "No activities recorded. Visit Unit Converter or "
            "Measurement Calculator to get started."
        )

    st.caption(f"Last refreshed: {now_ph()} PHT")


# ============================================================
# PAGE 2: UNIT CONVERTER
# ============================================================

elif page == "Unit Converter":

    page_header(
        "Unit Converter",
        "Convert engineering measurements accurately and efficiently."
    )

    st.markdown("### Conversion Settings")

    with st.form("conversion_form"):

        category = st.selectbox(
            "Measurement Category",
            list(UNITS.keys()) + ["Temperature"]
        )

        if category == "Temperature":
            available_units = TEMPERATURE_UNITS
        else:
            available_units = list(UNITS[category].keys())

        col1, col2 = st.columns(2)

        with col1:

            value = st.number_input(
                "Measurement Value",
                value=1.0,
                format="%.8f"
            )

            source = st.selectbox(
                "From Unit",
                available_units
            )

        with col2:

            target = st.selectbox(
                "To Unit",
                available_units,
                index=min(1, len(available_units) - 1)
            )

            precision = st.selectbox(
                "Decimal Precision",
                [2, 3, 4, 6, 8],
                index=2
            )

        submitted = st.form_submit_button(
            "Convert Measurement",
            type="primary",
            use_container_width=True
        )

    if submitted:

        try:

            result = convert_units(
                value,
                category,
                source,
                target
            )

            if not math.isfinite(result):
                raise ValueError(
                    "The conversion result is outside the supported range."
                )

            result_text = (
                f"{format_number(result, precision)} {target}"
            )

            st.session_state.latest_conversion = {
                "value": value,
                "source": source,
                "target": target,
                "category": category,
                "result": result,
                "precision": precision
            }

            save_record(
                "Conversion",
                category,
                f"{value} {source} → {target}",
                result_text
            )

            st.success("Conversion completed successfully.")

        except (ValueError, OverflowError, ZeroDivisionError) as e:
            st.error(str(e))

    if st.session_state.latest_conversion:

        data = st.session_state.latest_conversion

        st.divider()

        st.markdown("### Conversion Result")

        st.markdown(
            f"""
            <div class="result-panel">
                <div class="result-label">CONVERTED MEASUREMENT</div>
                <div class="result-value">
                    {format_number(data["result"], data["precision"])}
                    {data["target"]}
                </div>
                <p style="color:#718096;font-size:13px;">
                    {data["value"]:,.8f} {data["source"]}
                    → {data["target"]}
                </p>
            </div>
            """,
            unsafe_allow_html=True
        )

        if data["category"] != "Temperature":

            factor = (
                UNITS[data["category"]][data["source"]]
                / UNITS[data["category"]][data["target"]]
            )

            st.markdown("**Conversion factor**")

            st.code(
                f"Result = {data['value']} × {factor:.12g}"
            )

        else:

            st.markdown("**Temperature conversion**")

            st.caption(
                "Temperature conversions use the appropriate "
                "Celsius-based formula."
            )


# ============================================================
# PAGE 3: MEASUREMENT CALCULATOR
# ============================================================

elif page == "Measurement Calculator":

    page_header(
        "Measurement Calculator",
        "Calculate geometric properties using engineering formulas."
    )

    st.markdown("### Select Geometric Shape")

    shape = st.selectbox(
        "Geometric Shape",
        [
            "Square",
            "Rectangle",
            "Triangle",
            "Circle",
            "Cube",
            "Rectangular Prism",
            "Cylinder",
            "Cone",
            "Sphere"
        ]
    )

    unit = st.selectbox(
        "Dimension Unit",
        ["mm", "cm", "m", "ft", "in"]
    )

    st.divider()

    st.markdown("### Input Dimensions")

    with st.form("geometry_form"):

        values = {}

        if shape in ["Square", "Cube"]:

            values["Side"] = st.number_input(
                "Side Length",
                min_value=0.0,
                value=1.0
            )

        elif shape == "Rectangle":

            c1, c2 = st.columns(2)

            values["Length"] = c1.number_input(
                "Length",
                min_value=0.0,
                value=10.0
            )

            values["Width"] = c2.number_input(
                "Width",
                min_value=0.0,
                value=5.0
            )

        elif shape == "Triangle":

            c1, c2, c3 = st.columns(3)

            values["Side A"] = c1.number_input(
                "Side A",
                min_value=0.0,
                value=3.0
            )

            values["Side B"] = c2.number_input(
                "Side B",
                min_value=0.0,
                value=4.0
            )

            values["Side C"] = c3.number_input(
                "Side C",
                min_value=0.0,
                value=5.0
            )

        elif shape in ["Circle", "Sphere"]:

            values["Radius"] = st.number_input(
                "Radius",
                min_value=0.0,
                value=5.0
            )

        elif shape == "Rectangular Prism":

            c1, c2, c3 = st.columns(3)

            values["Length"] = c1.number_input(
                "Length",
                min_value=0.0,
                value=5.0
            )

            values["Width"] = c2.number_input(
                "Width",
                min_value=0.0,
                value=4.0
            )

            values["Height"] = c3.number_input(
                "Height",
                min_value=0.0,
                value=3.0
            )

        elif shape in ["Cylinder", "Cone"]:

            c1, c2 = st.columns(2)

            values["Radius"] = c1.number_input(
                "Radius",
                min_value=0.0,
                value=3.0
            )

            values["Height"] = c2.number_input(
                "Height",
                min_value=0.0,
                value=5.0
            )

        submitted = st.form_submit_button(
            "Calculate Measurement",
            type="primary",
            use_container_width=True
        )

    if submitted:

        try:

            results, formulas = calculate_geometry(
                shape,
                values
            )

            if not all(math.isfinite(v) for v in results.values()):
                raise ValueError(
                    "The result is outside the supported calculation range."
                )

            st.session_state.latest_calculation = {
                "shape": shape,
                "unit": unit,
                "values": values,
                "results": results,
                "formulas": formulas
            }

            details = (
                ", ".join(
                    f"{key}={value} {unit}"
                    for key, value in values.items()
                )
            )

            result_summary = "; ".join(
                f"{key}: {value:.6f} "
                f"{result_unit(key, unit)}"
                for key, value in results.items()
            )

            save_record(
                "Calculation",
                shape,
                details,
                result_summary
            )

            st.success("Calculation completed successfully.")

        except (ValueError, OverflowError, ZeroDivisionError) as e:
            st.error(str(e))

    if st.session_state.latest_calculation:

        data = st.session_state.latest_calculation

        if data["shape"] == shape:

            st.divider()

            st.markdown("### Calculation Results")

            result_columns = st.columns(len(data["results"]))

            for i, (label, value) in enumerate(
                data["results"].items()
            ):

                result_columns[i].metric(
                    label,
                    f"{value:,.4f} "
                    f"{result_unit(label, data['unit'])}"
                )

            st.markdown("### Formula and Solution")

            for label, value in data["results"].items():

                st.markdown(f"**{label}**")

                st.latex(data["formulas"][label])

                st.write(
                    f"Calculated value: "
                    f"{value:,.6f} "
                    f"{result_unit(label, data['unit'])}"
                )

                st.divider()


# ============================================================
# PAGE 4: RECORDS & HISTORY
# ============================================================

elif page == "Records & History":

    page_header(
        "Records & History",
        "Review, search, filter, and manage recorded operations."
    )

    df = records_dataframe()

    if not df.empty:

        c1, c2 = st.columns(2)

        with c1:

            operation_filter = st.selectbox(
                "Filter by Operation",
                ["All", "Conversion", "Calculation"]
            )

        with c2:

            categories = ["All"] + sorted(
                df["Category"].dropna().unique().tolist()
            )

            category_filter = st.selectbox(
                "Filter by Category",
                categories
            )

        search = st.text_input(
            "Search Records",
            placeholder="Search details, category, or result..."
        )

        filtered = df.copy()

        if operation_filter != "All":
            filtered = filtered[
                filtered["Operation"] == operation_filter
            ]

        if category_filter != "All":
            filtered = filtered[
                filtered["Category"] == category_filter
            ]

        if search.strip():

            mask = filtered[
                ["Date", "Operation", "Category", "Details", "Result"]
            ].astype(str).apply(
                lambda column: column.str.contains(
                    search.strip(),
                    case=False,
                    na=False,
                    regex=False
                )
            ).any(axis=1)

            filtered = filtered[mask]

        st.markdown(
            f"**Showing {len(filtered)} of {len(df)} records**"
        )

        st.dataframe(
            filtered.sort_values("Date", ascending=False)[
                ["Date", "Operation", "Category", "Details", "Result"]
            ],
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.markdown("### Delete Records")

        record_options = {
            f"{r['Date']} | {r['Operation']} | {r['Category']} | {r['ID'][:8]}":
            r["ID"]
            for r in st.session_state.records
        }

        selected_records = st.multiselect(
            "Select records to delete",
            options=list(record_options.keys())
        )

        if st.button(
            "Delete Selected Records",
            disabled=not selected_records
        ):

            selected_ids = {
                record_options[item]
                for item in selected_records
            }

            st.session_state.records = [
                r for r in st.session_state.records
                if r["ID"] not in selected_ids
            ]

            st.success("Selected records deleted.")
            st.rerun()

        if st.button("Clear All Records"):

            st.session_state.records = []

            st.success("All records cleared.")
            st.rerun()

    else:

        st.info(
            "There are currently no saved records. "
            "Perform a conversion or calculation first."
        )


# ============================================================
# PAGE 5: DATA MANAGEMENT
# ============================================================

elif page == "Data Management":

    page_header(
        "Data Management",
        "Import and export your SurveyMate engineering records."
    )

    df = records_dataframe()

    st.markdown("### Export Data")

    st.write(
        "Download your recorded operations as a CSV file "
        "for backup or future use."
    )

    if not df.empty:

        export_df = df.drop(columns=["ID"], errors="ignore")

        csv_data = export_df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Download All Records (CSV)",
            data=csv_data,
            file_name="surveymate_records.csv",
            mime="text/csv",
            use_container_width=True
        )

    else:

        st.info("No records are currently available for export.")

    st.divider()

    st.markdown("### Import Data")

    st.write(
        "Upload a previously exported SurveyMate CSV file."
    )

    uploaded_file = st.file_uploader(
        "Choose CSV File",
        type=["csv"],
        key="csv_upload"
    )

    if uploaded_file is not None:

        try:

            imported_df = pd.read_csv(uploaded_file)

            required_columns = [
                "Date",
                "Operation",
                "Category",
                "Details",
                "Result"
            ]

            missing_columns = [
                column for column in required_columns
                if column not in imported_df.columns
            ]

            if missing_columns:

                st.error(
                    "Invalid SurveyMate file. Missing columns: "
                    + ", ".join(missing_columns)
                )

            elif imported_df.empty:

                st.warning("The uploaded CSV contains no records.")

            else:

                valid_operations = {"Conversion", "Calculation"}

                valid_rows = imported_df[
                    required_columns
                ].copy()

                valid_rows = valid_rows.dropna(
                    subset=required_columns
                )

                valid_rows = valid_rows[
                    valid_rows["Operation"].isin(valid_operations)
                ]

                st.markdown("**Import Preview**")

                st.dataframe(
                    valid_rows.head(20),
                    use_container_width=True,
                    hide_index=True
                )

                if st.button(
                    "Import Valid Records",
                    type="primary"
                ):

                    existing_keys = {
                        (
                            r["Date"],
                            r["Operation"],
                            r["Category"],
                            r["Details"],
                            r["Result"]
                        )
                        for r in st.session_state.records
                    }

                    added = 0
                    duplicates = 0

                    for _, row in valid_rows.iterrows():

                        key = (
                            str(row["Date"]),
                            str(row["Operation"]),
                            str(row["Category"]),
                            str(row["Details"]),
                            str(row["Result"])
                        )

                        if key in existing_keys:
                            duplicates += 1
                            continue

                        st.session_state.records.append({
                            "ID": str(uuid.uuid4()),
                            "Date": str(row["Date"]),
                            "Operation": str(row["Operation"]),
                            "Category": str(row["Category"]),
                            "Details": str(row["Details"]),
                            "Result": str(row["Result"])
                        })

                        existing_keys.add(key)
                        added += 1

                    st.success(
                        f"Imported {added} records. "
                        f"Skipped {duplicates} duplicates."
                    )

                    st.rerun()

                if len(valid_rows) < len(imported_df):
                    st.warning(
                        f"{len(imported_df) - len(valid_rows)} "
                        "invalid or incomplete rows will be skipped."
                    )

        except Exception as e:

            st.error(
                f"Unable to process the uploaded CSV: {e}"
            )


# ============================================================
# PAGE 6: ABOUT SURVEYMATE
# ============================================================

elif page == "About SurveyMate":

    page_header(
        "About SurveyMate",
        "Engineering Measurement and Unit Conversion System"
    )

    st.markdown("### Project Overview")

    st.write("""
    SurveyMate is a Python-based engineering measurement
    and unit conversion application developed using Streamlit.

    It provides engineering students with accessible tools
    for converting measurement units and performing basic
    geometric calculations commonly used in engineering.

    The system aims to simplify computations, improve
    measurement efficiency, and minimize manual calculation errors.
    """)

    st.divider()

    st.markdown("### Project Objectives")

    objectives = [
        "To simplify the conversion of different engineering measurement units.",
        "To provide accessible tools for basic geometric calculations.",
        "To reduce manual computation and minimize calculation errors.",
        "To develop a user-friendly application for engineering students."
    ]

    for objective in objectives:
        st.markdown(f"- {objective}")

    st.divider()

    st.markdown("### System Capabilities")

    capabilities = [
        "Length, area, volume, mass, speed, pressure, energy, and temperature conversion.",
        "Two-dimensional and three-dimensional geometric calculations.",
        "Formula-based computation results.",
        "Engineering operation records and history.",
        "CSV data import and export."
    ]

    for capability in capabilities:
        st.markdown(f"- {capability}")

    st.divider()

    st.markdown("### Technologies Used")

    col1, col2, col3 = st.columns(3)

    col1.metric("Language", "Python")
    col2.metric("Framework", "Streamlit")
    col3.metric("Data Handling", "Pandas")

    st.divider()

    st.markdown("### Project Information")

    st.write("**Project Name:** SurveyMate")
    st.write(
        "**Full Title:** Engineering Measurement and Unit Conversion System"
    )
    st.write(
        "**Course:** BES 212 – Computer Fundamentals and Programming"
    )
    st.write("**Academic Year:** 2026–2027")

    st.markdown("### Development Team")

    st.info(
        "Add your three group members' complete names and "
        "assigned responsibilities here."
    )

    st.divider()

    st.caption(
        "SurveyMate | Engineering Measurement and Unit Conversion System"
    )
