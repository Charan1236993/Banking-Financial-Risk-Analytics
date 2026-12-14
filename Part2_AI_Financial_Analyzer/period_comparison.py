# Banking financial period comparison analysis

import pandas as pd


# Convert dates and prepare a dataset for period comparison
def prepare_period_data(data):

    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()

    # Convert application dates into datetime format
    loans["Application_Date"] = pd.to_datetime(
        loans["Application_Date"], errors="coerce"
    )

    # Convert repayment dates into datetime format
    repayments["Payment_Date"] = pd.to_datetime(
        repayments["Payment_Date"], errors="coerce"
    )

    return loans, repayments


# Calculate loan application metrics for a selected year
def calculate_loan_period_metrics(loans, year):

    # Filter loan applications for the selected year
    period_loans = loans[
        loans["Application_Date"].dt.year == year
    ].copy()

    # Calculate application and approval metrics
    total_applications = len(period_loans)

    approved_loans = (
        period_loans["Loan_Status"]
        .astype(str).str.strip().str.lower() == "approved"
    ).sum()

    # Calculate total application amount
    total_application_amount = period_loans[
        "Loan_Amount"
    ].sum()

    # Calculate approved loan amount
    approved_loan_amount = period_loans.loc[
        period_loans["Loan_Status"]
        .astype(str).str.strip().str.lower() == "approved",
        "Loan_Amount"
    ].sum()

    # Calculate approval rate
    approval_rate = (
        approved_loans / total_applications * 100
        if total_applications > 0 else 0
    )

    return {
        "Year": year,
        "Total Applications": total_applications,
        "Approved Loans": int(approved_loans),
        "Approval Rate (%)": round(approval_rate, 2),
        "Total Application Amount": round(
            total_application_amount, 2
        ),
        "Approved Loan Amount": round(
            approved_loan_amount, 2
        )
    }


# Calculate repayment metrics for a selected year
def calculate_repayment_period_metrics(repayments, year):

    # Include only repayment records approved for analysis
    included = repayments[
        repayments["Include_In_Analysis"]
        .astype(str).str.strip().str.lower() == "yes"
    ].copy()

    # Filter repayments by actual payment date
    period_repayments = included[
        included["Payment_Date"].dt.year == year
    ].copy()

    # Calculate repayment amount received
    repayments_received = period_repayments[
        "Amount_Paid"
    ].sum()

    # Count repayment records
    repayment_records = len(period_repayments)

    return {
        "Year": year,
        "Repayment Records": repayment_records,
        "Repayments Received": round(
            repayments_received, 2
        )
    }


# Compare financial performance between two years
def compare_financial_periods(data, year_one=2024, year_two=2025):

    # Prepare loan and repayment datasets
    loans, repayments = prepare_period_data(data)

    # Calculate loan metrics for both years
    loan_year_one = calculate_loan_period_metrics(
        loans, year_one
    )

    loan_year_two = calculate_loan_period_metrics(
        loans, year_two
    )

    # Calculate repayment metrics for both years
    repayment_year_one = calculate_repayment_period_metrics(
        repayments, year_one
    )

    repayment_year_two = calculate_repayment_period_metrics(
        repayments, year_two
    )

    # Create comparison tables
    loan_comparison = pd.DataFrame([
        loan_year_one,
        loan_year_two
    ])

    repayment_comparison = pd.DataFrame([
        repayment_year_one,
        repayment_year_two
    ])

    return loan_comparison, repayment_comparison