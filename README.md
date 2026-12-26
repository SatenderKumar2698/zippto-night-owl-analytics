# zippto-night-owl-analytics
India AI Open Round 2 - Zippto Night Owl analysis

# Zippto Night Owl — Analytics & Experiment Readout

End-to-end profitability, data quality, and A/B experiment analysis for Zippto's midnight-to-4 AM delivery pilot (India AI Open Round 2 submission).

## Live Links
- **Interactive Dashboard:** [Open Streamlit Dashboard](https://zippto-night-owl-analytics-f8drqxf7we7tkjqjcdz79d.streamlit.app/)
- **Report & CFO Memo:** [Open Google Doc Report](https://docs.google.com/document/d/1sjMQ_kHu-69hvYsBcMB0IALd5Y21JBJXK_37VopWe1M/edit?usp=sharing)


## Key Findings
- **Blanket free night delivery is unprofitable:** Night CM/order is **-₹21.52** vs **+₹97.17** for day orders (including ₹2,300/store/night fixed cost). Hyderabad (**-₹69.61**) and Gurugram (**-₹50.65**) drive the largest losses.
- **Statistically significant lift, strong novelty effect:** Free delivery lifted night orders by **+14.85%** (+0.0966 orders/user; Welch t-test `p = 1.66e-10`), but weekly lift faded from **+37.85%** in Week 1 to **+0.91%** by Week 8.
- **Data cleaning:** Processed **340,249** raw rows — converted **102,224** UTC rows to IST (+5:30), removed **1,133** exact duplicates and **911** test rows, standardized 13 city spellings into 4 cities, and joined refund rows separately. Final delivered orders: **316,981**.

## Repository Structure
- `analysis.ipynb` — Full reproducible data cleaning, unit economics, 12 business questions, and Welch t-test notebook.
- `app.py` — Streamlit interactive dashboard.
- `requirements.txt` — Python dependencies for running the dashboard.

## Recommendation
Do not roll out blanket free night delivery. Test minimum-cart thresholds, consolidate low-volume night stores in Hyderabad and Gurugram, and audit high night refund orders (3.71% vs 1.66% day).
