
# Perform hypothetical banking financial what-if analysis


# Main function to calculate what-if scenarios
def perform_what_if_analysis(
    kpis,
    approval_increase=5,
    repayment_increase=10,
    overdue_reduction=5
):

    # Extract the original financial KPI values
    total_applications = kpis["Total Loan Applications"]
    approved_loans = kpis["Approved Loans"]
    repayments_received = kpis["Repayments Received"]
    overdue_loans = kpis["Overdue Loans"]

    # Calculate the original loan approval rate
    original_approval_rate = (
        approved_loans / total_applications
    ) * 100

    # Calculate the hypothetical approval rate
    new_approval_rate = min(
        original_approval_rate + approval_increase,
        100
    )

    # Estimate the number of approved loans under the new rate
    projected_approved_loans = round(
        total_applications * new_approval_rate / 100
    )

    # Calculate the additional approved loans
    additional_approved_loans = (
        projected_approved_loans - approved_loans
    )

    # Calculate the hypothetical repayment amount
    projected_repayments = (
        repayments_received
        * (1 + repayment_increase / 100)
    )

    # Calculate the additional repayment amount
    additional_repayments = (
        projected_repayments - repayments_received
    )

    # Calculate the hypothetical overdue loan count
    projected_overdue_loans = round(
        overdue_loans * (1 - overdue_reduction / 100)
    )

    # Calculate the reduction in overdue loans
    reduced_overdue_loans = (
        overdue_loans - projected_overdue_loans
    )

    # Store the original and projected results
    results = {
        "Loan Approval Scenario": {
            "Original Approval Rate (%)": round(
                original_approval_rate, 2
            ),
            "Projected Approval Rate (%)": round(
                new_approval_rate, 2
            ),
            "Original Approved Loans": approved_loans,
            "Projected Approved Loans": projected_approved_loans,
            "Additional Approved Loans": additional_approved_loans
        },

        "Repayment Scenario": {
            "Original Repayments Received": round(
                repayments_received, 2
            ),
            "Projected Repayments Received": round(
                projected_repayments, 2
            ),
            "Additional Repayments": round(
                additional_repayments, 2
            )
        },

        "Overdue Reduction Scenario": {
            "Original Overdue Loans": overdue_loans,
            "Projected Overdue Loans": projected_overdue_loans,
            "Reduced Overdue Loans": reduced_overdue_loans
        }
    }

    # Return the calculated scenario results
    return results
