
# Import the workbook validation function
from validation import validate_workbook

# Import the financial KPI calculation function
from analysis import calculate_kpis

# Import the AI executive summary function
from ai_report import generate_executive_summary


# Ask for the Part 1 Excel workbook location
file_path = input(
    "Enter the full path of your Excel workbook: "
).strip().strip('"')


# Validate and load the Excel workbook
print("\nValidating the Excel workbook...")

data, errors, sheet_counts = validate_workbook(file_path)


# Stop the test if workbook validation fails
if errors:

    print("\nWorkbook validation failed:")

    for error in errors:
        print("-", error)

    raise SystemExit


# Calculate the financial KPIs using Python
print("\nWorkbook validation successful!")

print("\nCalculating financial KPIs...")

kpis = calculate_kpis(data)


# Generate the verified executive summary
print("\nGenerating financial executive summary...")

summary = generate_executive_summary(
    kpis,
    data
)


# Display the final executive summary
print("\n========== FINANCIAL EXECUTIVE SUMMARY ==========")

print(summary)

print("\n=================================================")
