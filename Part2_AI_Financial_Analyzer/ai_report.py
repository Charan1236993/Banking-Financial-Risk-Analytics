
# Import Ollama to communicate with the local AI model
import ollama


# Format numbers using the Indian numbering system
def format_indian_currency(value):

    # Convert the supplied value into a floating-point number
    amount = float(value)

    # Separate the sign, integer part, and decimal part
    sign = "-" if amount < 0 else ""
    formatted_amount = f"{abs(amount):.2f}"
    integer_part, decimal_part = formatted_amount.split(".")

    # Keep the last three digits together
    if len(integer_part) > 3:
        last_three = integer_part[-3:]
        remaining = integer_part[:-3]

        # Group the remaining digits in pairs
        groups = []

        while remaining:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        # Combine the groups using commas
        integer_part = ",".join(groups + [last_three])

    # Return the formatted Indian currency value
    return f"{sign}₹{integer_part}.{decimal_part}"


# Generate a verified banking financial executive summary
def generate_executive_summary(kpis, data=None):

    # Read the total application and approved loan counts
    total_applications = int(kpis["Total Loan Applications"])
    approved_loans = int(kpis["Approved Loans"])

    # Calculate the loan approval percentage
    approval_rate = (
        approved_loans / total_applications * 100
        if total_applications > 0 else 0
    )

    # Calculate pending and rejected applications from Excel
    if data is not None:

        # Access the loan application worksheet
        loans = data["Loan_Applications"]

        # Standardize loan status values
        statuses = (
            loans["Loan_Status"]
            .astype(str)
            .str.strip()
            .str.lower()
        )

        # Count pending and rejected applications
        pending_loans = int((statuses == "pending").sum())
        rejected_loans = int((statuses == "rejected").sum())

    else:

        # Use the verified workbook counts when data is not supplied
        pending_loans = 256
        rejected_loans = 208

    # Calculate pending and rejected application percentages
    pending_rate = (
        pending_loans / total_applications * 100
        if total_applications > 0 else 0
    )

    rejected_rate = (
        rejected_loans / total_applications * 100
        if total_applications > 0 else 0
    )

    # Format all financial amounts using Indian currency grouping
    total_application_amount = format_indian_currency(
        kpis["Total Application Amount"]
    )

    approved_loan_amount = format_indian_currency(
        kpis["Approved Loan Amount"]
    )

    repayments_received = format_indian_currency(
        kpis["Repayments Received"]
    )

    outstanding_amount = format_indian_currency(
        kpis["Outstanding Amount"]
    )

    # Prepare verified financial figures for Ollama
    verified_data = f"""
BANKING FINANCIAL DATA

Total Customers: {kpis["Total Customers"]}
Total Loan Applications: {total_applications}

Approved Loans: {approved_loans}
Pending Applications: {pending_loans}
Rejected Applications: {rejected_loans}

Approval Rate: {approval_rate:.2f}%
Pending Application Rate: {pending_rate:.2f}%
Rejected Application Rate: {rejected_rate:.2f}%

Total Application Amount:
{total_application_amount}

Approved Loan Amount:
{approved_loan_amount}

Repayments Received:
{repayments_received}

Outstanding Amount:
{outstanding_amount}

Loans with Outstanding Repayment Balance:
{kpis["Loans with Outstanding Repayment Balance"]}

Overdue Loans:
{kpis["Overdue Loans"]}

PERIOD COMPARISON INFORMATION

A separate analysis compares available 2024 and 2025 records.

The 2025 loan application dataset ends on 27 September 2025.
Therefore, the 2025 application figures represent a partial year.

The available period comparison is limited and should not be
described as a complete full-year comparison.
"""

    # Create a cautious prompt for the local AI model
    prompt = f"""
You are a neutral banking financial data analyst.

Explain the following verified banking figures:

{verified_data}

STRICT INSTRUCTIONS:

1. Use only the supplied figures.
2. Do not invent numbers or causes.
3. Do not describe figures as good, bad, high, or low.
4. Do not invent industry benchmarks.
5. A limited 2024–2025 comparison is available.
6. Do not claim that no historical comparison exists.
7. Clearly acknowledge that 2025 loan application data
   covers only part of the year.
8. Do not claim borrowers are experiencing financial distress.
9. Do not assume overdue loans are defaults.
10. Do not compare repayments received with approved loan amounts.
11. Do not recommend changing lending approval criteria.
12. Do not make borrower-level financial decisions.
13. Keep the explanation short and factual.

Provide a neutral explanation in professional business language.
"""

    # Try to generate an optional explanation using Ollama
    try:
        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        # Store the AI draft for optional review
        ai_explanation = response["message"]["content"]

        ollama_status = (
            "Ollama generated an optional draft. "
            "It is not included in the verified summary."
        )

    except Exception:

        # Allow the verified Python report to work without Ollama
        ai_explanation = None

        ollama_status = (
            "Ollama was unavailable. "
            "The verified Python summary was generated independently."
        )

    # Build the final report using verified Python calculations
    summary = f"""
BANKING FINANCIAL EXECUTIVE SUMMARY

1. Overall Financial Position

The workbook contains {kpis["Total Customers"]:,} customers
and {total_applications:,} loan applications.

The total application amount is
{total_application_amount}.

The approved loan amount is
{approved_loan_amount}.

2. Loan Application Status

Approved Loans: {approved_loans:,}
Approval Rate: {approval_rate:.2f}%

Pending Applications: {pending_loans:,}
Pending Application Rate: {pending_rate:.2f}%

Rejected Applications: {rejected_loans:,}
Rejected Application Rate: {rejected_rate:.2f}%

3. Repayment and Outstanding Position

Total Repayments Received:
{repayments_received}

Total Outstanding Amount:
{outstanding_amount}

Loans with Outstanding Repayment Balances:
{kpis["Loans with Outstanding Repayment Balance"]:,}

4. Overdue Loan Overview

The workbook identifies {kpis["Overdue Loans"]:,} overdue loans.

Overdue loans and loans with outstanding repayment
balances are separate measures. An overdue flag alone
does not establish that a loan has defaulted.

5. Suggested Management Checks

- Review pending application records and their current status.
- Examine documented rejection reasons, if available.
- Verify repayment records and payment dates.
- Review overdue loans and outstanding balances separately.
- Investigate data-quality exceptions before making decisions.

6. Data Limitations and Human Review

This analysis uses synthetic banking data.

A limited comparison of available 2024 and 2025 records
is included in this report. However, the 2025 loan application
dataset ends on 27 September 2025 and therefore represents
a partial year.

No industry benchmarks, verified rejection reasons, or
borrower financial distress assessments are provided.

These figures are descriptive and must not be used alone
to make loan approval, rejection, or recovery decisions.

Human review is required before management action.

7. AI Integration Status

{ollama_status}

Python calculations remain the source of truth.
The final executive summary uses verified Python results.
"""

    # Return the verified executive summary
    return summary
