# 🛒 RealPulse Lakehouse — End-to-End Data Engineering & Revenue Analytics Pipeline

An end-to-end **Bronze → Silver → Gold** e-commerce data pipeline and analytics engine built in Python, DuckDB, Parquet, and Seaborn. Designed to transform **100,000 raw, messy order events** into a **Star Schema Parquet warehouse**, run analytical SQL queries (CTEs, Window Functions), and generate executive-ready visual reports.

---

## 🏗️ Architecture

```text
[Bronze: Raw Ingestion]     generator.py  ──▶  data/raw_orders.csv (100,000 dirty rows)
                                  │
                                  ▼
[Silver: Clean & Model]      cleaner.py   ──▶  data/quarantine_orders.json (bad rows)
                                  │
                                  ▼
                            warehouse.py  ──▶  warehouse/ (Star Schema Parquet)
                                               ├── dim_customers.parquet
                                               ├── dim_products.parquet
                                               └── fact_orders.parquet
                                  │
                                  ▼
[Gold: SQL & Reporting]     analytics.py  ──▶  DuckDB SQL (JOINs, CTEs, RANK, LAG)
                                  │
                                  ▼
                           visualizer.py  ──▶  reports/ (Executive PNG Dashboards)
```

---

## 🛠️ Tech Stack
- **Language:** Python 3
- **Data Wrangling & Statistics:** Pandas, NumPy (vectorized masking, IQR outlier flagging)
- **Storage & Query Engine:** Apache Parquet (`pyarrow`), DuckDB (in-process OLAP SQL)
- **BI & Visualization:** Power BI (DAX, Star Schema), Matplotlib, Seaborn

---

## 📊 Key Findings & Business Recommendations (100K-Row Run)

1. **Data Quality & Quarantine:**
   - Out of **100,000** raw events, **43,955** valid records passed schema/quality checks while invalid records (negative quantity/price, missing cities) were routed to `data/quarantine_orders.json`.
   - Statistical outliers on `revenue` were flagged (`is_outlier`) via the **1.5 × IQR** rule without dropping valid high-value orders.
2. **Top Revenue Driver:**
   - **Mumbai — Electronics** generated **₹471.6M** in completed revenue, outperforming Pune Electronics (**₹164.8M**) and Delhi Electronics (**₹146.9M**) by nearly **3×**.
   - *Recommendation:* Prioritize inventory allocation and targeted Electronics campaigns in Mumbai while testing growth promotions in Bangalore (**₹134.2M**).
3. **Fulfillment / Cancellation Bottleneck:**
   - Across all categories, **~66–67%** of valid orders ended as `Cancelled` or `Returned` (Electronics: `12,706 / 18,921`; Furniture: `8,314 / 12,494`; Stationery: `8,246 / 12,540`).
   - *Recommendation:* Audit payment failures, delivery SLAs, and return reasons to recover lost revenue before scaling ad spend.
4. **Monthly Revenue Trend:**
   - Completed revenue peaked in **January (₹187.6M)**, softened in **May (₹161.6M)**, and rebounded in **June (₹173.7M)**.

---

## 📈 Visual Reports

### Interactive Power BI Executive Dashboard
![Power BI Executive Dashboard](reports/powerbi_dashboard.png)

### Executive Analytics Dashboard
![Executive Dashboard](reports/executive_dashboard.png)

### Order Revenue Distribution & Outlier Analysis
![Revenue Distribution](reports/revenue_distribution.png)

---

## 🚀 How to Run

1. **Install dependencies:**
   ```bash
   pip install pandas numpy duckdb pyarrow matplotlib seaborn
   ```
2. **Run the full pipeline:**
   ```bash
   python RealPulse_Lakehouse/main.py
   ```
3. **Inspect outputs:**
   - Quarantined records: `RealPulse_Lakehouse/data/quarantine_orders.json`
   - Star Schema Parquet tables: `RealPulse_Lakehouse/warehouse/`
   - Saved charts: `RealPulse_Lakehouse/reports/`
