
# Test AI-assisted explanations for banking anomalies
from validation import validate_workbook
from anomaly_detection import detect_anomalies
from ai_anomaly_explainer import generate_anomaly_explanations


# Ask for the Excel workbook location
file_path = input("Enter the full path of your Excel workbook: ")

# Validate and load the workbook
data, errors, sheet_counts = validate_workbook(file_path)

# Stop if workbook validation fails
if errors:
    print("\nWorkbook validation failed!")

    for error in errors:
        print(error)

else:
    print("\nWorkbook validation successful!")

    # Detect anomalies in the workbook
    anomaly_results = detect_anomalies(data)

    print("\nAnomaly detection completed.")
    print("Total anomaly records:", len(anomaly_results))

    # Generate verified explanations and optional AI draft
    explanation_report = generate_anomaly_explanations(
        anomaly_results
    )

    # Display the complete anomaly explanation report
    print("\n" + "=" * 60)
    print(explanation_report)
    print("=" * 60)

    print("\nAI anomaly explanation test completed successfully!")
