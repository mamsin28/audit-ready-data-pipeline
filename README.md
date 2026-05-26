````markdown
# Audit Ready Data Pipeline

An end-to-end Data Engineering project focused on operational monitoring, audit analytics, and compliance validation.

This project simulates a real-world enterprise environment where operational data is collected from multiple business processes, transformed through ETL pipelines, stored in a relational database, and analyzed using SQL-based compliance rules.

The main objective of the project is to detect operational risks, identify compliance violations, and generate audit-ready analytical outputs.

---

# Project Objectives

- Build a complete ETL pipeline using Python
- Generate structured CSV datasets
- Load operational data into SQLite database
- Execute compliance and audit validation rules using SQL
- Detect anomalies and operational risks
- Create KPI-ready analytical datasets
- Simulate real enterprise audit monitoring scenarios

---

# Technologies Used

- Python
- Pandas
- SQLite
- SQL
- VS Code
- Git & GitHub

---

# Project Structure

```text
Audit-Ready_Data-Pipeline/
│
├── data/
│   └── raw/
│
├── database/
│   └── audit.db
│
├── sql/
│   ├── 01_create_tables.sql
│   ├── 02_load_data.sql
│   ├── 03_compliance_rules.sql
│   └── 04_kpi_views.sql
│
├── src/
│   ├── create_csv.py
│   └── load_to_db.py
│
├── docs/
│
├── dashboard/
│
└── README.md
````

---

# Data Pipeline Flow

```text
Raw Text Data
    ↓
CSV Generation (Python)
    ↓
ETL Processing
    ↓
SQLite Database Loading
    ↓
SQL Compliance Rules
    ↓
Audit Findings & KPIs
```

---

# Compliance Rules Implemented

## Rule 1 — Payments Without Approval

Detects payments processed without an approved request.

## Rule 2 — Duplicate Payments

Identifies duplicated payment transactions.

## Rule 3 — Same Requester and Approver

Detects segregation of duties violations.

## Rule 4 — Delayed Pending Requests

Identifies requests pending beyond acceptable SLA.

## Rule 5 — Sensitive Access Changes

Tracks high-risk user access modifications.

---

# Skills Demonstrated

* Data Engineering Fundamentals
* ETL Pipeline Development
* SQL Data Validation
* Operational Compliance Monitoring
* Audit Analytics
* Relational Database Integration
* Data Quality Checks
* Python Automation
* Enterprise Process Analysis

---

# Future Improvements

* PostgreSQL Integration
* Apache Airflow Orchestration
* dbt Data Transformations
* Docker Containerization
* Power BI Dashboard
* Automated Reporting
* CI/CD Pipeline
* Cloud Deployment

---

# Author

Mohammed Moqbel

```
```
