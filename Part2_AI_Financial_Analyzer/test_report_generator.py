
# Import the workbook validation function
from validation import validate_workbook

# Import the financial analysis functions
from analysis import (
    calculate_kpis,
    branch_summary,
    loan_category_summary
)

# Import the Python observation calculation function
from observations import generate_observations

# Import the executive summary generation function
from ai_report import generate_executive_summary

# Import the observation explanation function
from ai_observations import generate_ai_observations

# Import the Word report generator
from report_builder import generate_management_report

# Import the period comparison function for Q25
from period_comparison import compare_financial_periods


# Specify the cleaned Excel workbook path
file_path = (
    r"C:\Users\charankumarm\Desktop"
    r"\Banking-Financial-Risk-Analytics\Excel"
    r"\Banking_Risk_Analysis_Final.xlsx"
)


# Step 1: Validate the Excel workbook
print("\n========== WORKBOOK VALIDATION ==========")

print("\nValidating the Excel workbook...")

data, errors, sheet_counts = validate_workbook(file_path)


# Stop execution if workbook validation fails
if errors:

    print("\nWorkbook validation failed:")

    for error in errors:
        print("-", error)

    raise SystemExit


print("\nWorkbook validation successful!")

# Display the validated worksheet record counts
print("\nWorkbook Record Counts:")

for sheet_name, count in sheet_counts.items():

    print(f"{sheet_name}: {count}")


# Step 2: Calculate financial KPIs using Python
print("\n========== FINANCIAL KPI CALCULATION ==========")

print("\nCalculating financial KPIs...")

kpis = calculate_kpis(data)

# Display the calculated KPIs
for metric, value in kpis.items():

    print(f"{metric}: {value}")


# Step 3: Calculate branch-wise financial analysis
print("\n========== BRANCH ANALYSIS ==========")

print("\nCalculating branch-wise financial results...")

branch_data = branch_summary(data)

print(branch_data.to_string(index=False))


# Step 4: Calculate loan category analysis
print("\n========== LOAN CATEGORY ANALYSIS ==========")

print("\nCalculating loan category results...")

loan_category_data = loan_category_summary(data)

print(loan_category_data.to_string(index=False))


# Step 5: Generate five measurable financial observations
print("\n========== FINANCIAL OBSERVATIONS ==========")

print("\nGenerating measurable observations...")

observations = generate_observations(data, kpis)

# Display the observations
for name, value in observations.items():

    print(f"{name}: {value}")


# Step 6: Generate the verified financial executive summary
print("\n========== EXECUTIVE SUMMARY ==========")

print("\nGenerating financial executive summary...")

# Pass both KPIs and validated workbook data
executive_summary = generate_executive_summary(
    kpis,
    data
)

print(executive_summary)


# Step 7: Generate financial observation explanations
print("\n========== OBSERVATION EXPLANATIONS ==========")

print("\nGenerating financial observation explanations...")

observation_report = generate_ai_observations(
    observations
)

print(observation_report)


# Step 8: Calculate Q25 period comparison analysis
print("\n========== PERIOD COMPARISON ANALYSIS ==========")

print("\nComparing financial performance between 2024 and 2025...")

loan_comparison, repayment_comparison = compare_financial_periods(
    data,
    year_one=2024,
    year_two=2025
)

# Display loan application comparison
print("\nLoan Application Comparison:")

print(loan_comparison.to_string(index=False))

# Display repayment comparison
print("\nRepayment Comparison:")

print(repayment_comparison.to_string(index=False))


# Step 9: Generate the complete Word management report
print("\n========== WORD REPORT GENERATION ==========")

print("\nCreating the Word management report...")

report_path = generate_management_report(
    kpis=kpis,
    branch_data=branch_data,
    loan_category_data=loan_category_data,
    observations=observations,
    executive_summary=executive_summary,
    observation_report=observation_report,

    # Pass Q25 loan application comparison data
    loan_comparison=loan_comparison,

    # Pass Q25 repayment comparison data
    repayment_comparison=repayment_comparison,

    output_path="Banking_Financial_Management_Report_AI_Final.docx"
)


# Step 10: Display the final report generation result
print("\n==============================================")
print("WORD MANAGEMENT REPORT GENERATED SUCCESSFULLY!")
print("==============================================")

print("\nReport Location:", report_path)

print("\nThe report includes:")

print("1. Financial Performance Overview")
print("2. Branch-Wise Financial Analysis")
print("3. Loan Category Analysis")
print("4. Measurable Financial Observations")
print("5. Financial Executive Summary")
print("6. Observation Explanations and Management Checks")
print("7. Data Limitations and Human Review")
print("8. Period Comparison Analysis (2024 vs 2025)")

print("\nAll eight report sections have been generated successfully.")
