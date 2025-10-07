# DATA-226 Homework 5: Porting Homework #5 to Airflow

All tasks use the `@task` decorator with proper dependencies and configurations.

---

## 🧾 Overview

This project ports Homework #4 into an Airflow DAG that:

- Extracts stock data from the **Alpha Vantage API**
- Transforms it
- Loads it into **Snowflake**

---

## ⚙️ Setup

### 1️⃣ Start Airflow using Docker Compose:
```bash
docker compose up -d
```

### 2️⃣ Access the Airflow Web UI:
Open [http://localhost:8080](http://localhost:8080) in your browser.

Default credentials:
```
Username: airflow
Password: airflow
```

---

## 🧠 Project Details

**Files & Structure**
```
├── dags/
│   ├── Assignment - 5.py        # Main DAG
│   └── our_fast_dag.py          # Example DAG
├── docker-compose.yaml          # Airflow environment setup
├── .env                         # API keys and credentials
└── plugins/                     # Custom plugins (if any)
```

**Key Features**
- Automated extraction of daily stock data
- ETL workflow implemented with Airflow decorators
- Snowflake integration using Airflow’s `SnowflakeHook`

---

## 🧩 Tech Stack

- 🐍 Python  
- ☁️ Apache Airflow  
- 🧊 Snowflake  
- �� Docker Compose  
- 🔑 Alpha Vantage API  

---

## ✍️ Author

**Bhoomikaa**  
📧 your_email@example.com  
💻 [GitHub Profile](https://github.com/bhoomikaa)

