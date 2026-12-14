
# Test hypothetical banking financial scenarios
from validation import validate_workbook
from analysis import calculate_kpis
from what_if_analysis import perform_what_if_analysis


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

    # Calculate the original financial KPIs
    kpis = calculate_kpis(data)

    # Run the hypothetical what-if scenarios
    results = perform_what_if_analysis(
        kpis,
        approval_increase=5,
        repayment_increase=10,
        overdue_reduction=5
    )

    # Display the loan approval scenario
    print("\n========== LOAN APPROVAL SCENARIO ==========")

    for metric, value in results["Loan Approval Scenario"].items():
        print(f"{metric}: {value}")

    # Display the repayment scenario
    print("\n========== REPAYMENT SCENARIO ==========")

    for metric, value in results["Repayment Scenario"].items():

        if "Repayments" in metric:
            print(f"{metric}: ₹{value:,.2f}")
        else:
            print(f"{metric}: {value}")

    # Display the overdue reduction scenario
    print("\n========== OVERDUE REDUCTION SCENARIO ==========")

    for metric, value in results["Overdue Reduction Scenario"].items():
        print(f"{metric}: {value}")

    # Display the responsible AI reminder
    print("\nIMPORTANT:")
    print(
        "These results are hypothetical scenarios, "
        "not actual financial outcomes or predictions."
    )

    print("\nWhat-If Analysis test completed successfully!")
