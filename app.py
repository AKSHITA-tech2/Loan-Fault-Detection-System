import streamlit as st
import mysql.connector as sql

st.title("🏦 Loan Default Prediction System")

menu = st.sidebar.selectbox("📌 Choose an action", ["Sign Up", "About Project"])

if menu == "Sign Up":
    st.subheader("📝 Enter Loan Applicant Details")

    age = st.number_input("Age", min_value=18, max_value=100)
    income = st.number_input("Monthly Income", step=0.01)
    loan_amount = st.number_input("Loan Amount", step=0.01)
    credit_score = st.slider("Credit Score", 300, 850, 650)
    months_emp = st.number_input("Months Employed", step=1)
    credit_lines = st.number_input("Number of Credit Lines", step=1)
    interest_rate = st.number_input("Interest Rate (%)", step=0.01)
    loan_term = st.number_input("Loan Term (months)", step=1)
    dti_ratio = st.number_input("Debt-to-Income Ratio (0 to 1)", min_value=0.0, max_value=1.0, step=0.01)

    if st.button("Submit Details"):
        conn = sql.connect(
            host="localhost",
            user="root",
            password="akshita@2007",
            database="loan_db"
        )
        mycur = conn.cursor()

        sql_query = """
        INSERT INTO loan_predictions
        (age, income, loan_amount, credit_score, months_employed,
         num_credit_lines, interest_rate, loan_term, dti_ratio, prediction)
        VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
        """

        # Store a placeholder prediction until ML model is added ("Pending")
        val = (age, income, loan_amount, credit_score, months_emp,
               credit_lines, interest_rate, loan_term, dti_ratio, "Pending")

        mycur.execute(sql_query, val)
        conn.commit()
        conn.close()

        st.success("✔ Details stored successfully!")

else:
    st.subheader("📘 About The Project")
    st.write("""
The Loan Default Prediction System stores borrower data
such as income, credit score, loan amount, employment history, and more.

Later, a Machine Learning model will predict if the applicant may default,
helping banks make smarter lending decisions.
""")
