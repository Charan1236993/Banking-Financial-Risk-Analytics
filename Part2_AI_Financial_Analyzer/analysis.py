
# Import pandas for financial calculations and data summaries
import pandas as pd


# Convert a column to numeric values and safely replace invalid values with zero
def numeric_column(dataframe, column):
    return pd.to_numeric(
        dataframe[column], errors="coerce"
    ).fillna(0)


# Calculate the main financial KPIs from the validated workbook
def calculate_kpis(data):
    customers = data["Customer_Details"]
    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()

    # Identify repayment records included in the analysis
    included = repayments[
        repayments["Include_In_Analysis"]
        .astype(str).str.strip().str.lower().eq("yes")
    ].copy()

    # Convert financial and overdue columns into numeric values
    loans["Loan_Amount"] = numeric_column(loans, "Loan_Amount")
    loans["Outstanding_Amount"] = numeric_column(
        loans, "Outstanding_Amount"
    )
    loans["Max_Overdue_Days"] = numeric_column(
        loans, "Max_Overdue_Days"
    )

    included["Amount_Paid"] = numeric_column(
        included, "Amount_Paid"
    )
    included["Outstanding_Amount"] = numeric_column(
        included, "Outstanding_Amount"
    )
    included["Overdue_Days"] = numeric_column(
        included, "Overdue_Days"
    )

    # Calculate loan counts and amounts without counting duplicate IDs
    total_customers = customers["Customer_ID"].nunique()
    total_loans = loans["Loan_ID"].nunique()

    approved_loans = loans[
        loans["Loan_Status"].astype(str).str.strip().str.lower()
        .eq("approved")
    ]

    total_application_amount = loans["Loan_Amount"].sum()
    approved_loan_amount = approved_loans["Loan_Amount"].sum()

    # Calculate the loan approval rate as a percentage
    approval_rate = (
        approved_loans["Loan_ID"].nunique() / total_loans * 100
        if total_loans > 0 else 0
    )

    # Calculate repayment and outstanding amounts
    repayments_received = included["Amount_Paid"].sum()
    outstanding_amount = loans["Outstanding_Amount"].sum()

    # Count unique loans with positive outstanding repayment balances
    loans_with_outstanding = included.loc[
        included["Outstanding_Amount"] > 0, "Loan_ID"
    ].nunique()

    # Count overdue loans using positive overdue days in included repayments
    overdue_loans = included.loc[
        included["Overdue_Days"] > 0, "Loan_ID"
    ].nunique()

    # Return clearly named KPI values
    return {
        "Total Customers": int(total_customers),
        "Total Loan Applications": int(total_loans),
        "Approved Loans": int(approved_loans["Loan_ID"].nunique()),
        "Approval Rate": round(float(approval_rate), 2),
        "Total Application Amount": round(
            float(total_application_amount), 2
        ),
        "Approved Loan Amount": round(
            float(approved_loan_amount), 2
        ),
        "Repayments Received": round(
            float(repayments_received), 2
        ),
        "Outstanding Amount": round(
            float(outstanding_amount), 2
        ),
        "Loans with Outstanding Repayment Balance": int(
            loans_with_outstanding
        ),
        "Overdue Loans": int(overdue_loans)
    }


# Create a branch-level summary of loan applications and risk indicators
def branch_summary(data):
    loans = data["Loan_Applications"].copy()

    # Convert relevant columns to numeric values
    loans["Loan_Amount"] = numeric_column(loans, "Loan_Amount")
    loans["Outstanding_Amount"] = numeric_column(
        loans, "Outstanding_Amount"
    )
    loans["Max_Overdue_Days"] = numeric_column(
        loans, "Max_Overdue_Days"
    )

    # Identify approved applications
    loans["Approved_Loan_Amount"] = loans["Loan_Amount"].where(
        loans["Loan_Status"].astype(str).str.strip().str.lower()
        .eq("approved"),
        0
    )

    # Group loan information by branch
    summary = loans.groupby("Branch_ID", dropna=False).agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Application_Amount=("Loan_Amount", "sum"),
        Approved_Loan_Amount=("Approved_Loan_Amount", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Overdue_Loans=(
            "Max_Overdue_Days",
            lambda values: (values > 0).sum()
        )
    ).reset_index()

    # Add branch names and locations
    branches = data["Branch_Details"][
        ["Branch_ID", "Branch_Name", "City", "Region"]
    ]

    return summary.merge(
        branches, on="Branch_ID", how="left"
    )


# Create a summary grouped by loan category
def loan_category_summary(data):
    loans = data["Loan_Applications"].copy()

    # Convert relevant columns to numeric values
    loans["Loan_Amount"] = numeric_column(loans, "Loan_Amount")
    loans["Outstanding_Amount"] = numeric_column(
        loans, "Outstanding_Amount"
    )
    loans["Max_Overdue_Days"] = numeric_column(
        loans, "Max_Overdue_Days"
    )

    # Preserve missing and unknown categories instead of silently removing them
    loans["Loan_Type"] = loans["Loan_Type"].fillna("Missing")

    # Calculate approved loan amounts separately
    loans["Approved_Loan_Amount"] = loans["Loan_Amount"].where(
        loans["Loan_Status"].astype(str).str.strip().str.lower()
        .eq("approved"),
        0
    )

    # Group loan information by category
    summary = loans.groupby("Loan_Type", dropna=False).agg(
        Total_Loans=("Loan_ID", "nunique"),
        Total_Application_Amount=("Loan_Amount", "sum"),
        Approved_Loan_Amount=("Approved_Loan_Amount", "sum"),
        Outstanding_Amount=("Outstanding_Amount", "sum"),
        Overdue_Loans=(
            "Max_Overdue_Days",
            lambda values: (values > 0).sum()
        )
    ).reset_index()

    return summary
