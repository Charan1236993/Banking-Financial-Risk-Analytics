
# Generate AI-assisted explanations for detected banking anomalies
import ollama


# Main function to explain detected anomalies
def generate_anomaly_explanations(anomaly_df):

    # Check whether any anomalies were detected
    if anomaly_df.empty:
        return (
            "ANOMALY ANALYSIS REPORT\n\n"
            "No anomalies were detected in the workbook."
        )

    # Calculate anomaly counts by type
    anomaly_counts = (
        anomaly_df["Anomaly_Type"]
        .value_counts()
        .to_dict()
    )

    # Calculate anomaly counts by severity
    severity_counts = (
        anomaly_df["Severity"]
        .value_counts()
        .to_dict()
    )

    # Prepare verified Python-generated explanations
    explanations = []

    # Explain unusually high loan amounts
    if anomaly_counts.get("Unusually High Loan Amount", 0) > 0:
        explanations.append(
            "Unusually High Loan Amount: "
            "Some loan amounts exceed the statistical IQR threshold. "
            "Management should verify the loan documents, "
            "approval records, and amount accuracy."
        )

    # Explain long overdue loans
    if anomaly_counts.get("Long Overdue Loan", 0) > 0:
        explanations.append(
            "Long Overdue Loan: "
            "Some loans have more than 60 overdue days. "
            "Management should review repayment history, "
            "collection follow-up, and account status."
        )

    # Explain unknown loan categories
    if anomaly_counts.get("Unknown Loan Category", 0) > 0:
        explanations.append(
            "Unknown Loan Category: "
            "Some loan records contain missing or unexpected categories. "
            "Management should verify the source records "
            "and standardize category values."
        )

    # Explain invalid loan amounts
    if anomaly_counts.get("Invalid Loan Amount", 0) > 0:
        explanations.append(
            "Invalid Loan Amount: "
            "Some records contain zero or negative loan amounts. "
            "Management should check the source documents "
            "and correct invalid values."
        )

    # Explain repayments linked to Pending or Rejected loans
    if anomaly_counts.get(
        "Repayment Linked to Non-Approved Loan", 0
    ) > 0:
        explanations.append(
            "Repayment Linked to Non-Approved Loan: "
            "Some repayment records are associated with Pending "
            "or Rejected applications. This is a known data-quality "
            "limitation in the synthetic workbook. Management should "
            "verify loan status, repayment mapping, and source records."
        )

    # Build the verified Python report
    report = []

    report.append("BANKING ANOMALY EXPLANATION REPORT")
    report.append("=" * 50)

    report.append("\n1. ANOMALY SUMMARY")

    total_anomalies = len(anomaly_df)

    report.append(
        f"Total anomaly records identified: {total_anomalies:,}"
    )

    for anomaly_type, count in anomaly_counts.items():
        report.append(f"{anomaly_type}: {count:,}")

    report.append("\n2. SEVERITY SUMMARY")

    for severity, count in severity_counts.items():
        report.append(f"{severity}: {count:,}")

    report.append("\n3. VERIFIED EXPLANATIONS")

    for explanation in explanations:
        report.append(f"\n- {explanation}")

    report.append("\n4. MANAGEMENT RECOMMENDATIONS")

    report.append(
        "- Verify flagged records against original banking documents."
    )

    report.append(
        "- Investigate unusual loan amounts and overdue records."
    )

    report.append(
        "- Correct missing, invalid, or inconsistent source data."
    )

    report.append(
        "- Review repayment records linked to Pending or Rejected loans."
    )

    report.append(
        "- Require authorized staff to review every flagged record."
    )

    report.append("\n5. RESPONSIBLE AI AND HUMAN REVIEW")

    report.append(
        "- Anomaly flags are indicators for investigation, "
        "not proof of fraud or default."
    )

    report.append(
        "- The IQR threshold is a statistical screening rule, "
        "not an official banking risk limit."
    )

    report.append(
        "- Python calculations are the source of truth."
    )

    report.append(
        "- AI-generated explanations must not replace "
        "human verification or banking decisions."
    )

    # Join the verified report into one string
    verified_report = "\n".join(report)

    # Prepare only aggregated information for Ollama
    prompt = f"""
You are a banking data-quality analysis assistant.

Explain the following aggregated anomaly counts.

Anomaly counts:
{anomaly_counts}

Severity counts:
{severity_counts}

Provide:
1. A short explanation of the anomaly patterns.
2. Practical management recommendations.
3. Data-quality checks that should be performed.

Important rules:
- Do not invent figures.
- Do not identify anomalies as confirmed fraud.
- Do not make loan approval or rejection decisions.
- Recommend human verification.
- Do not assume that anomaly counts represent unique loans.
"""

    # Try generating an optional explanation using Ollama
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

        ollama_status = (
            "Ollama generated an optional explanation draft. "
            "It is not included in the verified Python report."
        )

    except Exception as error:
        ollama_status = (
            "Ollama was unavailable. "
            "The verified Python report was generated independently."
        )

    # Add AI integration status to the report
    verified_report += "\n\n6. AI INTEGRATION STATUS\n"
    verified_report += ollama_status

    # Return the verified report
    return verified_report
