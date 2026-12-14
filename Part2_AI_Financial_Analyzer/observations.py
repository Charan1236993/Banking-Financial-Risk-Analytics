
# Generate measurable financial observations using Python
def generate_observations(data, kpis):

    # Access the loan application and repayment datasets
    loans = data["Loan_Applications"]
    repayments = data["Repayment_History"]

    # Calculate the total number of loan applications
    total_applications = kpis["Total Loan Applications"]

    # Calculate the loan approval rate
    approval_rate = (
        kpis["Approved Loans"] / total_applications
    ) * 100

    # Calculate the pending loan applications
    pending_loans = (
        loans["Loan_Status"].astype(str).str.strip().str.lower()
        == "pending"
    ).sum()

    # Calculate the rejected loan applications
    rejected_loans = (
        loans["Loan_Status"].astype(str).str.strip().str.lower()
        == "rejected"
    ).sum()

    # Calculate the percentage of overdue loans
    overdue_rate = (
        kpis["Overdue Loans"] / total_applications
    ) * 100

    # Calculate the total outstanding repayment amount
    outstanding_amount = kpis["Outstanding Amount"]

    # Store the five measurable observations
    observations = {
        "Loan Approval Rate": round(approval_rate, 2),
        "Pending Loan Applications": int(pending_loans),
        "Rejected Loan Applications": int(rejected_loans),
        "Overdue Loan Rate": round(overdue_rate, 2),
        "Outstanding Repayment Amount": round(
            outstanding_amount, 2
        )
    }

    # Return the calculated observations
    return observations
