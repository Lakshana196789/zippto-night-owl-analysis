# Zippto Night Owl (00:00–04:00 IST) — Unit Economics & Experiment Analysis

India AI Open — Round 2 submission evaluating whether Zippto should roll out blanket free night delivery.

## Executive Recommendation
**Do NOT roll out blanket free night delivery.** Night operations carry negative contribution margins (*-₹21.52/order* vs. *+₹97.17/order* daytime), Hyderabad drags performance at *-₹69.04/order*, and experiment volume lift decays from Week 1 to Week 8—indicating novelty-driven demand rather than durable profit recovery. Instead, pause or restructure Hyderabad operations and gate night delivery with a minimum basket threshold or a modest night fee.

## Deliverables
- **Live Streamlit Dashboard:** https://zippto-night-owl-analysis-h53kaagokqraonqwxphcw6.streamlit.app
- **CFO Memo (PDF):** [cfo_memo.pdf](./cfo_memo.pdf)
- **CFO Memo (Google Doc):** https://docs.google.com/document/d/13PdH4Td65yLl8Mer04JR58KeR99qRCQXK8LHIj3eHNA/edit?usp=sharing
- **Analysis & App Notebook:** [zippto_analysis.ipynb](./zippto_analysis.ipynb)

## Key Evidence (16-Week Cleaned Dataset · 316,981 Delivered Orders)
- **Unit economics:** Night contribution margin is *-₹21.52/order* (factoring in zero-order store-nights and *₹2,300/store-night* fixed cost) vs. *+₹97.17/order* during daytime. Night AOV is *₹475.08* vs. *₹575.30* daytime; night order share is *16.89%* (Bengaluru leads net GMV at *~₹32.12M*).
- **City drag:** Hyderabad is the weakest night market at *-₹69.04/order*.
- **Experiment & decay:** Free night delivery delivered a *+14.85%* lift in orders/user (p = 1.66e-10; SRM passed), but treated weekly volume decayed across Weeks 1–8.
- *Refunds & SLA:* Night refund GMV is *3.71%* vs. *1.66%* daytime (negligible daytime halo); night on-time delivery is *80.31%* vs. *66.58%* daytime.

## Data Quality & Verification Catches
- Caught *102,224 raw UTC (Z) timestamp rows* during ingestion/normalization.
- Deduplicated *3,702 duplicate order_ids*.
- Accounted for zero-order store-night fixed costs and verified refund GMV sign handling in Q2/Q9 aggregations so refunds are not double-subtracted.

## Repository Structure
- app.py — Streamlit dashboard application
- requirements.txt — Python dependencies for Streamlit Cloud
- zippto_analysis.ipynb — End-to-end cleaning, analysis, and export notebook
- cfo_memo.pdf — 1-page CFO decision memo
- answers_q1_q12.csv — Precomputed Q&A outputs for the dashboard
- cleaning_audit.csv — Data cleaning and anomaly audit log
- experiment_weekly.csv — Weekly experiment volume and lift metrics
- net_gmv_by_city.csv — City-level net GMV breakdown
- night_cm_by_city.csv — City-level night contribution margin
- night_forecast_4w.csv — 4-week night demand forecast

## Running Locally
```bash
pip install -r requirements.txt
streamlit run app.py
