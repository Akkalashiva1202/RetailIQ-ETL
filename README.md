# 📊 RetailIQ – End-to-End Retail ETL Pipeline

![Python](https://img.shields.io/badge/Python-3.12-blue)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![License](https://img.shields.io/badge/License-MIT-green)

---

# 📌 Project Overview

RetailIQ is an end-to-end Data Engineering project that simulates a real-world retail ETL pipeline.

The project generates retail data, validates it, loads it into PostgreSQL, stores rejected records separately, maintains audit logs, generates reports, and visualizes business insights using a Streamlit dashboard.

---

# 🚀 Features

- Generate retail sales data
- Customer & Product master data
- Data validation engine
- Reject invalid records
- Audit logging
- PostgreSQL integration
- ETL pipeline
- Streamlit dashboard
- Sales analytics
- Report generation

---

# 🛠 Tech Stack

- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- Psycopg2
- Streamlit
- Plotly
- Faker

---

# 📂 Project Structure

```text
RetailIQ/
│
├── app.py
├── etl.py
├── generate_data.py
├── config.py
├── database.py
├── queries.py
├── requirements.txt
├── README.md
│
├── data/
│   ├── customers.csv
│   ├── products.csv
│   └── sales.csv
│
├── logs/
│
├── reports/
│
├── sql/
│
└── utils/
```

---

# 🔄 ETL Workflow

1. Generate CSV files
2. Validate data
3. Separate valid and invalid records
4. Load valid records into PostgreSQL
5. Store rejected records
6. Write audit logs
7. Generate reports
8. Display dashboard

---

# 🗄 Database Tables

- customers
- products
- sales
- audit_log
- rejected_records

---

# 📊 Dashboard Features

- Live Metrics
- Sales by Payment Mode
- Monthly Sales Trend
- Top Customers
- Top Products
- Audit Log
- Rejected Records

---

# ▶️ Run the Project

## Install Dependencies

```bash
pip install -r requirements.txt
```

## Generate Data

```bash
python generate_data.py
```

## Run ETL

```bash
python etl.py
```

## Start Dashboard

```bash
python -m streamlit run app.py
```

---

# 📸 Screenshots

Add screenshots here after pushing to GitHub.

Example:

```
screenshots/
    dashboard.png
    audit_log.png
    reports.png
```

---

# 👨‍💻 Author

**Shiva Akkala**

Hyderabad, India

Data Engineer

GitHub: https://github.com/<your-username>

LinkedIn: https://linkedin.com/in/akkala-shiva-297a251ba