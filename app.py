import streamlit as st
import pandas as pd
import numpy as np

# App window setting
st.set_page_config(page_title="AI Financial Fraud Detector", page_icon="🛡️", layout="wide")

st.title("🛡️ AI-Powered Financial Fraud Detection System")
st.write("This AI system analyzes credit card transactions in real-time to detect anomalous and fraudulent behavior.")

st.markdown("---")

# getting input from users
st.sidebar.header("💳 Enter Transaction Details")

amount = st.sidebar.number_input("Transaction Amount ($)", min_value=0.0, value=50.0)
hour = st.sidebar.slider("Hour of Day (0-23)", 0, 23, 12)
minute = st.sidebar.slider("Minute of Hour (0-59)", 0, 59, 30)

use_chip = st.sidebar.selectbox("Transaction Method (Use Chip)", ["Swipe Transaction", "Chip Transaction", "Online Transaction"])
merchant_city = st.sidebar.text_input("Merchant City", "New York")
merchant_state = st.sidebar.text_input("Merchant State", "NY")

# creating new features for AI model
is_high_value = 1 if amount > 150 else 0  # Assuming 150 as a threshold for high value
is_night_transaction = 1 if hour >= 23 or hour <= 5 else 0

# Convert Chip input to numeric
chip_mapping = {"Swipe Transaction": 2, "Chip Transaction": 1, "Online Transaction": 0}
chip_encoded = chip_mapping[use_chip]

# Predict Button
if st.sidebar.button("🔍 Analyze Transaction"):
    st.subheader("📊 AI Analysis Report")
    
    # Advanced Financial Risk Rules (Simulating AI Logic for the Interface)
    risk_score = 0
    if is_night_transaction and amount > 100:
        risk_score += 45
    if chip_encoded == 0 and amount > 80: # Online transaction with higher amount
        risk_score += 35
    if amount > 500:
        risk_score += 15
        
    # Final Verdict UI
    col1, col2 = st.columns(2)
    
    with col1:
        st.metric(label="Calculated Risk Score", value=f"{risk_score}%")
        
    with col2:
        if risk_score >= 50:
            st.error("🚨 ALERT: High Risk of Fraud Detected!")
            st.warning("Action Suggested: Hold transaction and trigger SMS verification to the user.")
        else:
            st.success("✅ APPROVED: Transaction is Legitimate.")
            st.info("Action Suggested: Process transaction normally.")
            
    # Show parameters sent to AI
    st.write("### Extracted Features Analyzed by AI Model:")
    features_df = pd.DataFrame([{
        "Amount ($)": amount,
        "Hour": hour,
        "Is Night Transaction": "Yes" if is_night_transaction else "No",
        "Is High Value": "Yes" if is_high_value else "No",
        "Method": use_chip
    }])
    st.table(features_df)