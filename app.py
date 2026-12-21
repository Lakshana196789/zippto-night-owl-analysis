import pandas as pd
import streamlit as st

st.set_page_config(page_title="Zippto Night Owl", layout="wide")
st.title("Zippto Night Owl — Unit Economics & Experiment Readout")

answers = pd.read_csv("answers_q1_q12.csv")
audit = pd.read_csv("cleaning_audit.csv")
net_gmv = pd.read_csv("net_gmv_by_city.csv")
night_cm = pd.read_csv("night_cm_by_city.csv")
weekly = pd.read_csv("experiment_weekly.csv")
forecast = pd.read_csv("night_forecast_4w.csv")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Night CM / Order", "-₹21.52")
c2.metric("Day CM / Order", "+₹97.17")
c3.metric("Worst Night City", "Hyderabad (-₹69.04)")
c4.metric("Experiment Lift", "+14.85% (p=1.66e-10)")

tab1, tab2, tab3, tab4 = st.tabs(["Answers (Q1–Q12)", "Margins & GMV", "Experiment & Forecast", "Ask the Data"])

with tab1:
    st.dataframe(answers, use_container_width=True)
    st.subheader("Data Quality Audit")
    st.dataframe(audit, use_container_width=True)

with tab2:
    col_a, col_b = st.columns(2)
    col_a.subheader("Net GMV by City")
    col_a.bar_chart(net_gmv.set_index("city_clean")["net_gmv"])
    col_b.subheader("Night CM / Order by City")
    col_b.bar_chart(night_cm.set_index("city_clean")["night_cm_per_order"])

with tab3:
    st.subheader("Weekly Night Orders by Experiment Group")
    st.line_chart(weekly.set_index(weekly.columns[0]))
    st.subheader("4-Week Night Demand Forecast")
    st.line_chart(forecast.set_index("date")[["forecast_night_orders", "low_80", "high_80"]])

with tab4:
    q = st.text_input("Ask a question (e.g., worst city, refund rate, lift, utc rows)")
    if q:
        ql = q.lower()
        if "worst" in ql or "hyderabad" in ql:
            st.info("Hyderabad has the worst night contribution margin at -₹69.04/order.")
        elif "utc" in ql:
            st.info("102,224 raw rows had UTC ('Z') timestamps.")
        elif "lift" in ql or "experiment" in ql:
            st.info("Free delivery achieved +14.85% lift (diff +0.0966 orders/user, 95% CI [0.0670, 0.1262]).")
        else:
            matches = answers[answers["question"].str.lower().str.contains(ql, na=False)]
            st.dataframe(matches if len(matches) else answers.head(5), use_container_width=True)
