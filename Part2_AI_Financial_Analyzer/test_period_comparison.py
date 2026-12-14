# Test the 2024 versus 2025 financial period comparison

from validation import validate_workbook
from period_comparison import compare_financial_periods


# Load and validate the cleaned Excel workbook
file_path = r"C:\Users\charankumarm\Desktop\Banking-Financial-Risk-Analytics\Excel\Banking_Risk_Analysis_Final.xlsx"

data, errors, sheet_counts = validate_workbook(file_path)

# Stop if workbook validation fails
if errors:
    print("Workbook validation failed:")
    for error in errors:
        print(error)

else:
    print("Workbook validation successful!")

    # Compare financial performance for 2024 and 2025
    loan_comparison, repayment_comparison = (
        compare_financial_periods(data, 2024, 2025)
    )

    # Display loan application comparison
    print("\n========== LOAN APPLICATION PERIOD COMPARISON ==========")
    print(loan_comparison.to_string(index=False))

    # Display repayment comparison
    print("\n========== REPAYMENT PERIOD COMPARISON ==========")
    print(repayment_comparison.to_string(index=False))

    print("\nPeriod comparison test completed successfully!")