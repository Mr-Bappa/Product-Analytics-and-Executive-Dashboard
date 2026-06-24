# Product Analytics & Executive Intelligence Platform

## Overview

A production-style Product Analytics platform built using PostgreSQL, Python, dbt, Airflow, Machine Learning, and Power BI.

The platform simulates a SaaS company's analytics stack by automating data ingestion, transformation, KPI modeling, churn prediction, and executive reporting.

---

## Business Problem

Product-led SaaS companies need a centralized analytics platform to answer critical business questions:

* Which customers are at risk of churning?
* How is Monthly Recurring Revenue (MRR) trending?
* Which features drive retention?
* What are the primary drivers of support tickets?
* How can executives monitor product health in real time?

This project provides an end-to-end analytics solution to answer these questions.

---

## Architecture

Raw CSV Files
↓
Python Ingestion Layer
↓
PostgreSQL Data Warehouse
↓
dbt Transformation Layer
↓
Analytics Marts
↓
ML Churn Prediction
↓
Executive Insights Generation
↓
Power BI Dashboard

---

## Tech Stack

| Layer            | Technology             |
| ---------------- | ---------------------- |
| Database         | PostgreSQL             |
| Containerization | Docker                 |
| Data Ingestion   | Python                 |
| Transformation   | dbt Core               |
| Analytics        | SQL                    |
| Orchestration    | Apache Airflow         |
| Machine Learning | Scikit-Learn / XGBoost |
| Visualization    | Power BI               |
| Documentation    | Markdown               |
| Version Control  | Git + GitHub           |

---

## Data Sources

The project uses five core datasets:

| Dataset         | Description                   |
| --------------- | ----------------------------- |
| accounts        | Customer account information  |
| subscriptions   | Subscription lifecycle events |
| feature_usage   | Product usage activity        |
| support_tickets | Customer support interactions |
| churn_events    | Customer churn records        |

---

## Key Business Metrics

### Revenue Metrics

* Monthly Recurring Revenue (MRR)
* Annual Recurring Revenue (ARR)
* Average Revenue Per User (ARPU)
* Customer Lifetime Value (CLV)

### Customer Metrics

* Churn Rate
* Retention Rate
* Expansion Revenue
* Customer Segmentation

### Product Metrics

* Feature Adoption Rate
* Active Users
* Product Engagement Score
* Support Ticket Volume

---

## Project Structure

product-analytics-executive-dashboard/

├── airflow/
│ └── dags/
│
├── ai_narrative/
│
├── analytics/
│ └── sql_queries/
│
├── dashboards/
│
├── data/
│ ├── raw/
│ └── cleaned/
│
├── dbt/
│ └── models/
│ ├── staging/
│ ├── intermediate/
│ └── marts/
│
├── docs/
│
├── ingestion/
│
├── model/
│
├── notebooks/
│
├── docker-compose.yml
├── requirements.txt
└── README.md

---

## Data Pipeline

### Stage 1: Ingestion

* Load CSV files into PostgreSQL
* Validate schema and data types
* Store source tables in the raw schema

### Stage 2: Transformation

Using dbt:

* Staging Models
* Intermediate Models
* Analytics Marts

### Stage 3: Analytics Layer

Build KPI tables:

* Revenue Mart
* Customer Mart
* Product Usage Mart
* Support Mart

### Stage 4: Machine Learning

Predict customer churn using:

* Subscription history
* Product usage patterns
* Support interactions

Output:

* Churn Probability Score
* Risk Segmentation

### Stage 5: Executive Reporting

Power BI dashboards provide:

* Revenue Performance
* Customer Health
* Product Adoption
* Churn Monitoring
* Executive Summary

---

## Dashboard Pages

### Executive Overview

High-level business KPIs

### Revenue Analytics

MRR, ARR, ARPU, CLV

### Customer Analytics

Acquisition, retention, churn

### Product Analytics

Feature adoption and engagement

### Customer Success

Support ticket trends and customer risk

### Churn Intelligence

Machine learning churn predictions

---

## Future Enhancements

* Real-time streaming ingestion
* Automated Airflow scheduling
* AI-generated executive summaries
* Cloud deployment (AWS / Azure)
* CI/CD pipeline
* Data quality monitoring

---

## Key Learnings

* Data Warehouse Design
* Analytics Engineering
* Data Modeling with dbt
* Product Analytics
* KPI Development
* Machine Learning for Churn Prediction
* Executive Dashboard Design

---

## Author

Bappaditya Maity

Data Analyst | Product Analytics | Analytics Engineering
