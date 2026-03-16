import streamlit as st
import joblib
import numpy as np
import pandas as pd
from streamlit_echarts import st_echarts
from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AutoGuard AI",
    page_icon="🚗",
    layout="wide"
)

# -----------------------------
# LOAD MODEL
# -----------------------------
model = joblib.load("model.pkl")

# -----------------------------
# PDF GENERATOR
# -----------------------------
def generate_pdf_report(
    mileage_km,
    engine_temp,
    battery_voltage,
    brake_wear,
    oil_quality,
    tire_pressure,
    vibration,
    days_service,
    risk_label,
    risk_score,
    health_score,
    recommendations
):
    buffer = BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)
    width, height = A4

    y = height - 50
    left = 50

    pdf.setTitle("Vehicle Maintenance Report")

    pdf.setFont("Helvetica-Bold", 18)
    pdf.drawString(left, y, "AutoGuard AI - Vehicle Maintenance Report")
    y -= 30

    pdf.setFont("Helvetica", 11)
    pdf.drawString(left, y, "Intelligent Vehicle Failure Prediction and Preventive Maintenance System")
    y -= 25

    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(left, y, "Input Parameters")
    y -= 20

    pdf.setFont("Helvetica", 11)
    inputs = [
        f"Mileage (km): {mileage_km}",
        f"Engine Temperature (°C): {engine_temp}",
        f"Battery Voltage (V): {battery_voltage}",
        f"Brake Wear (%): {brake_wear}",
        f"Oil Quality (%): {oil_quality}",
        f"Tire Pressure (PSI): {tire_pressure}",
        f"Vibration Level: {vibration}",
        f"Days Since Service: {days_service}",
    ]
    for line in inputs:
        pdf.drawString(left, y, line)
        y -= 16

    y -= 10
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(left, y, "Prediction Summary")
    y -= 20

    pdf.setFont("Helvetica", 11)
    summary = [
        f"Breakdown Risk: {risk_label}",
        f"Risk Confidence: {risk_score}%",
        f"Vehicle Health Score: {health_score}/100",
    ]
    for line in summary:
        pdf.drawString(left, y, line)
        y -= 16

    y -= 10
    pdf.setFont("Helvetica-Bold", 13)
    pdf.drawString(left, y, "Maintenance Recommendations")
    y -= 20

    pdf.setFont("Helvetica", 11)
    if recommendations:
        for rec in recommendations:
            wrapped = simpleSplit(f"• {rec}", "Helvetica", 11, width - 100)
            for wline in wrapped:
                pdf.drawString(left, y, wline)
                y -= 16
                if y < 60:
                    pdf.showPage()
                    y = height - 50
                    pdf.setFont("Helvetica", 11)
    else:
        pdf.drawString(left, y, "• No major maintenance issue detected. Continue regular maintenance.")
        y -= 16

    y -= 20
    pdf.setFont("Helvetica-Oblique", 10)
    pdf.drawString(left, y, "Generated using AutoGuard AI dashboard.")

    pdf.save()
    buffer.seek(0)
    return buffer


