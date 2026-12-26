import streamlit as st
import pandas as pd

st.set_page_config(page_title="Zippto Night Owl", layout="wide")
st.title("Zippto Night Owl — Executive Dashboard")

# KPI Cards (verified from notebook)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Delivered Orders (16w)", "316,981")
c2.metric("Night Order Share", "16.89%")
c3.metric("Night CM / Order", "-₹21.52", delta="Day: +₹97.17")
c4.metric("Exp. Lift (Night/User)", "+14.85%", delta="p = 1.66e-10")

# Filters
city = st.selectbox("City", ["All", "Mumbai", "Bengaluru", "Gurugram", "Hyderabad"])
band = st.selectbox("Hour Band", ["All", "Night (00:00-04:00)", "Day (04:00-24:00)"])

# City Net GMV & Night CM table
df_city = pd.DataFrame({
    "City": ["Mumbai", "Bengaluru", "Gurugram", "Hyderabad"],
    "Net GMV (INR)": [29161024.59, 28904585.83, 17013914.02, 14238113.61],
    "Night CM / Order (INR)": [-9.41, -7.48, -50.65, -69.61],
})
if city != "All":
    df_city = df_city[df_city["City"] == city]

st.subheader("City Unit Economics (Since Launch)")
st.dataframe(df_city, use_container_width=True)

# Novelty effect chart
df_week = pd.DataFrame({
    "Week": [
        "2026-09-28", "2026-10-05", "2026-10-12", "2026-10-19",
        "2026-10-26", "2026-11-02", "2026-11-09", "2026-11-16",
    ],
    "Control": [1659, 1649, 1779, 1652, 1675, 1703, 1711, 1761],
    "Free Delivery": [2287, 2117, 2012, 1908, 1863, 1934, 1856, 1777],
}).set_index("Week")

if band != "Day (04:00-24:00)":
    st.subheader("Experiment Weekly Night Orders (Novelty Effect)")
    st.line_chart(df_week)
