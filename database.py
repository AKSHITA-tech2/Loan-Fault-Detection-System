import mysql.connector as sql

conn = sql.connect(
    host="localhost",
    user="root",
    password="akshita@2007",
    database="loan_db"
)
print("connected")
mycur = conn.cursor()

def signup():
    age = int(input("Enter the age: "))
    income = float(input("Enter the income: "))
    LoanAmount = float(input("Enter the Loan Amount: "))
    CreditScore = int(input("Enter the credit score: "))
    MonthsEmployed = int(input("Enter the months employed: "))
    NumCreditLines = int(input("Enter the number of credit lines: "))
    InterestRate = float(input("Enter the interest rate: "))
    LoanTerm = int(input("Enter the loan term: "))
    has_mortgage = int(input("Enter mortgage value (0 or 1): "))

    sql_query = """INSERT INTO loan_predictions
    (age, income, LoanAmount, CreditScore, MonthsEmployed, NumCreditLines, InterestRate, LoanTerm, hasmortgage)
    VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)"""

    val = (age, income, LoanAmount, CreditScore, MonthsEmployed, NumCreditLines, InterestRate, LoanTerm, has_mortgage)

    mycur.execute(sql_query, val)
    conn.commit()
    print("Signup data stored successfully!")

def details():
    print("""
The Loan Default Prediction System is a smart tool that helps banks and lending companies judge whether a person is likely to repay a loan or default on it. 
Instead of depending only on manual checks, the system uses data such as age, income, loan amount, loan term, credit score, and other financial details entered by a user. 
This data is then analyzed using a trained Machine Learning model which predicts the risk level of default. 
The goal is to help lenders make safer decisions, reduce losses, and offer loans to the right applicants. 
Users can sign up, log in, submit loan details, and instantly see whether they are safe borrowers or risky applicants.
    """)

def menudriven():
    op = int(input("Enter 1 to sign up OR 0 to read project details: "))
    if op == 1:
        signup()
    else:
        details()

menudriven()
