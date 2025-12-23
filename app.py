import streamlit as st
import pandas as pd
import joblib

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(
    page_title="Heart Disease Prediction",
    page_icon="❤️",
    layout="centered"
)

# ---------------- LOAD MODEL ---------------- #
model = joblib.load("KNN_heart.pkl")
scaler = joblib.load("scaler (2).pkl")
expected_columns = joblib.load("columns.pkl")

# ---------------- CUSTOM CSS ---------------- #
st.markdown(
    """
    <style>
    .main {
        background-color: #0e1117;
    }
    .title-text {
        font-size: 36px;
        font-weight: 700;
        color: #ff4b4b;
        text-align: center;
    }
    .sub-text {
        font-size: 16px;
        color: #cccccc;
        text-align: center;
        margin-bottom: 25px;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# ---------------- TITLE ---------------- #
st.markdown("<div class='title-text'>❤️ Heart Disease Prediction System</div>", unsafe_allow_html=True)
st.markdown(
    "<div class='sub-text'>Provide your health details to assess the risk of heart disease</div>",
    unsafe_allow_html=True
)

st.divider()

# ---------------- INPUT SECTION ---------------- #
st.subheader("🧍 Personal & Clinical Information")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 100, 40)
    sex = st.selectbox("Sex", ["M", "F"])
    resting_bp = st.number_input("Resting Blood Pressure (mm Hg)", 80, 200, 120)
    cholesterol = st.number_input("Cholesterol (mg/dL)", 100, 600, 200)
    fasting_bs = st.selectbox("Fasting Blood Sugar > 120 mg/dL", [0, 1])

with col2:
    chest_pain = st.selectbox("Chest Pain Type", ["ATA", "NAP", "TA", "ASY"])
    resting_ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
    max_hr = st.slider("Max Heart Rate", 60, 220, 150)
    exercise_angina = st.selectbox("Exercise-Induced Angina", ["Y", "N"])
    st_slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

oldpeak = st.slider("Oldpeak (ST Depression)", 0.0, 6.0, 1.0)

st.divider()

# ---------------- PREDICTION ---------------- #
if st.button("🔍 Predict Heart Disease Risk", use_container_width=True):

    # Raw input dictionary (LOGIC UNCHANGED)
    raw_input = {
        'Age': age,
        'RestingBP': resting_bp,
        'Cholesterol': cholesterol,
        'FastingBS': fasting_bs,
        'MaxHR': max_hr,
        'Oldpeak': oldpeak,
        'Sex_' + sex: 1,
        'ChestPainType_' + chest_pain: 1,
        'RestingECG_' + resting_ecg: 1,
        'ExerciseAngina_' + exercise_angina: 1,
        'ST_Slope_' + st_slope: 1
    }

    input_df = pd.DataFrame([raw_input])

    # Fill missing columns
    for col in expected_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[expected_columns]

    # Scale input
    scaled_input = scaler.transform(input_df)

    # Predict
    prediction = model.predict(scaled_input)[0]

    st.divider()

    # ---------------- RESULT ---------------- #
    if prediction == 1:
        st.error("⚠️ High Risk of Heart Disease detected. Please consult a medical professional.")
    else:
        st.success("✅ Low Risk of Heart Disease detected. Keep maintaining a healthy lifestyle.")

# ---------------- FOOTER ---------------- #
st.markdown(
    """
    <hr>
    <center>
    <small>
    "Early prediction enables timely prevention — data-driven insights can help save lives."
    </small>
    </center>
    """,
    unsafe_allow_html=True
)
