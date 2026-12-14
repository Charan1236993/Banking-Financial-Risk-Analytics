
# Import pandas for data analysis and diagnostics
import pandas as pd

# Import workbook validation function
from validation import validate_workbook

# Import financial analysis functions
from analysis import (
    calculate_kpis,
    branch_summary,
    loan_category_summary
)


# Ask for the Excel workbook location
file_path = input(
    "Enter the full path of your Excel workbook: "
).strip().strip('"')


# Load and validate the Excel workbook
data, errors, sheet_counts = validate_workbook(file_path)


# Stop analysis if workbook validation fails
if errors:

    print("\n========== VALIDATION ERRORS ==========")

    for error in errors:
        print("-", error)

else:

    print("\nWorkbook validation successful!")

    # Calculate the main financial KPIs
    kpis = calculate_kpis(data)

    print("\n========== FINANCIAL KPI RESULTS ==========")

    for metric, value in kpis.items():

        if isinstance(value, float):
            print(f"{metric}: ₹{value:,.2f}")

        else:
            print(f"{metric}: {value:,}")


    # Generate branch-level financial summary
    print("\n========== BRANCH SUMMARY ==========")

    branch_data = branch_summary(data)

    print(
        branch_data.to_string(index=False)
    )


    # Generate loan-category financial summary
    print("\n========== LOAN CATEGORY SUMMARY ==========")

    category_data = loan_category_summary(data)

    print(
        category_data.to_string(index=False)
    )


    # Begin diagnostic analysis
    loans = data["Loan_Applications"]

    print("\n========== LOAN DATA DIAGNOSTICS ==========")


    # Display loan type distribution
    print("\n1. Loan Type Distribution:")

    print(
        loans["Loan_Type"].value_counts(dropna=False)
    )


    # Display loan status distribution
    print("\n2. Loan Status Distribution:")

    print(
        loans["Loan_Status"].value_counts(dropna=False)
    )


    # Calculate descriptive statistics for loan amounts
    print("\n3. Loan Amount Statistics:")

    loan_amounts = pd.to_numeric(
        loans["Loan_Amount"],
        errors="coerce"
    )

    print(
        loan_amounts.describe()
    )


    # Calculate total loan amount by loan status
    print("\n4. Loan Amount by Status:")

    loan_status_summary = loans.assign(
        Loan_Amount=loan_amounts
    ).groupby(
        "Loan_Status",
        dropna=False
    )["Loan_Amount"].agg(
        ["count", "sum"]
    )

    print(loan_status_summary)


    # Check for missing loan types
    print("\n5. Missing Loan Type Records:")

    print(
        loans["Loan_Type"].isna().sum()
    )


    # Check for Unknown loan types
    print("\n6. Unknown Loan Type Records:")

    print(
        loans["Loan_Type"]
        .astype(str)
        .str.strip()
        .str.lower()
        .eq("unknown")
        .sum()
    )


    print("\n==========================================")
    print("Financial analysis and diagnostics completed.")
    print("==========================================")

# Compare outstanding amounts across the loan and repayment sheets
print("\n========== OUTSTANDING AMOUNT INVESTIGATION ==========")

loans = data["Loan_Applications"]
repayments = data["Repayment_History"]

# Calculate outstanding amount from the loan table
loan_outstanding = pd.to_numeric(
    loans["Outstanding_Amount"], errors="coerce"
).fillna(0).sum()

print(f"\nLoan Applications outstanding: ₹{loan_outstanding:,.2f}")

# Filter repayment records included in the analysis
included = repayments[
    repayments["Include_In_Analysis"]
    .astype(str).str.strip().str.lower().eq("yes")
]

# Calculate outstanding amount from included repayment records
repayment_outstanding = pd.to_numeric(
    included["Outstanding_Amount"], errors="coerce"
).fillna(0).sum()

print(
    f"Repayment History outstanding (included rows): "
    f"₹{repayment_outstanding:,.2f}"
)

# Show the number of included repayment records
print(f"Included repayment records: {len(included)}")

# Compare loan-level outstanding amounts by loan status
print("\nOutstanding amount by loan status:")

print(
    loans.assign(
        Outstanding_Amount=pd.to_numeric(
            loans["Outstanding_Amount"], errors="coerce"
        ).fillna(0)
    )
    .groupby("Loan_Status")["Outstanding_Amount"]
    .sum()
)

print("\n======================================================")

# Compare overdue loan counts using two different definitions
print("\n========== OVERDUE LOAN INVESTIGATION ==========")

loans = data["Loan_Applications"]
repayments = data["Repayment_History"]

# Method 1: Count unique loans with positive maximum overdue days
overdue_days = pd.to_numeric(
    loans["Max_Overdue_Days"], errors="coerce"
).fillna(0)

method_1 = loans.loc[
    overdue_days > 0, "Loan_ID"
].nunique()

print(f"Method 1 - Loan-level overdue loans: {method_1}")

# Method 2: Count unique loans with positive outstanding
# in repayment records included in the analysis
included = repayments[
    repayments["Include_In_Analysis"]
    .astype(str).str.strip().str.lower().eq("yes")
].copy()

included["Outstanding_Amount"] = pd.to_numeric(
    included["Outstanding_Amount"], errors="coerce"
).fillna(0)

method_2 = included.loc[
    included["Outstanding_Amount"] > 0, "Loan_ID"
].nunique()

print(f"Method 2 - Loans with positive repayment outstanding: {method_2}")

# Count unique loans with actual overdue days in included repayments
included["Overdue_Days"] = pd.to_numeric(
    included["Overdue_Days"], errors="coerce"
).fillna(0)

method_3 = included.loc[
    included["Overdue_Days"] > 0, "Loan_ID"
].nunique()

print(f"Method 3 - Loans with positive repayment overdue days: {method_3}")

print("\n================================================")