# -----------------------------
# STYLISH BACKGROUND + CSS
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        background-image:
            linear-gradient(rgba(4, 8, 18, 0.72), rgba(4, 8, 18, 0.84)),
            url("https://images.unsplash.com/photo-1492144534655-ae79c964c9d7?auto=format&fit=crop&w=1600&q=80");
        background-size: cover;
        background-position: center;
        background-attachment: fixed;
        background-repeat: no-repeat;
    }

    html, body, [class*="css"] {
        font-family: 'Segoe UI', sans-serif;
        color: white;
    }

    .block-container {
        padding-top: 1.2rem;
        padding-bottom: 2rem;
    }

    section[data-testid="stSidebar"] {
        background: rgba(8, 12, 24, 0.88);
        backdrop-filter: blur(14px);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    .main-title {
        font-size: 3.2rem;
        font-weight: 800;
        color: white;
        margin-bottom: 0.2rem;
        text-shadow: 0 4px 20px rgba(0,0,0,0.45);
    }

    .sub-text {
        font-size: 1.15rem;
        color: #e5e7eb;
        margin-bottom: 1rem;
    }

    .section-title {
        font-size: 2rem;
        font-weight: 800;
        margin-top: 1rem;
        margin-bottom: 1rem;
        color: white;
        text-shadow: 0 4px 18px rgba(0,0,0,0.35);
    }

    .metric-card {
        background: rgba(255, 255, 255, 0.09);
        border: 1px solid rgba(255,255,255,0.15);
        backdrop-filter: blur(12px);
        border-radius: 18px;
        padding: 24px;
        text-align: center;
        box-shadow: 0 8px 28px rgba(0,0,0,0.28);
        min-height: 165px;
    }

    .metric-label {
        color: #d1d5db;
        font-size: 1rem;
        margin-bottom: 12px;
    }

    .metric-value {
        color: white;
        font-size: 2rem;
        font-weight: 800;
    }

    .good-box {
        background: rgba(16, 185, 129, 0.20);
        border-left: 6px solid #10b981;
        padding: 16px;
        border-radius: 12px;
        color: white;
        margin-top: 12px;
        margin-bottom: 12px;
    }

    .warn-box {
        background: rgba(245, 158, 11, 0.20);
        border-left: 6px solid #f59e0b;
        padding: 16px;
        border-radius: 12px;
        color: white;
        margin-top: 12px;
        margin-bottom: 12px;
    }

    .bad-box {
        background: rgba(239, 68, 68, 0.20);
        border-left: 6px solid #ef4444;
        padding: 16px;
        border-radius: 12px;
        color: white;
        margin-top: 12px;
        margin-bottom: 12px;
    }

    .recommend-box {
        background: rgba(59, 130, 246, 0.16);
        border-left: 5px solid #3b82f6;
        padding: 12px 16px;
        border-radius: 10px;
        color: white;
        margin-bottom: 10px;
    }

    div.stButton > button {
        width: 100%;
        border-radius: 14px;
        padding: 0.85rem 1rem;
        font-size: 1.05rem;
        font-weight: 700;
        background: linear-gradient(90deg, #2563eb, #7c3aed);
        color: white;
        border: none;
        box-shadow: 0 8px 24px rgba(59,130,246,0.35);
    }

    div.stButton > button:hover {
        background: linear-gradient(90deg, #1d4ed8, #6d28d9);
        color: white;
    }

    [data-testid="stDataFrame"] {
        border-radius: 14px;
        overflow: hidden;
    }

    hr {
        border: none;
        height: 1px;
        background: rgba(255,255,255,0.14);
        margin: 1.5rem 0;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:
    st.title("🚗 AutoGuard AI")

    st.markdown("### About")
    st.write(
        "This AI system predicts vehicle breakdown risk and provides preventive maintenance recommendations."
    )

    st.markdown("### Technologies")
    st.write("""
- Python
- Machine Learning
- Random Forest
- Streamlit
- Scikit-Learn
- Pandas
- ECharts
- ReportLab
    """)

    st.markdown("### Developer")
    st.write("Karthik Revankar")

    st.markdown("### Tip")
    st.write("Use realistic values or upload a CSV file to analyze multiple vehicles at once.")

# -----------------------------
# HEADER
# -----------------------------
st.markdown(
    '<div class="main-title">🚗 AutoGuard AI</div>',
    unsafe_allow_html=True
)
st.markdown(
    '<div class="sub-text">Intelligent Vehicle Failure Prediction and Preventive Maintenance System</div>',
    unsafe_allow_html=True
)

st.markdown("---")

# -----------------------------
# INPUT + SNAPSHOT
# -----------------------------
col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown('<div class="section-title">Vehicle Input Parameters</div>', unsafe_allow_html=True)

    mileage_km = st.number_input("Mileage (km)", min_value=0, max_value=300000, value=50000)
    engine_temp = st.number_input("Engine Temperature (°C)", min_value=50, max_value=150, value=95)
    battery_voltage = st.number_input("Battery Voltage (V)", min_value=9.0, max_value=15.0, value=12.2, step=0.1)
    brake_wear = st.number_input("Brake Wear (%)", min_value=0, max_value=100, value=40)
    oil_quality = st.number_input("Oil Quality (%)", min_value=0, max_value=100, value=75)
    tire_pressure = st.number_input("Tire Pressure (PSI)", min_value=10, max_value=50, value=32)
    vibration = st.number_input("Vibration Level", min_value=0.0, max_value=2.0, value=0.3, step=0.01)
    days_service = st.number_input("Days Since Service", min_value=0, max_value=1000, value=120)

    predict_btn = st.button("Predict Breakdown Risk")

with col2:
    st.markdown('<div class="section-title">Current Vehicle Snapshot</div>', unsafe_allow_html=True)

    snapshot = pd.DataFrame({
        "Parameter": [
            "Mileage",
            "Engine Temp",
            "Battery Voltage",
            "Brake Wear",
            "Oil Quality",
            "Tire Pressure",
            "Vibration",
            "Days Since Service"
        ],
        "Value": [
            mileage_km,
            engine_temp,
            battery_voltage,
            brake_wear,
            oil_quality,
            tire_pressure,
            vibration,
            days_service
        ]
    })

    st.dataframe(snapshot, use_container_width=True, hide_index=True)

# -----------------------------
# PREDICTION
# -----------------------------
if predict_btn:
    data = np.array([[
        mileage_km,
        engine_temp,
        battery_voltage,
        brake_wear,
        oil_quality,
        tire_pressure,
        vibration,
        days_service
    ]])

    pred = model.predict(data)[0]
    prob = model.predict_proba(data)[0]
    risk_score = round(max(prob) * 100, 2)

    health_score = 100
    if battery_voltage < 11.8:
        health_score -= 15
    if engine_temp > 105:
        health_score -= 15
    if brake_wear > 70:
        health_score -= 15
    if oil_quality < 50:
        health_score -= 10
    if tire_pressure < 28:
        health_score -= 10
    if vibration > 0.6:
        health_score -= 15
    if days_service > 180:
        health_score -= 10
    if mileage_km > 80000:
        health_score -= 10

    health_score = max(0, health_score)
    risk_label = "HIGH" if pred == 1 else "LOW"

    recommendations = []
    if battery_voltage < 11.8:
        recommendations.append("Inspect or replace the battery.")
    if engine_temp > 105:
        recommendations.append("Check the engine cooling system and coolant levels.")
    if brake_wear > 70:
        recommendations.append("Replace brake pads and inspect the braking system.")
    if oil_quality < 50:
        recommendations.append("Change engine oil soon.")
    if tire_pressure < 28:
        recommendations.append("Inflate tires and inspect for punctures.")
    if vibration > 0.6:
        recommendations.append("Inspect wheel alignment, suspension, or engine mounting.")
    if days_service > 180:
        recommendations.append("Schedule a full vehicle service.")
    if mileage_km > 80000:
        recommendations.append("Perform a detailed inspection for aging components.")

    st.markdown("---")
    st.markdown('<div class="section-title">Prediction Results</div>', unsafe_allow_html=True)

    m1, m2, m3 = st.columns(3)

    with m1:
        if pred == 1:
            st.markdown(
                """
                <div class="metric-card">
                    <div class="metric-label">Breakdown Risk</div>
                    <div class="metric-value" style="color:#f87171;">HIGH</div>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown(
                """
                <div class="metric-card">
                    <div class="metric-label">Breakdown Risk</div>
                    <div class="metric-value" style="color:#34d399;">LOW</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    with m2:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Risk Confidence</div>
                <div class="metric-value">{risk_score}%</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    with m3:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">Vehicle Health Score</div>
                <div class="metric-value">{health_score}/100</div>
            </div>
            """,
            unsafe_allow_html=True
        )

    if health_score >= 80:
        st.markdown('<div class="good-box">Overall vehicle condition is good.</div>', unsafe_allow_html=True)
    elif health_score >= 60:
        st.markdown('<div class="warn-box">Vehicle needs maintenance soon.</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="bad-box">Immediate vehicle inspection is recommended.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Vehicle Health Gauge</div>', unsafe_allow_html=True)

    gauge_option = {
        "series": [
            {
                "type": "gauge",
                "min": 0,
                "max": 100,
                "progress": {"show": True, "width": 18},
                "axisLine": {"lineStyle": {"width": 18}},
                "detail": {
                    "valueAnimation": True,
                    "formatter": "{value}/100",
                    "color": "#ffffff",
                    "fontSize": 24
                },
                "data": [{"value": health_score, "name": "Health Score"}],
                "title": {"color": "#ffffff", "fontSize": 16}
            }
        ]
    }

    st_echarts(gauge_option, height="380px")

    st.markdown('<div class="section-title">Maintenance Recommendations</div>', unsafe_allow_html=True)

    if recommendations:
        for r in recommendations:
            st.markdown(f'<div class="recommend-box">• {r}</div>', unsafe_allow_html=True)
    else:
        st.markdown('<div class="good-box">No major maintenance issues detected.</div>', unsafe_allow_html=True)

    st.markdown('<div class="section-title">Parameter Visualization</div>', unsafe_allow_html=True)

    chart = pd.DataFrame({
        "Parameter": [
            "Brake Wear",
            "Oil Quality",
            "Battery ×10",
            "Engine Temp",
            "Tire Pressure",
            "Days Since Service ÷5"
        ],
        "Value": [
            brake_wear,
            oil_quality,
            battery_voltage * 10,
            engine_temp,
            tire_pressure,
            days_service / 5
        ]
    })

    st.bar_chart(chart.set_index("Parameter"))

    st.markdown('<div class="section-title">Download Maintenance Report</div>', unsafe_allow_html=True)

    pdf_file = generate_pdf_report(
        mileage_km,
        engine_temp,
        battery_voltage,
        brake_wear,
        oil_quality,
        tire_pressure,
        vibration,
        days_service,
        risk_label,
        risk_score,
        health_score,
        recommendations
    )

    st.download_button(
        label="📄 Download Maintenance Report (PDF)",
        data=pdf_file,
        file_name="vehicle_maintenance_report.pdf",
        mime="application/pdf",
        use_container_width=True
    )

# -----------------------------
# FLEET VEHICLE HEALTH ANALYZER (BOTTOM)
# -----------------------------
st.markdown("---")

st.markdown(
    '<div class="section-title">📂 Fleet Vehicle Health Analyzer</div>',
    unsafe_allow_html=True
)

uploaded_file = st.file_uploader(
    "Upload vehicle dataset (CSV file)",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    st.markdown("### Uploaded Dataset")
    st.dataframe(df, use_container_width=True)

    try:
        # Rename common uploaded column names to match model training columns
        df = df.rename(columns={
            "engine_temp": "engine_temp_c",
            "brake_wear": "brake_wear_percent",
            "oil_quality": "oil_quality_percent",
            "tire_pressure": "tire_pressure_psi",
            "vibration": "vibration_level",
            "days_service": "days_since_service"
        })

        required_columns = [
            "mileage_km",
            "engine_temp_c",
            "battery_voltage",
            "brake_wear_percent",
            "oil_quality_percent",
            "tire_pressure_psi",
            "vibration_level",
            "days_since_service"
        ]

        missing_cols = [col for col in required_columns if col not in df.columns]

        if missing_cols:
            st.error(f"Dataset format incorrect. Missing columns: {missing_cols}")
        else:
            # Keep only columns required by the model in the correct order
            model_input = df[required_columns]

            predictions = model.predict(model_input)
            probabilities = model.predict_proba(model_input)
            confidence_scores = np.max(probabilities, axis=1) * 100

            result_df = df.copy()
            result_df["Breakdown Risk"] = predictions
            result_df["Breakdown Risk Label"] = result_df["Breakdown Risk"].map({0: "Low", 1: "High"})
            result_df["Risk Confidence (%)"] = confidence_scores.round(2)

            st.markdown("### Prediction Results")
            st.dataframe(result_df, use_container_width=True)

            high_risk = result_df[result_df["Breakdown Risk"] == 1]

            st.markdown("### 🚨 High Risk Vehicles")
            if len(high_risk) > 0:
                st.dataframe(high_risk, use_container_width=True)
            else:
                st.success("No high-risk vehicles detected.")

            st.markdown("### 📊 Risk Distribution")
            risk_counts = result_df["Breakdown Risk Label"].value_counts()
            st.bar_chart(risk_counts)

    except Exception as e:
        st.error(f"Dataset format incorrect. Error: {e}")