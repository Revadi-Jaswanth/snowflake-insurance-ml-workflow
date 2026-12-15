
import streamlit as st
import pandas as pd
import joblib
from pathlib import Path

st.set_page_config(
    page_title="Insurance Cost Predictor",
    page_icon="💰",
    layout="centered"
)

@st.cache_resource
def load_model():
    model_path = Path(__file__).parent / "insurance_model.joblib"
    return joblib.load(model_path)

model = load_model()

st.title("💰 Insurance Cost Predictor")

st.write(
    "Predict medical insurance charges using an "
    "XGBoost machine learning model trained in Snowflake."
)

st.divider()

st.subheader("Enter Customer Details")

col1, col2 = st.columns(2)

with col1:
    age = st.slider("Age", 18, 64, 25)
    sex = st.selectbox("Gender", ["male", "female"])
    bmi = st.number_input(
        "BMI", min_value=10.0,
        max_value=60.0, value=26.5
    )

with col2:
    children = st.slider("Number of Children", 0, 5, 0)
    smoker = st.selectbox("Smoker", ["no", "yes"])
    region = st.selectbox(
        "Region",
        ["southeast", "southwest",
         "northeast", "northwest"]
    )

if st.button("Predict Insurance Cost", type="primary",
             use_container_width=True):

    input_data = pd.DataFrame({
        "AGE": [age],
        "SEX": [sex],
        "BMI": [bmi],
        "CHILDREN": [children],
        "SMOKER": [smoker],
        "REGION": [region]
    })

    prediction = model.predict(input_data)[0]

    st.success("Prediction generated successfully!")

    st.metric(
        "Predicted Insurance Charges",
        f"${prediction:,.2f}"
    )

    st.caption("Model: INSURANCE_CHARGES_MODEL V2")

st.divider()

st.subheader("Model Performance")

m1, m2, m3 = st.columns(3)

m1.metric("MAE", "2762.88")
m2.metric("RMSE", "4765.35")
m3.metric("R² Score", "0.8281")

st.info(
    "Educational ML demonstration using a model "
    "trained in Snowflake. Not an actual insurance quote."
)

st.markdown(
    "[View Project on GitHub]"
    "(https://github.com/Revadi-Jaswanth/"
    "snowflake-insurance-ml-workflow)"
)

st.caption("Developed by Revadi Jaswanth")