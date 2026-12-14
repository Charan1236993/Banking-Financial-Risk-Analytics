# Check the available date ranges in the banking Excel workbook

import pandas as pd

# Define the cleaned Excel workbook location
file_path = r"C:\Users\charankumarm\Desktop\Banking-Financial-Risk-Analytics\Excel\Banking_Risk_Analysis_Final.xlsx"

# Read the loan and repayment sheets
loans = pd.read_excel(file_path, sheet_name="Loan_Applications")
repayments = pd.read_excel(file_path, sheet_name="Repayment_History")

# Convert the relevant columns into date format
loans["Application_Date"] = pd.to_datetime(
    loans["Application_Date"], errors="coerce"
)

repayments["Payment_Date"] = pd.to_datetime(
    repayments["Payment_Date"], errors="coerce"
)

# Display the available loan application date range
print("\n========== LOAN APPLICATION DATE RANGE ==========")
print("Earliest Date:", loans["Application_Date"].min())
print("Latest Date:", loans["Application_Date"].max())

# Display the available repayment date range
print("\n========== REPAYMENT DATE RANGE ==========")
print("Earliest Date:", repayments["Payment_Date"].min())
print("Latest Date:", repayments["Payment_Date"].max())

# Display the number of valid dates
print("\n========== VALID DATE COUNTS ==========")
print("Loan Application Dates:", loans["Application_Date"].notna().sum())
print("Repayment Dates:", repayments["Payment_Date"].notna().sum())