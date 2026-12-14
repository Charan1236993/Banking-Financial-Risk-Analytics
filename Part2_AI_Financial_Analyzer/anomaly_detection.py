
# Detect unusual patterns and data-quality exceptions in banking records
import pandas as pd


# Main function to detect anomalies in the workbook
def detect_anomalies(data):

    # Access the loan and repayment datasets
    loans = data["Loan_Applications"].copy()
    repayments = data["Repayment_History"].copy()

    # Store all detected anomalies
    anomalies = []

    # Check 1: Detect unusually high loan amounts using the IQR method
    q1 = loans["Loan_Amount"].quantile(0.25)
    q3 = loans["Loan_Amount"].quantile(0.75)
    iqr = q3 - q1
    upper_limit = q3 + (1.5 * iqr)

    high_amount_loans = loans[
        loans["Loan_Amount"] > upper_limit
    ]

    for _, row in high_amount_loans.iterrows():
        anomalies.append({
            "Anomaly_Type": "Unusually High Loan Amount",
            "Record_ID": row["Loan_ID"],
            "Details": (
                f"Loan amount ₹{row['Loan_Amount']:,.2f} "
                f"exceeds the statistical threshold "
                f"₹{upper_limit:,.2f}."
            ),
            "Severity": "Review"
        })

    # Check 2: Detect loans overdue by more than 60 days
    overdue_loans = loans[
        loans["Max_Overdue_Days"] > 60
    ]

    for _, row in overdue_loans.iterrows():
        anomalies.append({
            "Anomaly_Type": "Long Overdue Loan",
            "Record_ID": row["Loan_ID"],
            "Details": (
                f"Loan has been overdue for "
                f"{row['Max_Overdue_Days']} days."
            ),
            "Severity": "High Review"
        })

    # Check 3: Detect unknown or missing loan categories
    valid_categories = ["Home", "Personal", "Vehicle"]

    unknown_categories = loans[
        ~loans["Loan_Type"].isin(valid_categories)
        | loans["Loan_Type"].isna()
    ]

    for _, row in unknown_categories.iterrows():
        anomalies.append({
            "Anomaly_Type": "Unknown Loan Category",
            "Record_ID": row["Loan_ID"],
            "Details": (
                f"Loan category '{row['Loan_Type']}' "
                f"is missing or not in the approved category list."
            ),
            "Severity": "Data Quality Review"
        })

    # Check 4: Detect zero or negative loan amounts
    invalid_amounts = loans[
        loans["Loan_Amount"] <= 0
    ]

    for _, row in invalid_amounts.iterrows():
        anomalies.append({
            "Anomaly_Type": "Invalid Loan Amount",
            "Record_ID": row["Loan_ID"],
            "Details": (
                f"Loan amount is "
                f"₹{row['Loan_Amount']:,.2f}."
            ),
            "Severity": "Data Quality Review"
        })

    # Check 5: Detect repayments linked to Pending or Rejected loans

    # Select loan IDs and rename the status column
    loan_status = loans[
        ["Loan_ID", "Loan_Status"]
    ].rename(
        columns={
            "Loan_Status": "Application_Status_For_Check"
        }
    )

    # Merge repayment records with loan application status
    repayment_status = repayments.merge(
        loan_status,
        on="Loan_ID",
        how="left"
    )

    # Identify repayments linked to Pending or Rejected applications
    exception_rows = repayment_status[
        repayment_status["Application_Status_For_Check"]
        .astype(str)
        .str.strip()
        .str.lower()
        .isin(["pending", "rejected"])
    ]

    # Add identified exceptions to the anomaly list
    for _, row in exception_rows.iterrows():
        anomalies.append({
            "Anomaly_Type": "Repayment Linked to Non-Approved Loan",
            "Record_ID": row["Repayment_ID"],
            "Details": (
                f"Repayment record is linked to a loan "
                f"with application status "
                f"'{row['Application_Status_For_Check']}'. "
                f"Verify the source records."
            ),
            "Severity": "Data Quality Review"
        })

    # Convert detected anomalies into a DataFrame
    anomaly_df = pd.DataFrame(
        anomalies,
        columns=[
            "Anomaly_Type",
            "Record_ID",
            "Details",
            "Severity"
        ]
    )

    # Return the anomaly results
    return anomaly_df
