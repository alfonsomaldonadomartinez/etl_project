# 🧩 Schema-Aware Encrypted ETL Pipeline (SQLite Edition)

This project is a modular ETL (Extract, Transform, Load) pipeline written in Python.  
It extracts data from a CSV file, transforms and encrypts sensitive information, and loads it into a SQL database (SQLite by default).

## 🧱 Structure
```
etl_project/
│
├── etl/
│   ├── config_manager.py
│   ├── encryption_manager.py
│   ├── error_handler.py
│   ├── extract_transform_load.py
│   ├── schema_manager.py
│
├── sales_transactions.csv
├── create_sales.sql
├── config.yaml
├── main.py
├── requirements.txt
└── README.md
```

## ⚙️ Setup
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run ETL:
   ```bash
   python main.py
   ```

## 🧠 Features
- Modular design for maintainability.
- SQLite database by default (no setup needed).
- Schema auto-reconciliation.
- Optional encryption for sensitive fields.
- Mock file included
- Parameterization using a config file
- Error handling and log system used

## 🧾 Example Input
```csv
transaction_id,customer_id,product_id,quantity,timestamp
T001,C101,P501,2,2025-10-17 10:00:00
T002,C102,P502,5,2025-10-17 10:05:00
T003,C103,P503,1,2025-10-17 10:10:00
```


