# NYC Taxi Data Pipeline

## Project Overview
This project is an end-to-end data engineering pipeline built using the NYC Yellow Taxi Trip dataset.  
The pipeline extracts raw trip data, cleans and transforms it using Python, and loads the processed data into PostgreSQL for analysis.

The goal of this project is to demonstrate practical data engineering skills including:
- Data ingestion
- Data cleaning and transformation
- ETL pipeline development
- SQL-based analysis
- Working with large structured datasets

---

## Technologies Used
- Python
- Pandas
- PostgreSQL
- SQLAlchemy
- SQL
- Jupyter Notebook

---

## Dataset
The dataset used in this project comes from the NYC Taxi & Limousine Commission (TLC).

Example dataset used:
- `yellow_tripdata_2024-01.parquet`

Dataset source:
https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page

---

## Project Structure

```bash
nyc-taxi-data-pipeline/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── exploration.ipynb
│
├── scripts/
│   ├── test_read.py
│   ├── transform.py
│   ├── test_cleaned.py
│   └── load.py
│
├── sql/
│   ├── create_tables.sql
│   └── analysis_queries.sql
│
├── requirements.txt
└── README.md