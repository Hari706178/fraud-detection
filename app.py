# =========================
# SMART PAYMENT DECISION SYSTEM
# AI + ML + DL + STREAMLIT
# =========================

import streamlit as st
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from tensorflow.keras.models import Model
from tensorflow.keras.layers import Input, Dense
import tensorflow as tf

# -------------------------
# STREAMLIT PAGE CONFIG
# -------------------------
st.set_page_config(
    page_title="AI Smart Payment Decision System",
    layout="centered"
)

st.title("💳 AI-Driven Smart Payment Decision System")
st.markdown("Industry-grade fraud & risk analysis using **ML + DL**")

# -------------------------
# STEP 1: CREATE DUMMY DATA
# -------------------------
@st.cache_resource
def generate_and_train_models():

    np.random.seed(42)

    data = pd.DataFrame({
        "amount": np.random.randint(100, 50000, 1000),
        "hour": np.random.randint(0, 24, 1000),
        "txn_count_24h": np.random.randint(1, 20, 1000),
        "avg_amount": np.random.randint(100, 20000, 1000),
        "merchant_risk": np.random.randint(0, 2, 1000),
        "fraud": np.random.randint(0, 2, 1000)
    })

    X = data.drop("fraud", axis=1)
    y = data["fraud"]

    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)

    # -------------------------
    # ML MODEL (Random Forest)
    # -------------------------
    ml_model = RandomForestClassifier(n_estimators=100)
    ml_model.fit(X_scaled, y)

    # -------------------------
    # DL MODEL (Autoencoder)
    # -------------------------
    input_dim = X_scaled.shape[1]
    input_layer = Input(shape=(input_dim,))
    encoded = Dense(8, activation="relu")(input_layer)
    decoded = Dense(input_dim, activation="linear")(encoded)

    autoencoder = Model(input_layer, decoded)
    autoencoder.compile(optimizer="adam", loss="mse")
    autoencoder.fit(
        X_scaled, X_scaled,
        epochs=15,
        batch_size=32,
        verbose=0
    )

    return ml_model, autoencoder, scaler


ml_model, dl_model, scaler = generate_and_train_models()

# -------------------------
# STEP 2: USER INPUT (NEW TRANSACTION)
# -------------------------
st.subheader("🧾 Enter New Transaction Details")

amount = st.slider("Transaction Amount (₹)", 100, 100000, 5000)
hour = st.slider("Transaction Hour", 0, 23, 14)
txn_count = st.number_input("Transactions in last 24 hours", 1, 50, 3)
avg_amount = st.number_input("Average Transaction Amount", 100, 50000, 4000)
merchant_risk = st.selectbox("Merchant Risk Level", ["Low", "High"])

merchant_risk = 1 if merchant_risk == "High" else 0

# -------------------------
# STEP 3: CHECK TRANSACTION
# -------------------------
if st.button("🔍 Check Payment Risk"):

    new_txn = np.array([[amount, hour, txn_count, avg_amount, merchant_risk]])
    new_txn_scaled = scaler.transform(new_txn)

    # ML Prediction
    fraud_prob = ml_model.predict_proba(new_txn_scaled)[0][1]

    # DL Anomaly Score
    reconstruction = dl_model.predict(new_txn_scaled)
    anomaly_score = np.mean(np.abs(new_txn_scaled - reconstruction))

    # -------------------------
    # STEP 4: RISK FUSION
    # -------------------------
    final_risk = (0.6 * fraud_prob) + (0.4 * anomaly_score)

    st.markdown("---")
    st.subheader("📊 Risk Analysis Results")

    st.metric("Fraud Probability", f"{fraud_prob*100:.2f}%")
    st.metric("Anomaly Score", f"{anomaly_score:.4f}")
    st.metric("Final Risk Score", f"{final_risk*100:.2f}%")

    # -------------------------
    # STEP 5: DECISION ENGINE
    # -------------------------
    st.markdown("---")
    st.subheader("🧠 System Decision")

    if final_risk < 0.30:
        st.success("✅ PAYMENT APPROVED")
        st.write("Low risk transaction. Payment allowed.")

    elif final_risk < 0.70:
        st.warning("⚠️ PAYMENT ON HOLD")
        st.write("Medium risk detected. OTP verification required.")

    else:
        st.error("❌ PAYMENT BLOCKED")
        st.write("High fraud risk. Transaction blocked.")

# -------------------------
# FOOTER
# -------------------------
st.markdown("---")
st.caption("Final Year Project | AI in Finance | Expo-Ready System")
