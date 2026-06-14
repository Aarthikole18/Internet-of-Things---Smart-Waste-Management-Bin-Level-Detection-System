import streamlit as st
import random
import time
import pandas as pd
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

# Auto refresh every 3 seconds
st_autorefresh(interval=3000, key="refresh")

st.set_page_config(page_title="Smart Waste Bin System", layout="wide")

# UI Header
st.markdown("""
<h1 style='text-align:center; color:#2E86C1;'>♻ Smart Waste Management System</h1>
<p style='text-align:center;'>IoT-based Bin Level Monitoring (Simulation + Dashboard)</p>
<hr>
""", unsafe_allow_html=True)

BIN_HEIGHT = 30

# session state
if "data" not in st.session_state:
    st.session_state.data = []

# simulate sensor
def get_data():
    distance = random.uniform(2, 30)
    fill = 100 - (distance / BIN_HEIGHT * 100)
    fill = max(0, min(100, fill))

    if fill > 80:
        status = "FULL 🔴"
        color = "red"
    elif fill > 50:
        status = "HALF 🟡"
        color = "orange"
    else:
        status = "EMPTY 🟢"
        color = "green"

    return distance, fill, status, color


# button
if st.button("▶ Start Simulation"):
    for i in range(20):
        d, f, s, c = get_data()

        st.session_state.data.append({
            "Time": time.strftime("%H:%M:%S"),
            "Distance": round(d, 2),
            "Fill": round(f, 2),
            "Status": s
        })

        time.sleep(1)
        st.rerun()


df = pd.DataFrame(st.session_state.data)

# KPI section
col1, col2, col3 = st.columns(3)

if not df.empty:
    col1.metric("Latest Fill %", f"{df['Fill'].iloc[-1]:.2f}")
    col2.metric("Latest Distance", f"{df['Distance'].iloc[-1]:.2f} cm")
    col3.metric("Status", df["Status"].iloc[-1])

    st.divider()

    # ALERT BOX
    last_status = df["Status"].iloc[-1]

    if "FULL" in last_status:
        st.error("🚨 ALERT: BIN IS FULL! Immediate collection required.")
    elif "HALF" in last_status:
        st.warning("🟡 Bin is half full.")
    else:
        st.success("🟢 Bin is safe.")

    st.divider()

    # GRAPH
    fig = px.line(df, x="Time", y="Fill", title="Bin Fill Level Trend")
    st.plotly_chart(fig, use_container_width=True)

    st.divider()

    st.subheader("📊 Live Data Log")
    st.dataframe(df, use_container_width=True)

else:
    st.info("Click 'Start Simulation' to begin monitoring 🚀")