⚡ Supply Chain SLA Leakage Sentinel 🚀

💡 What Is This Project?

Supply Chain SLA Leakage Sentinel is a hands-on Streamlit analytics application built to catch hidden operational and revenue leaks inside raw order, payment, and delivery records 📊. Instead of trusting raw numbers blindly, it separates dirty or unverified rows, measures delivery delays against Service Level Agreement (SLA) targets, and tracks uninterrupted clean-delivery streaks per merchant.

🎯 Real Purpose Behind the Build

In real-world operations, raw data is rarely clean—orders get cancelled, payments fail or get refunded, amounts come in as zero, negative, or NULL, and deliveries slip past promised SLA timelines ⚠️. The real purpose of this project is to turn messy operational logs into clean, trustworthy numbers so teams see genuine verified revenue, true fulfillment delay risk, and consistent merchant performance rather than inflated or misleading totals.

⚙️ How It Works Step by Step

Data Ingestion & Validation sla_leakage_sentinel.py

1. Loads either the built-in sample dataset or a user-uploaded CSV file containing order, merchant, payment, and delivery timing columns.
2. Checks for missing values, zero or negative amounts, cancelled orders, and failed or non-successful payments.

Dirty Data Quarantine

1. Moves invalid or unverified entries into a separate quarantine view so bad rows are visible for inspection without corrupting clean revenue or SLA metrics.
2. Keeps verified rows clean and consistent for downstream analysis.

SLA Breach & Leakage Scoring

1. Compares actual delivery days against target SLA days to spot delayed orders.
2. Computes delay days and financial exposure so high-risk SLA leaks stand out immediately.

Consecutive Clean Streak Detection

1. Tracks merchant activity across dates to find uninterrupted runs of clean, on-time, settled fulfillment.
2. Helps highlight steady, reliable merchants versus accounts with frequent gaps or failures.

Interactive Dashboard & Deployment sla_leakage_sentinel

1. Provides filters (city, merchant, SLA status), KPI summary cards, streak tables, and CSV upload controls inside a live Streamlit app.
2. Uses requirements.txt and apps/sla_leakage_sentinel/app.py as the main file path for deployment.

🌟 Who This Project Is Good For

1. Operations & Supply Chain Teams: Great for tracking fulfillment speed, catching SLA breaches early, and spotting delivery bottlenecks.
2. Finance & Revenue Integrity Teams: Useful for separating verified settlements from cancelled, refunded, failed, or zero-amount records.
3. Interviewers & Technical Reviewers: Shows practical skills in data cleaning, business rule validation, streak logic, and turning analytical code into a working interactive web app.
4. Self-Taught Data & AI Learners: Serves as a clear example of building and deploying an end-to-end Streamlit project from scratch.

Links:

GitHub Repository:https://github.com/techrabiya/supply-chain-sla-leakage-sentinel

Live Streamlit App:https://supply-chain-sla-leakage-sentinel-hcfenonpvmxfeyqt3zbnr5.streamlit.app/

Author: 
  Rabiya Razzak Khan ✨ (13-year-old self-taught Data, Analytics & AI builder from Mumbai, municipal school student, creator of RABIYA'S       EXCEL MAGIC, skilled in Excel, Power BI, SQL, Python & Streamlit)
