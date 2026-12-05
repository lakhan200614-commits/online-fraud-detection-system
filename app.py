import streamlit as st
import pandas as pd
import joblib

st.set_page_config(page_title="Fraud Detection System", page_icon="💳")

st.title("💳 Fraud Detection System")
st.write("Enter transaction details below to check whether it is Fraud or Not Fraud.")

# Load model and preprocessor
try:
    model = joblib.load("fraud_model.pkl")
    preprocessor = joblib.load("preprocessor.pkl")
except Exception as e:
    st.error("Could not load the model files. Run np.ipynb first.")
    st.code(str(e))
    st.stop()

# Transaction input
col1, col2 = st.columns(2)

with col1:
    amount = st.number_input("Transaction Amount", min_value=0.0, value=100.0)
    txn_type = st.selectbox("Transaction Type", ["Online", "POS", "Bank Transfer", "ATM Withdrawal"])
    balance = st.number_input("Account Balance", min_value=0.0, value=50000.0)
    device = st.selectbox("Device Type", ["Mobile", "Laptop", "Tablet"])
    location = st.selectbox("Location", ["Mumbai", "London", "New York", "Tokyo", "Sydney"])
    merchant = st.selectbox("Merchant Category", ["Clothing", "Groceries", "Restaurants", "Electronics", "Travel"])
    card_type = st.selectbox("Card Type", ["Visa", "Mastercard", "Amex", "Discover"])
    card_age = st.number_input("Card Age", min_value=0, value=120)
    auth = st.selectbox("Authentication Method", ["PIN", "OTP", "Password", "Biometric"])

with col2:
    daily_count = st.number_input("Daily Transaction Count", min_value=0, value=7)
    avg_7d = st.number_input("Average Transaction Amount (7 days)", min_value=0.0, value=250.0)
    failed_7d = st.number_input("Failed Transaction Count (7 days)", min_value=0, value=1)
    distance = st.number_input("Transaction Distance", min_value=0.0, value=2500.0)
    risk = st.slider("Risk Score", 0.0, 1.0, 0.5)
    ip_flag = st.selectbox("IP Address Flag", ["No", "Yes"])
    previous = st.selectbox("Previous Fraudulent Activity", ["No", "Yes"])
    weekend = st.selectbox("Is Weekend", ["No", "Yes"])

# Prediction
if st.button("🔍 Check Transaction", use_container_width=True):
    yes_no = {"No": 0, "Yes": 1}

    data = pd.DataFrame([{
        "Transaction_Amount": amount,
        "Transaction_Type": txn_type,
        "Account_Balance": balance,
        "Device_Type": device,
        "Location": location,
        "Merchant_Category": merchant,
        "IP_Address_Flag": yes_no[ip_flag],
        "Previous_Fraudulent_Activity": yes_no[previous],
        "Daily_Transaction_Count": daily_count,
        "Avg_Transaction_Amount_7d": avg_7d,
        "Failed_Transaction_Count_7d": failed_7d,
        "Card_Type": card_type,
        "Card_Age": card_age,
        "Transaction_Distance": distance,
        "Authentication_Method": auth,
        "Risk_Score": risk,
        "Is_Weekend": yes_no[weekend],
    }])

    try:
        features = preprocessor.transform(data)
        prediction = model.predict(features)[0]
        probability = model.predict_proba(features)[0][1]

        if prediction == 1:
            st.error("🚨 This transaction is FRAUD")
        else:
            st.success("✅ This transaction is NOT FRAUD")

        st.write(f"Fraud probability: {probability:.1%}")

    except Exception as e:
        st.error("Prediction error:")
        st.code(str(e))
