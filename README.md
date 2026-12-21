# Global SaaS Support & SLA Operations Pipeline

**Live Interactive Dashboard:** https://public.tableau.com/app/profile/grace6648/viz/GlobalSaaSSupportSLAOperationsDashboard/GlobalSaaSSupportSLAOperationsDashboard

## Business Problem
Customer support operations often experience rising ticket backlogs and declining Customer Satisfaction (CSAT) scores without clear visibility into where workflow bottlenecks occur. This end-to-end analytics pipeline cleans raw support ticket logs, evaluates **Service Level Agreement (SLA)** compliance across priority tiers, categories, and regions, and visualizes how resolution delays impact customer satisfaction.

---

## Executive Dashboard Preview
Click the link above to explore the interactive filters (`Region` and `Priority`) on Tableau Public.

![Global SaaS Support & SLA Operations Dashboard](dashboard_preview.png)

---

## Key Business Insights
Analyzing **5,000 support tickets** across 4 global regions and 5 product categories uncovered three actionable findings:

1. **Breaching SLAs Doubles Resolution Time & Drops CSAT by Nearly 1 Full Star:**
   * Tickets that **Met SLA** were resolved in an average of **17.24 hours** and achieved a **3.79 / 5.0 CSAT** score.
   * Tickets that **Breached SLA** took **34.88 hours** on average—more than double the time—causing customer satisfaction to fall to **2.83 / 5.0**.
2. **Company-Wide ~50% SLA Compliance Bottleneck:**
   * Overall SLA compliance stood at **50.2%**, with consistent performance gaps across all regions: **Africa (49.3%)**, **Asia-Pacific (50.1%)**, **North America (50.3%)**, and **Europe (50.6%)**.
3. **Critical API Integration Tickets Pose the Highest Escalation Risk:**
   * Cross-tabulating category against priority revealed that **Critical API Integration** tickets had the lowest SLA compliance rate (**38.33%**), highlighting the need for dedicated Tier-2 engineering escalation workflows.

---

## Project Architecture & Files

| Stage | File | Purpose |
| :--- | :--- | :--- |
| **1. Data Simulation** | `1_generate_data.py` | Generates 5,075 realistic SaaS support tickets with weighted distributions and intentional data quality flaws (duplicate entries, inconsistent casing, negative clock-sync durations, and missing survey scores). |
| **2. Python ETL Pipeline** | `2_clean_and_load.py` | Deduplicates ticket IDs, standardizes text categories, repairs negative resolution times, engineers SLA target thresholds (`Critical` ≤ 4h, `High` ≤ 12h, `Medium` ≤ 24h, `Low` ≤ 48h), and exports clean data to CSV and SQLite (`support_ops.db`). |
| **3. SQL Analytics** | `3_business_queries.sql` & `run_sql.py` | Executes structured SQL queries using `CASE WHEN` conditional aggregations to measure SLA breach rates and CSAT impact. |
| **4. BI Dashboard** | Tableau Public | Interactive executive dashboard featuring KPI summary cards, monthly compliance trends, CSAT vs. resolution comparisons, and a category-priority heatmap. |

---

## How to Run Locally

```bash
# 1. Clone the repository
git clone https://github.com
cd support-sla-analytics

# 2. Install required Python libraries
pip install -r requirements.txt

# 3. Generate the raw dataset
python 1_generate_data.py

# 4. Run the ETL cleaning & SQLite database loader
python 2_clean_and_load.py

# 5. Execute the SQL business queries
python run_sql.py
```

---

## Recommended Operational Actions
* **Create a Fast-Track Tier-2 Escalation Queue for Critical API Tickets:** Assign dedicated technical specialists to `Critical` API Integration issues to lift compliance from 38.33% toward the 85%+ benchmark.
* **Automate Pre-Breach Alerts at 75% SLA Elapsed Time:** Trigger automated Slack/email alerts when an open ticket reaches 75% of its SLA window so agents can prioritize before a breach occurs.
