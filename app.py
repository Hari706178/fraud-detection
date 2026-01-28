import streamlit as st
import pandas as pd
import numpy as np
from datetime import datetime

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="AI Smart Payment Decision System",
    layout="wide"
)

# ---------------- CUSTOM STYLE ----------------
st.markdown("""
<style>
.metric-box {
    padding: 20px;
    border-radius: 12px;
    background: #111827;
    text-align: center;
}
.flag {
    padding: 6px 12px;
    border-radius: 20px;
    display: inline-block;
    margin: 4px;
    font-size: 14px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- TITLE ----------------
st.title("💳 AI-Driven Smart Payment Decision System")
st.caption("Real-time risk analysis & intelligent payment decision engine")

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- LAYOUT ----------------
left, right = st.columns([1.2, 1])

# ================= LEFT PANEL =================
with left:
    st.subheader("🧾 New Transaction")

    amount = st.slider("Transaction Amount (₹)", 100, 100000, 5000)
    hour = st.slider("Transaction Hour", 0, 23, datetime.now().hour)
    txn_count = st.number_input("Transactions in last 24 hours", 1, 50, 3)
    avg_amount = st.number_input("Average Transaction Amount", 100, 50000, 4000)
    merchant = st.selectbox("Merchant Risk Level", ["Low", "Medium", "High"])
    user_type = st.selectbox("User Profile", ["Normal User", "High Spending User"])

# ================= RISK LOGIC =================
amount_risk = min(amount / 100000, 1)
time_risk = 0.7 if hour < 6 or hour > 22 else 0.2
freq_risk = min(txn_count / 20, 1)
merchant_risk = {"Low": 0.2, "Medium": 0.5, "High": 0.8}[merchant]

if user_type == "High Spending User":
    amount_risk *= 0.7

final_risk = np.mean([amount_risk, time_risk, freq_risk, merchant_risk])

# ================= RIGHT PANEL =================
with right:
    st.subheader("📊 Real-Time Risk Monitor")

    st.progress(final_risk)

    st.metric("Final Risk Score", f"{final_risk*100:.1f}%")

    # -------- FLAGS --------
    st.markdown("### 🚩 Behavior Flags")
    flags = []
    if amount > avg_amount * 2:
        flags.append("⚠️ High Amount")
    if hour < 6 or hour > 22:
        flags.append("🌙 Odd Hour")
    if txn_count > 10:
        flags.append("🔁 High Frequency")
    if merchant == "High":
        flags.append("🏪 Risky Merchant")

    if flags:
        for f in flags:
            st.markdown(f"<span class='flag'>{f}</span>", unsafe_allow_html=True)
    else:
        st.success("No abnormal behavior detected")

    # -------- DECISION --------
    st.markdown("### 🧠 System Decision")
    if final_risk < 0.3:
        decision = "APPROVED"
        st.success("✅ Payment Approved")
    elif final_risk < 0.7:
        decision = "VERIFICATION"
        st.warning("⚠️ OTP Verification Required")
    else:
        decision = "BLOCKED"
        st.error("❌ Payment Blocked")

# ---------------- SAVE TRANSACTION ----------------
if st.button("💾 Process Transaction"):
    st.session_state.history.append({
        "Time": datetime.now().strftime("%H:%M:%S"),
        "Amount": amount,
        "Risk %": round(final_risk*100, 1),
        "Decision": decision
    })
    st.toast("Transaction recorded successfully")

# ---------------- HISTORY ----------------
st.markdown("---")
st.subheader("📁 Transaction History (Audit Trail)")

if st.session_state.history:
    df = pd.DataFrame(st.session_state.history)
    st.dataframe(df, use_container_width=True)
else:
    st.info("No transactions recorded yet.")

