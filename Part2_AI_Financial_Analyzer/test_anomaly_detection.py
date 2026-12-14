# Test anomaly detection using the validated banking workbook
from validation import validate_workbook
from anomaly_detection import detect_anomalies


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

    # Run the anomaly detection function
    anomaly_results = detect_anomalies(data)

    # Display the detected anomalies
    print("\n========== BANKING ANOMALY DETECTION ==========")

    # Check whether any anomalies were identified
    if anomaly_results.empty:
        print("\nNo anomalies detected.")

    else:
        print("\nTotal Anomalies Detected:", len(anomaly_results))

        # Display a summary by anomaly type
        print("\n========== ANOMALY SUMMARY ==========")
        print(
            anomaly_results["Anomaly_Type"]
            .value_counts()
        )

        # Display the detailed anomaly records
        print("\n========== ANOMALY DETAILS ==========")
        print(anomaly_results.to_string(index=False))

    print("\nAnomaly detection test completed successfully!")