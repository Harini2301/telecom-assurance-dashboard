import streamlit as st
import pandas as pd

# ------------------------------------------------------------
# 📡 TELECOM SERVICE ASSURANCE DASHBOARD
# ------------------------------------------------------------

st.set_page_config(page_title="Telecom Assurance", layout="wide")
st.title("📡 Telecom Service Assurance Dashboard")
st.markdown("Monitor SNMP metrics, SLA compliance, and AI-based QoS predictions — all in one place.")

# ------------------------------------------------------------
# Load the data
# ------------------------------------------------------------
snmp = pd.read_csv("snmp_data.csv")
sla = pd.read_csv("sla_results.csv")
qos = pd.read_csv("qos_predictions.csv")

# ------------------------------------------------------------
# SNMP Metrics Section
# ------------------------------------------------------------
st.header("📊 SNMP Metrics")
st.dataframe(snmp)

# Line chart for latency and packet loss trends
st.subheader("📈 Latency & Packet Loss Trends")
st.line_chart(snmp[["latency_ms", "packet_loss"]])

# CPU usage trend
st.subheader("⚙️ CPU Usage Trend")
st.line_chart(snmp["cpu_usage"])

# ------------------------------------------------------------
# SLA Compliance Section
# ------------------------------------------------------------
st.header("📜 SLA Compliance Results")
st.dataframe(sla[["device", "SLA_Status"]])

# Bar chart for compliance summary
st.subheader("📉 SLA Compliance Summary")
sla_counts = sla["SLA_Status"].value_counts()
st.bar_chart(sla_counts)

# ------------------------------------------------------------
# QoS Prediction Section
# ------------------------------------------------------------
st.header("🤖 QoS Prediction Results")

bad = qos[qos["Predicted_QoS_Bad"] == 1].shape[0]
good = qos[qos["Predicted_QoS_Bad"] == 0].shape[0]

col1, col2 = st.columns(2)
with col1:
    st.metric("Good QoS Samples ✅", good)
with col2:
    st.metric("Bad QoS Predictions ⚠️", bad)

# Bar visualization of QoS summary
st.subheader("📊 QoS Prediction Summary")
qos_summary = pd.DataFrame({"QoS_Status": ["Good", "Bad"], "Count": [good, bad]})
st.bar_chart(qos_summary.set_index("QoS_Status"))

# ------------------------------------------------------------
# Footer
# ------------------------------------------------------------
st.markdown("---")
st.markdown("**Developed as an Open-Source Telecom Service Assurance Platform** using SNMP, RESTCONF & AI (Scikit-learn).")
