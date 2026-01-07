# Loan Fault Detection System

This project collects loan applicant information and stores it in a MySQL database.  
It is a basic implementation of a loan data collection system, which can later be extended to include machine learning based predictions.

## Project Overview
Banks and financial institutions collect different details from borrowers before approving a loan.  
This system provides a simple web interface to record those details and save them into a database for further analysis.

## Features
- Web interface built using Streamlit
- Takes inputs such as:
  - Age
  - Income
  - Loan amount
  - Credit score
  - Months employed
  - Number of credit lines
  - Interest rate
  - Loan term
  - Debt-to-income ratio
- Stores all submissions inside a MySQL database table
- Includes a placeholder field for prediction which can be replaced with a machine learning model

## Tech Stack Used
- Python
- Streamlit
- MySQL
- mysql-connector-python

## How It Works
1. Run the Streamlit application  
2. Fill the form fields with the applicant details  
3. Submit the form  
4. The data is stored in the `loan_predictions` table in MySQL

## Database Table Structure
