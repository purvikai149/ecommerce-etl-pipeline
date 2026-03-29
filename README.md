# E-Commerce ETL Pipeline

A beginner-friendly Data Engineering project using the Olist Brazilian E-Commerce dataset.

## Stack
- **Python + Pandas** — Extract & Transform
- **PostgreSQL** — Data Warehouse
- **Apache Airflow** — Orchestration (via Docker)
- **dbt** — SQL Transformations
- **Metabase** — Dashboard

## Setup

### 1. Download dataset
Get CSVs from: https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce
Place all CSV files inside the `data/` folder.

### 2. Install Python dependencies
```bash
pip install pandas sqlalchemy psycopg2-binary python-dotenv
```

### 3. Create the database in pgAdmin
Create a new database called `ecommerce_db`

### 4. Update .env
Edit `.env` with your PostgreSQL password.

### 5. Run the pipeline manually
```bash
python extract/extract.py
python transform/transform.py
python load/load.py
```

### 6. Run with Airflow (Docker)
```bash
docker-compose up airflow-init
docker-compose up
```
Open http://localhost:8080 — login: admin / admin

### 7. Run dbt models
```bash
cd dbt_project
dbt run
```
