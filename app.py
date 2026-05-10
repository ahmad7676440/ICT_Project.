import streamlit as st

# =========================
# PAGE CONFIGURATION
# =========================

st.set_page_config(
    page_title="Mechanical Unit Converter",
    page_icon="⚙️",
    layout="wide"
)

# =========================
# CUSTOM CSS FOR GRAPHICS
# =========================

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Title Styling */
.main-title {
    text-align: center;
    font-size: 45px;
    font-weight: bold;
    color: #00e6e6;
    text-shadow: 2px 2px 8px black;
}

/* Subtitle */
.sub-title {
    text-align: center;
    font-size: 22px;
    color: #ffffff;
}

/* Information Box */
.info-box {
    background-color: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    border: 2px solid #00e6e6;
    margin-bottom: 20px;
}

/* Section Headers */
.section-header {
    color: #00ffff;
    font-size: 30px;
    font-weight: bold;
    text-shadow: 1px 1px 5px black;
}

/* Cards */
.card {
    background-color: rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 15px;
    border: 1px solid #00ffff;
    box-shadow: 0px 0px 15px rgba(0,255,255,0.3);
    margin-top: 15px;
}

/* Footer */
.footer {
    text-align: center;
    color: lightgray;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)

# =========================
# HEADER SECTION
# =========================

st.markdown('<h1 class="main-title">⚙️ Mechanical Unit Converter and Material Density Checker</h1>', unsafe_allow_html=True)

st.markdown('<p class="sub-title">Developed using Python, Streamlit, GitHub and Streamlit Cloud</p>', unsafe_allow_html=True)

# =========================
# STUDENT INFORMATION
# =========================

st.markdown("""
<div class="info-box">
    <h3>👨‍🎓 Student Information</h3>
    <p><b>Full Name:</b> Ahmad Umar</p>
    <p><b>Roll Number:</b> 25-ME-75</p>
</div>
""", unsafe_allow_html=True)

# =========================
# UNIT CONVERTER SECTION
# =========================

st.markdown('<div class="section-header">🔧 Mechanical Unit Converter</div>', unsafe_allow_html=True)

conversion_type = st.selectbox(
    "Select Conversion Type",
    ["Length", "Weight", "Temperature", "Pressure"]
)

# =========================
# LENGTH CONVERTER
# =========================

if conversion_type == "Length":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    meter = st.number_input("Enter value in meters", value=0.0)

    centimeter = meter * 100
    millimeter = meter * 1000
    inch = meter * 39.3701
    feet = meter * 3.28084

    st.success(f"Centimeters: {centimeter:.2f} cm")
    st.success(f"Millimeters: {millimeter:.2f} mm")
    st.success(f"Inches: {inch:.2f} in")
    st.success(f"Feet: {feet:.2f} ft")

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# WEIGHT CONVERTER
# =========================

elif conversion_type == "Weight":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    kg = st.number_input("Enter value in kilograms", value=0.0)

    gram = kg * 1000
    pound = kg * 2.20462
    ton = kg / 1000

    st.success(f"Grams: {gram:.2f} g")
    st.success(f"Pounds: {pound:.2f} lbs")
    st.success(f"Tons: {ton:.4f} ton")

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# TEMPERATURE CONVERTER
# =========================

elif conversion_type == "Temperature":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    celsius = st.number_input("Enter temperature in Celsius", value=0.0)

    fahrenheit = (celsius * 9/5) + 32
    kelvin = celsius + 273.15

    st.success(f"Fahrenheit: {fahrenheit:.2f} °F")
    st.success(f"Kelvin: {kelvin:.2f} K")

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# PRESSURE CONVERTER
# =========================

elif conversion_type == "Pressure":

    st.markdown('<div class="card">', unsafe_allow_html=True)

    pascal = st.number_input("Enter pressure in Pascal", value=0.0)

    bar = pascal / 100000
    psi = pascal * 0.000145038
    atm = pascal / 101325

    st.success(f"Bar: {bar:.5f} bar")
    st.success(f"PSI: {psi:.5f} psi")
    st.success(f"Atmosphere: {atm:.5f} atm")

    st.markdown('</div>', unsafe_allow_html=True)

# =========================
# MATERIAL DENSITY CHECKER
# =========================

st.markdown('<div class="section-header">🧪 Material Density Checker</div>', unsafe_allow_html=True)

materials = {
    "Steel": 7850,
    "Aluminum": 2700,
    "Copper": 8960,
    "Brass": 8500,
    "Cast Iron": 7200,
    "Titanium": 4500
}

st.markdown('<div class="card">', unsafe_allow_html=True)

material = st.selectbox(
    "Select Material",
    list(materials.keys())
)

density = materials[material]

st.info(f"Density of {material}: {density} kg/m³")

user_density = st.number_input(
    "Enter Your Measured Density Value (kg/m³)",
    value=0.0
)

if user_density > 0:

    difference = abs(user_density - density)

    if difference <= 200:
        st.success("✅ Material density is approximately CORRECT.")
    else:
        st.error("❌ Material density does NOT match standard value.")

st.markdown('</div>', unsafe_allow_html=True)

# =========================
# FOOTER
# =========================

st.markdown("""
<div class="footer">
    <hr>
    <h4>⚙️ Mechanical Engineering Web Application</h4>
    <p>Created by Ahmad Umar | Roll Number: 25-ME-75</p>
</div>
""", unsafe_allow_html=True)
