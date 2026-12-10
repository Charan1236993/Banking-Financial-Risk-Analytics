
# Import the libraries required for generating and exporting banking data.
import pandas as pd
import numpy as np
import random
from pathlib import Path

# Set a fixed random seed so the same data can be reproduced.
random.seed(42)
np.random.seed(42)

# Define the project folders and output file.
PROJECT_DIR = Path(__file__).resolve().parent.parent
EXCEL_DIR = PROJECT_DIR / "Excel"
DOCS_DIR = PROJECT_DIR / "Documentation"

EXCEL_DIR.mkdir(exist_ok=True)
DOCS_DIR.mkdir(exist_ok=True)

OUTPUT_FILE = EXCEL_DIR / "Banking_Risk_Analysis_Raw.xlsx"

# Define the number of records required by the assignment.
CUSTOMER_COUNT = 500
LOAN_COUNT = 700
REPAYMENT_COUNT = 3000
BRANCH_COUNT = 20

# Define fictional cities, regions and employment categories.
cities = [
    "Hyderabad", "Bengaluru", "Chennai", "Mumbai",
    "Delhi", "Pune", "Kolkata", "Koratla",
    "Warangal", "Vijayawada"
]

regions = ["North", "South", "East", "West"]

employment_types = [
    "Salaried", "Self-Employed", "Business", "Retired"
]

loan_types = ["Personal", "Home", "Vehicle"]

loan_statuses = ["Approved", "Rejected", "Pending"]

# --------------------------------------------------
# 1. GENERATE BRANCH DETAILS
# --------------------------------------------------

# Create 20 fictional branches with unique branch IDs.
branch_records = []

for i in range(1, BRANCH_COUNT + 1):
    city = random.choice(cities)

    branch_records.append({
        "Branch_ID": f"BR{i:03d}",
        "Branch_Name": f"Fictional Bank Branch {i:02d}",
        "City": city,
        "Region": random.choice(regions)
    })

branches = pd.DataFrame(branch_records)

branch_ids = branches["Branch_ID"].tolist()

# --------------------------------------------------
# 2. GENERATE CUSTOMER DETAILS
# --------------------------------------------------

# Create 500 fictional customers with unique customer IDs.
first_names = [
    "Aarav", "Priya", "Rahul", "Ananya", "Vikram",
    "Sneha", "Arjun", "Kavya", "Rohan", "Meera",
    "Kabir", "Neha", "Ishita", "Kiran", "Dev"
]

last_names = [
    "Sharma", "Reddy", "Kumar", "Patel", "Verma",
    "Rao", "Singh", "Gupta", "Das", "Nair"
]

customer_records = []

for i in range(1, CUSTOMER_COUNT + 1):
    customer_records.append({
        "Customer_ID": f"CUST{i:04d}",
        "Customer_Name": (
            f"{random.choice(first_names)} "
            f"{random.choice(last_names)}"
        ),
        "Age": random.randint(21, 65),
        "Employment_Type": random.choice(employment_types),
        "Monthly_Income": random.randint(15000, 200000),
        "City": random.choice(cities),
        "Branch_ID": random.choice(branch_ids)
    })

customers = pd.DataFrame(customer_records)

# --------------------------------------------------
# 3. GENERATE LOAN APPLICATIONS
# --------------------------------------------------

# Select customers for 700 loans. Some customers will
# therefore have multiple loans.
loan_records = []

for i in range(1, LOAN_COUNT + 1):
    customer = customers.iloc[
        random.randint(0, CUSTOMER_COUNT - 1)
    ]

    loan_type = random.choice(loan_types)

    if loan_type == "Personal":
        loan_amount = random.randint(50000, 1000000)
        interest_rate = round(random.uniform(9, 18), 2)

    elif loan_type == "Home":
        loan_amount = random.randint(500000, 5000000)
        interest_rate = round(random.uniform(7, 11), 2)

    else:
        loan_amount = random.randint(100000, 2000000)
        interest_rate = round(random.uniform(8, 14), 2)

    tenure = random.choice([12, 24, 36, 48, 60, 120, 180, 240])

    # Calculate EMI using the standard reducing-balance formula.
    monthly_rate = interest_rate / 1200

    if monthly_rate == 0:
        emi = loan_amount / tenure
    else:
        emi = (
            loan_amount * monthly_rate *
            (1 + monthly_rate) ** tenure
            / ((1 + monthly_rate) ** tenure - 1)
        )

    application_date = (
        pd.Timestamp("2023-01-01")
        + pd.Timedelta(days=random.randint(0, 1000))
    )

    loan_records.append({
        "Loan_ID": f"LOAN{i:05d}",
        "Customer_ID": customer["Customer_ID"],
        "Loan_Type": loan_type,
        "Loan_Amount": loan_amount,
        "Interest_Rate": interest_rate,
        "Loan_Tenure_Months": tenure,
        "EMI_Amount": round(emi, 2),
        "Application_Date": application_date.strftime("%Y-%m-%d"),
        "Loan_Status": random.choice(loan_statuses),
        "Branch_ID": customer["Branch_ID"]
    })

loans = pd.DataFrame(loan_records)

# --------------------------------------------------
# 4. GENERATE REPAYMENT HISTORY
# --------------------------------------------------

# Generate exactly 3,000 scheduled repayment records.
# We use 5 records for each of the first 600 loans.
repayment_records = []

selected_loans = loans.head(600)

repayment_number = 1

