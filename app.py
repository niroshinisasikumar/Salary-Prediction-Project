import streamlit as st
import pickle
import numpy as np

# Page config
st.set_page_config(page_title="Salary Predictor website", page_icon="💼", layout="centered")

# Custom CSS (Professional UI)
st.markdown("""
    <style>
    .main {
        background-color: #0e1117;
    }
    .title {
        text-align: center;
        font-size: 40px;
        font-weight: bold;
        color: #00BFFF;
    }
    .subtitle {
        text-align: center;
        font-size: 18px;
        color: #cfcfcf;
        margin-bottom: 30px;
    }
    .stButton>button {
        background-color: #00BFFF;
        color: white;
        font-size: 16px;
        border-radius: 10px;
        padding: 10px 20px;
    }
    </style>
""", unsafe_allow_html=True)

# Title
st.markdown('<p class="title">💼 Salary Prediction System</p>', unsafe_allow_html=True)
st.markdown('<p class="subtitle">Predict your salary based on years of experience</p>', unsafe_allow_html=True)

# Load model safely
try:
    model = pickle.load(open("model.pkl", "rb"))
except:
    st.error("❌ Model not found. Run train_model.py first.")
    st.stop()

# Input Section
col1, col2 = st.columns(2)

with col1:
    experience = st.slider("📊 Years of Experience", 0, 40, 1)

with col2:
    st.write("")
    st.write("")
    predict_btn = st.button("🚀 Predict Salary")

# Prediction
if predict_btn:
    prediction = model.predict([[experience]])
    salary = int(prediction[0])

    st.success(f"💰 Estimated Salary: ₹ {salary}")

    # Extra insight
    if salary < 40000:
        st.info("🔰 Entry Level")
    elif salary < 80000:
        st.info("💼 Mid Level")
    else:
        st.info("🏆 Senior Level")

# Footer
st.markdown("---")
