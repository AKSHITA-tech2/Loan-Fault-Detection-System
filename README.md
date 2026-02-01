# 🏦 Loan Default Detection System

**Data Collection Platform with MySQL Backend & ML-Ready Architecture**

---

## 📌 Overview

The **Loan Default Detection System** is a backend-focused data collection application designed to capture borrower information through a web interface and store it in a structured **MySQL database**.

This project focuses on **building the foundation of a real-world ML system**:

> **Web Input → Data Validation → SQL Storage → ML-Ready Dataset**

Although it currently collects and stores loan applicant details, the architecture is intentionally designed so that a **machine-learning prediction model can be integrated later** for automated loan approval or default risk scoring.

---

## 🚀 Key Features

* ✅ Interactive web form built using **Streamlit**
* ✅ Captures real-world financial & credit attributes
* ✅ Stores records in a **MySQL relational database**
* ✅ Structured SQL schema for analytics & ML pipelines
* ✅ Prediction placeholder for future ML model integration
* ✅ Modular design ready for model deployment
* ✅ Clean and readable project layout

---

## 🧠 System Purpose

Financial institutions typically evaluate multiple borrower factors before approving loans.

This system:

* collects borrower attributes programmatically
* persists them in a production-style SQL database
* prepares a clean dataset for future training
* mirrors how ML datasets are created in industry systems

---

## 🏗 Project Architecture

```
Loan-Default-Detection-System/
│
├── app.py                 # Streamlit application
├── db_config.py           # MySQL connection logic
├── requirements.txt
├── README.md
├── .gitignore
│
├── sql/
│   └── schema.sql         # Table creation script
├── data/                  # (optional) exports
└── .venv/                 # virtual environment
```

---

## 🛠 Tech Stack

### Languages & Frameworks

* Python
* Streamlit
* MySQL
* mysql-connector-python

### Tools

* Git & GitHub
* VS Code
* PowerShell
* Python virtual environment (`venv`)

---

## ⚙️ How the System Works

1️⃣ Launch the Streamlit app
2️⃣ Enter borrower information in the web form
3️⃣ Submit the data
4️⃣ Details are written to the MySQL database
5️⃣ Records become available for analytics or ML training

---

## 🗄 Database Table Structure

All submissions are stored inside the **`loan_predictions`** table.

### 📄 Schema

```sql
CREATE TABLE loan_predictions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    age INT,
    income FLOAT,
    loan_amount FLOAT,
    credit_score INT,
    months_employed INT,
    num_credit_lines INT,
    interest_rate FLOAT,
    loan_term INT,
    debt_to_income_ratio FLOAT,
    predicted_default INT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Column Description

| Column               | Purpose                   |
| -------------------- | ------------------------- |
| id                   | unique record id          |
| age                  | applicant age             |
| income               | annual income             |
| loan_amount          | requested loan            |
| credit_score         | borrower credit rating    |
| months_employed      | employment duration       |
| num_credit_lines     | number of credit accounts |
| interest_rate        | offered interest          |
| loan_term            | loan duration             |
| debt_to_income_ratio | financial risk ratio      |
| predicted_default    | ML output placeholder     |
| created_at           | timestamp                 |

---

## 📂 Future ML Integration Plan

The system is designed to evolve into:

* 🔮 automated loan-risk prediction
* 🤖 ML classifier integration (XGBoost / Logistic Regression / Random Forest)
* 📊 dashboard analytics
* 🧪 batch scoring pipelines
* ☁ cloud-hosted deployment

---

## 🎯 Key Learning Outcomes

This project demonstrates:

* SQL-backed ML data pipelines
* form-driven dataset creation
* backend-first ML system design
* relational schema modeling
* production-style app architecture
* deployment-ready planning
* data validation workflows

> 💬 *Strong ML systems begin with strong data pipelines — this project focuses on building that foundation.*

---

## 🔮 Future Improvements

* 🤖 Integrate ML prediction engine
* 📈 Risk probability visualization
* 🧾 Admin dashboard
* 🔐 Authentication
* ☁ Cloud database hosting
* 🐳 Dockerized services

---

## 👤 Author

**Akshita Raghavan**

* GitHub: [https://github.com/AKSHITA-tech2](https://github.com/AKSHITA-tech2)


