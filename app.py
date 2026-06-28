import streamlit as st
import pandas as pd
import joblib

# تحميل النماذج
model_owqi = joblib.load("model_owqi.pkl")
model_wsi = joblib.load("model_wsi.pkl")
model_risk = joblib.load("model_risk.pkl")

st.set_page_config(page_title="Water Quality Assessment", layout="centered")

st.title("💧 Water Quality Assessment System")
st.write("Enter the optical sensor values to predict water quality.")

# إدخال البيانات
direct_beam = st.number_input("Direct Beam (mV)", value=60.0)
scattered_beam = st.number_input("Scattered Beam (mV)", value=20.0)
optical_contrast = st.number_input("Optical Contrast", value=85.0)
optical_balance = st.number_input("Optical Balance Factor", value=0.42)
scattering_index = st.number_input("Scattering Index", value=0.30)
attenuation_index = st.number_input("Attenuation Index", value=0.15)

if st.button("Predict"):

    data = pd.DataFrame({
        "Direct_Beam_mV": [direct_beam],
        "Scattered_Beam_mV": [scattered_beam],
        "Optical_Contrast": [optical_contrast],
        "Optical_Balance_Factor": [optical_balance],
        "Scattering_Index": [scattering_index],
        "Attenuation_Index": [attenuation_index]
    })

    owqi = model_owqi.predict(data)[0]
    wsi = model_wsi.predict(data)[0]
    risk = model_risk.predict(data)[0]

    st.success("Prediction Completed")

    st.subheader("Results")
    st.write("**OWQI:**", owqi)
    st.write("**WSI:**", wsi)
    st.write("**Risk Assessment:**", risk)