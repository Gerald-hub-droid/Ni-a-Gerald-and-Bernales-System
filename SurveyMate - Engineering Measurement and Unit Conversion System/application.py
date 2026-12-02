import streamlit as st

# ---------------------------------------------------------
# SurveyMate: Engineering Measurement and Unit Conversion System
# ---------------------------------------------------------

st.set_page_config(
    page_title="SurveyMate | Engineering Measurement System",
    page_icon="📐",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Conversion factors are based on SI units.
UNIT_GROUPS = {
    "Length": {
        "Millimeter (mm)": 0.001,
        "Centimeter (cm)": 0.01,
        "Meter (m)": 1.0,
        "Kilometer (km)": 1000.0,
        "Inch (in)": 0.0254,
        "Foot (ft)": 0.3048,
        "Yard (yd)": 0.9144,
        "Mile (mi)": 1609.344,
    },
    "Area": {
        "Square millimeter (mm²)": 0.000001,
        "Square centimeter (cm²)": 0.0001,
        "Square meter (m²)": 1.0,
        "Square kilometer (km²)": 1_000_000.0,
        "Hectare (ha)": 10_000.0,
        "Acre (ac)": 4046.8564224,
        "Square foot (ft²)": 0.09290304,
        "Square inch (in²)": 0.00064516,
    },
    "Volume": {
        "Milliliter (mL)": 0.000001,
        "Liter (L)": 0.001,
        "Cubic centimeter (cm³)": 0.000001,
        "Cubic meter (m³)": 1.0,
        "Cubic inch (in³)": 0.000016387064,
        "Cubic foot (ft³)": 0.028316846592,
        "US gallon (gal)": 0.003785411784,
    },
    "Mass": {
        "Milligram (mg)": 0.000001,
        "Gram (g)": 0.001,
        "Kilogram (kg)": 1.0,
        "Metric ton (t)": 1000.0,
        "Pound (lb)": 0.45359237,
        "Ounce (oz)": 0.028349523125,
    },
    "Speed": {
        "Meter per second (m/s)": 1.0,
        "Kilometer per hour (km/h)": 1 / 3.6,
        "Mile per hour (mph)": 0.44704,
        "Foot per second (ft/s)": 0.3048,
    },
    "Pressure": {
        "Pascal (Pa)": 1.0,
        "Kilopascal (kPa)": 1000.0,
        "Megapascal (MPa)": 1_000_000.0,
        "Bar": 100_000.0,
        "Atmosphere (atm)": 101_325.0,
        "Pound per square inch (psi)": 6894.757293,
    },
}

# Temperature is handled separately because its conversion uses offsets.
def convert_temperature(value, source, target):
    if source == "Celsius (°C)":
        celsius = value
    elif source == "Fahrenheit (°F)":
        celsius = (value - 32) * 5 / 9
    else:  # Kelvin
        celsius = value - 273.15

    if target == "Celsius (°C)":
        return celsius
    if target == "Fahrenheit (°F)":
        return celsius * 9 / 5 + 32
    return celsius + 273.15


def format_number(number):
    return f"{number:,.8f}".rstrip("0").rstrip(".") if number != 0 else "0"


def show_home():
    st.markdown(
        """
        <div class="hero">
            <div class="hero-kicker">ENGINEERING STUDENT TOOLKIT</div>
            <h1>SurveyMate</h1>
            <p class="hero-subtitle">Engineering Measurement and Unit Conversion System</p>
            <p class="hero-copy">
                A practical digital companion for converting common engineering units
                and performing basic measurement calculations.
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.subheader("Explore SurveyMate")
    cards = [
        ("📏", "Unit Converter", "Convert length, area, volume, mass, speed, pressure, and temperature."),
        ("📐", "Measurement Calculator", "Calculate perimeter, area, and volume using basic dimensions."),
        ("🧭", "Student-friendly", "A straightforward tool for common classroom and project calculations."),
    ]
    columns = st.columns(3)
    for column, (symbol, title, description) in zip(columns, cards):
        with column:
            st.markdown(
                f"""
                <div class="feature-card">
                    <div class="feature-icon">{symbol}</div>
                    <h3>{title}</h3>
                    <p>{description}</p>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.info("Choose a tool from the navigation menu to get started.")


def show_converter():
    st.title("🔄 Unit Converter")
    st.write("Convert a measurement from one unit to another.")

    category = st.selectbox("Select measurement category", list(UNIT_GROUPS.keys()) + ["Temperature"])
    value = st.number_input("Enter value", value=1.0, format="%.8f")

    if category == "Temperature":
        units = ["Celsius (°C)", "Fahrenheit (°F)", "Kelvin (K)"]
        source = st.selectbox("Convert from", units, index=0)
        target = st.selectbox("Convert to", units, index=1)
        result = convert_temperature(value, source, target)
    else:
        units = list(UNIT_GROUPS[category].keys())
        left, right = st.columns(2)
        with left:
            source = st.selectbox("Convert from", units, index=0)
        with right:
            target = st.selectbox("Convert to", units, index=1)

        base_value = value * UNIT_GROUPS[category][source]
        result = base_value / UNIT_GROUPS[category][target]

    st.markdown("### Conversion result")
    st.markdown(
        f"""
        <div class="result-panel">
            <div class="result-label">RESULT</div>
            <div class="result-value">{format_number(result)}</div>
            <div class="result-detail">{target}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    st.caption(f"{format_number(value)} {source} = {format_number(result)} {target}")


def show_measurement_calculator():
    st.title("📐 Measurement Calculator")
    st.write("Calculate basic dimensions commonly used in engineering and surveying.")

    calculation = st.selectbox(
        "Choose calculation",
        ["Rectangle: Area and Perimeter", "Triangle: Area", "Circle: Area and Circumference", "Rectangular Solid: Volume"],
    )

    st.divider()

    if calculation == "Rectangle: Area and Perimeter":
        col1, col2 = st.columns(2)
        with col1:
            length = st.number_input("Length (meters)", min_value=0.0, value=5.0, step=0.5)
        with col2:
            width = st.number_input("Width (meters)", min_value=0.0, value=3.0, step=0.5)
        if st.button("Calculate rectangle", type="primary"):
            st.success(f"Area: {length * width:,.4f} m²")
            st.info(f"Perimeter: {2 * (length + width):,.4f} m")

    elif calculation == "Triangle: Area":
        col1, col2 = st.columns(2)
        with col1:
            base = st.number_input("Base (meters)", min_value=0.0, value=6.0, step=0.5)
        with col2:
            height = st.number_input("Height (meters)", min_value=0.0, value=4.0, step=0.5)
        if st.button("Calculate triangle area", type="primary"):
            st.success(f"Area: {(base * height) / 2:,.4f} m²")

    elif calculation == "Circle: Area and Circumference":
        radius = st.number_input("Radius (meters)", min_value=0.0, value=2.0, step=0.5)
        if st.button("Calculate circle", type="primary"):
            st.success(f"Area: {3.141592653589793 * radius ** 2:,.4f} m²")
            st.info(f"Circumference: {2 * 3.141592653589793 * radius:,.4f} m")

    else:
        col1, col2, col3 = st.columns(3)
        with col1:
            length = st.number_input("Length (meters)", min_value=0.0, value=4.0, step=0.5)
        with col2:
            width = st.number_input("Width (meters)", min_value=0.0, value=3.0, step=0.5)
        with col3:
            height = st.number_input("Height (meters)", min_value=0.0, value=2.0, step=0.5)
        if st.button("Calculate volume", type="primary"):
            st.success(f"Volume: {length * width * height:,.4f} m³")


def show_about():
    st.title("ℹ️ About SurveyMate")
    st.write(
        """
        **SurveyMate: Engineering Measurement and Unit Conversion System** is a
        student-oriented application designed to make common measurement conversions
        and basic geometric calculations easier to perform.

        The system provides conversion tools for several measurement categories and
        calculators for basic geometric shapes. It is intended as a learning and
        reference tool for classroom activities and introductory engineering tasks.
        """
    )
    st.subheader("Project objectives")
    st.markdown(
        """
        - Provide a simple interface for converting commonly used measurement units.
        - Help users perform basic geometric measurement calculations.
        - Reduce repetitive manual calculations.
        - Support engineering students in classroom exercises and preliminary estimates.
        """
    )
    st.warning(
        "SurveyMate is an educational tool. Always verify critical engineering "
        "measurements and calculations using the standards and procedures required "
        "for your specific project."
    )
    st.caption("Developed as an educational project. Add your group members' names and class details here.")


# ---------------------- Styling ----------------------
st.markdown(
    """
    <style>
    .stApp {
        background: linear-gradient(135deg, #f5f8ff 0%, #f8fbff 55%, #eef5ff 100%);
    }
    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #102b4e 0%, #173f68 100%);
    }
    [data-testid="stSidebar"] * {
        color: #ffffff !important;
    }
    .hero {
        padding: 2.2rem 2.4rem;
        border-radius: 22px;
        color: white;
        background: linear-gradient(120deg, #102b4e 0%, #176b87 58%, #20a6a6 100%);
        box-shadow: 0 12px 28px rgba(16, 43, 78, 0.15);
        margin-bottom: 2rem;
    }
    .hero-kicker {
        color: #aee9ed;
        font-size: 0.78rem;
        font-weight: 800;
        letter-spacing: 0.16em;
    }
    .hero h1 {
        color: white;
        font-size: 3.2rem;
        margin: 0.3rem 0 0.1rem 0;
        font-weight: 800;
    }
    .hero-subtitle {
        color: #e2f7fa;
        font-size: 1.2rem;
        font-weight: 600;
        margin-bottom: 0.7rem;
    }
    .hero-copy {
        color: #eaf5fb;
        max-width: 760px;
        font-size: 1rem;
        margin-bottom: 0;
    }
    .feature-card {
        background: white;
        border: 1px solid #e0eaf4;
        border-radius: 17px;
        padding: 1.25rem;
        min-height: 190px;
        box-shadow: 0 5px 16px rgba(22, 55, 88, 0.06);
    }
    .feature-icon { font-size: 2rem; }
    .feature-card h3 { color: #173f68; font-size: 1.12rem; }
    .feature-card p { color: #52677d; font-size: 0.93rem; }
    .result-panel {
        background: white;
        border: 1px solid #d9e7f2;
        border-left: 6px solid #1597a5;
        border-radius: 14px;
        padding: 1.2rem 1.5rem;
        margin: 0.6rem 0 0.8rem 0;
        box-shadow: 0 5px 16px rgba(22, 55, 88, 0.06);
    }
    .result-label {
        color: #527087;
        font-size: 0.75rem;
        font-weight: 800;
        letter-spacing: 0.12em;
    }
    .result-value {
        color: #123b60;
        font-size: 2.25rem;
        font-weight: 800;
        overflow-wrap: anywhere;
    }
    .result-detail { color: #52677d; font-size: 1rem; }
    h1, h2, h3 { color: #173f68; }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------------------- Navigation ----------------------
with st.sidebar:
    st.markdown("# 📐 SurveyMate")
    st.caption("Engineering Measurement System")
    st.divider()
    page = st.radio(
        "NAVIGATION",
        ["Home", "Unit Converter", "Measurement Calculator", "About"],
        label_visibility="visible",
    )
    st.divider()
    st.caption("A practical tool for engineering students.")

if page == "Home":
    show_home()
elif page == "Unit Converter":
    show_converter()
elif page == "Measurement Calculator":
    show_measurement_calculator()
else:
    show_about()

st.markdown(
    "<div style='text-align:center;color:#7b8da0;font-size:0.8rem;padding:2rem 0 0.5rem;'>"
    "SurveyMate • Engineering Measurement and Unit Conversion System</div>",
    unsafe_allow_html=True,
)
