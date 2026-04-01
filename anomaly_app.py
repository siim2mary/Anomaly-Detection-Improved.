import streamlit as st
import pandas as pd
import numpy as np
import time
from datetime import datetime

# 1. Page Configuration & Header
st.set_page_config(page_title="Zetheta: Anomaly Surveillance", layout="wide")
st.title("🛡️ Anomaly Detection & Fraud Surveillance System")
st.caption("Standard Operating Environment: Phase 7 Deployment")

# 2. System State Initialization (Persistence Layer)
if 'alerts' not in st.session_state:
    st.session_state.alerts = []
    st.session_state.total_scanned = 0
    st.session_state.fraud_count = 0
    st.session_state.false_positives = 0

# --- SIDEBAR: Part 1 & 2 (Data Pipeline & Statistical Controls) ---
with st.sidebar:
    st.header("⚙️ Pipeline Configuration")
    st.info("System Status: Operational")
    
    # Part 2: Statistical Algorithm Tuning
    sensitivity = st.slider("Detection Sensitivity (σ - Sigma)", 1.0, 5.0, 2.5)
    model_type = st.selectbox("ML Pattern Model (Part 3)", 
                              ["Z-Score Statistical", "Isolation Forest", "Neural Intent Engine"])
    
    st.divider()
    
    # Action Trigger: Simulate Ingesting Data
    if st.button("🚀 Ingest & Scan Transactions"):
        with st.spinner("Processing Data Pipeline..."):
            time.sleep(1)
            st.session_state.total_scanned += 150
            
            # Generate a "Simulated" Anomaly
            new_val = np.random.randint(8000, 55000)
            risk_score = round(np.random.uniform(75.0, 99.8), 2)
            
            # Part 4: Alert Scoring & Prioritization
            new_alert = {
                "id": f"TRX-{np.random.randint(10000, 99999)}",
                "time": datetime.now().strftime("%H:%M:%S"),
                "amount": f"${new_val:,}",
                "score": risk_score,
                "status": "Pending Review",
                "priority": "HIGH" if risk_score > 90 else "MEDIUM"
            }
            st.session_state.alerts.insert(0, new_alert)
            st.toast(f"Critical Alert: {new_alert['id']} flagged!")

# --- MAIN DASHBOARD: Part 7 (Surveillance Metrics) ---
m1, m2, m3, m4 = st.columns(4)
m1.metric("Total Scanned", st.session_state.total_scanned)
m2.metric("Active Alerts", len([a for a in st.session_state.alerts if a['status'] == "Pending Review"]))
m3.metric("Confirmed Fraud", st.session_state.fraud_count, delta="High Priority", delta_color="inverse")
m4.metric("False Positives", st.session_state.false_positives)

st.divider()

# --- Part 5: Investigation Workflow & Case Management ---
st.subheader("🕵️ Investigation Queue & Case Management")

if not st.session_state.alerts:
    st.info("Pipeline Clean: No anomalies currently detected.")
else:
    # Display Alerts as Expandable Cases
    for idx, alert in enumerate(st.session_state.alerts):
        # Color coding based on status
        label = "⚠️" if alert['status'] == "Pending Review" else "✅"
        
        with st.expander(f"{label} {alert['id']} | Risk: {alert['score']}% | Amount: {alert['amount']}"):
            col_info, col_act = st.columns([3, 1])
            
            with col_info:
                st.write(f"**Detected at:** {alert['time']} | **Priority:** {alert['priority']}")
                st.write(f"**ML Insight:** {model_type} detected statistical deviation outside of {sensitivity}σ threshold.")
            
            with col_act:
                if alert['status'] == "Pending Review":
                    if st.button("Flag Fraud", key=f"fraud_{idx}"):
                        alert['status'] = "CONFIRMED FRAUD"
                        st.session_state.fraud_count += 1
                        st.rerun()
                    if st.button("False Positive", key=f"fp_{idx}"):
                        alert['status'] = "FALSE POSITIVE"
                        st.session_state.false_positives += 1
                        st.rerun()
                else:
                    st.write(f"**Resolution:** {alert['status']}")

# --- Part 6: Model Tuning Visualization ---
st.divider()
st.subheader("📈 ML Model Analytics")
if st.session_state.alerts:
    scores = [a['score'] for a in st.session_state.alerts]
    st.area_chart(pd.DataFrame(scores, columns=["Risk Probability %"]))