for _, loan in selected_loans.iterrows():

    start_date = pd.to_datetime(loan["Application_Date"])

    for month in range(1, 6):

        due_date = start_date + pd.DateOffset(months=month)

        payment_status = random.choices(
            ["Paid", "Pending", "Overdue", "Partially Paid"],
            weights=[65, 10, 15, 10],
            k=1
        )[0]

        amount_due = float(loan["EMI_Amount"])

        if payment_status == "Paid":
            amount_paid = round(amount_due, 2)
            payment_date = due_date + pd.Timedelta(
                days=random.randint(-3, 5)
            )

        elif payment_status == "Partially Paid":
            amount_paid = round(
                amount_due * random.uniform(0.2, 0.8), 2
            )
            payment_date = due_date + pd.Timedelta(
                days=random.randint(0, 15)
            )

        elif payment_status == "Overdue":
            amount_paid = 0
            payment_date = pd.NaT

        else:
            amount_paid = 0
            payment_date = pd.NaT

        repayment_records.append({
            "Repayment_ID": f"REP{repayment_number:06d}",
            "Loan_ID": loan["Loan_ID"],
            "Due_Date": due_date.strftime("%Y-%m-%d"),
            "Payment_Date": (
                payment_date.strftime("%Y-%m-%d")
                if pd.notna(payment_date) else None
            ),
            "Amount_Due": round(amount_due, 2),
            "Amount_Paid": amount_paid,
            "Payment_Status": payment_status
        })

        repayment_number += 1

repayments = pd.DataFrame(repayment_records)

# --------------------------------------------------
# 5. INTRODUCE CONTROLLED DATA-QUALITY ISSUES
# --------------------------------------------------

issues = []

# Issue 1: Duplicate customer record.
customers = pd.concat(
    [customers, customers.iloc[[0]]],
    ignore_index=True
)

issues.append(
    "Customer_Details: duplicated Customer_ID CUST0001."
)

# Issue 2: Missing customer information.
customers.loc[5, "Employment_Type"] = np.nan
customers.loc[12, "Monthly_Income"] = np.nan
customers.loc[20, "City"] = np.nan

issues.append(
    "Customer_Details: missing Employment_Type, "
    "Monthly_Income and City values."
)

# Issue 3: Inconsistent city and employment labels.
customers.loc[30, "City"] = " hyderabad "
customers.loc[31, "City"] = "BANGALORE"
customers.loc[32, "Employment_Type"] = "self employed"
customers.loc[33, "Employment_Type"] = "SALARIED"

issues.append(
    "Customer_Details: inconsistent city and employment labels."
)

# Issue 4: Invalid age and unusual income.
customers.loc[40, "Age"] = 150
customers.loc[41, "Monthly_Income"] = -5000

issues.append(
    "Customer_Details: invalid age 150 and negative income -5000."
)

# Issue 5: Missing loan information.
loans.loc[10, "Interest_Rate"] = np.nan
loans.loc[15, "Loan_Type"] = np.nan

issues.append(
    "Loan_Applications: missing Interest_Rate and Loan_Type."
)

# Issue 6: Unusual loan amount.
loans.loc[20, "Loan_Amount"] = -100000

issues.append(
    "Loan_Applications: negative Loan_Amount."
)

# Issue 7: Inconsistent loan status labels.
loans.loc[25, "Loan_Status"] = "approved "
loans.loc[26, "Loan_Status"] = "PENDING"

issues.append(
    "Loan_Applications: inconsistent Loan_Status labels."
)

# Issue 8: Inconsistent date formats.
repayments.loc[0, "Due_Date"] = pd.to_datetime(
    repayments.loc[0, "Due_Date"]
).strftime("%d/%m/%Y")

repayments.loc[1, "Due_Date"] = pd.to_datetime(
    repayments.loc[1, "Due_Date"]
).strftime("%m-%d-%Y")

issues.append(
    "Repayment_History: inconsistent Due_Date formats."
)

# Issue 9: Inconsistent repayment status labels.
repayments.loc[10, "Payment_Status"] = "paid "
repayments.loc[11, "Payment_Status"] = "PARTIAL"
repayments.loc[12, "Payment_Status"] = "over due"

issues.append(
    "Repayment_History: inconsistent Payment_Status labels."
)

# Issue 10: Unusual repayment amount.
repayments.loc[20, "Amount_Paid"] = -1000

issues.append(
    "Repayment_History: negative Amount_Paid."
)

# --------------------------------------------------
# 6. EXPORT ALL DATASETS INTO ONE EXCEL WORKBOOK
# --------------------------------------------------

# Save all four datasets as separate worksheets.
with pd.ExcelWriter(OUTPUT_FILE, engine="openpyxl") as writer:

    customers.to_excel(
        writer, sheet_name="Customer_Details", index=False
    )

    loans.to_excel(
        writer, sheet_name="Loan_Applications", index=False
    )

    repayments.to_excel(
        writer, sheet_name="Repayment_History", index=False
    )

    branches.to_excel(
        writer, sheet_name="Branch_Details", index=False
    )

# Save the intentional data-quality issue log.
issue_file = DOCS_DIR / "Data_Quality_Issues.txt"

with open(issue_file, "w", encoding="utf-8") as file:
    file.write("BANKING RISK PROJECT - DATA QUALITY ISSUE LOG\n")
    file.write("=" * 55 + "\n\n")

    for number, issue in enumerate(issues, start=1):
        file.write(f"{number}. {issue}\n")

# --------------------------------------------------
# 7. DISPLAY GENERATION SUMMARY
# --------------------------------------------------

print("\nBANKING DATA GENERATION COMPLETED!")
print("=" * 45)

print("Customer records:", len(customers))
print("Loan records:", len(loans))
print("Repayment records:", len(repayments))
print("Branch records:", len(branches))

print("\nExcel workbook created:")
print(OUTPUT_FILE)

print("\nData quality issue log created:")
print(issue_file)

print("\nAll four worksheets exported successfully!")
