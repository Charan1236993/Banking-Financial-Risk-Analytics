
# Banking & Financial Risk Analytics Platform

## 1. Project Overview

This project develops an AI-assisted Banking & Financial Risk Analytics Platform to analyse loan portfolio performance, customer information, repayment behaviour and financial risk indicators.

The project is divided into two parts:

- Part 1: Banking data generation, Excel data preparation and Power BI dashboard.
- Part 2: AI-powered financial analysis, interactive Streamlit dashboard and management report generation.

The project uses synthetic banking data and Python-based financial calculations. AI provides explanations and management support, while Python calculations remain the source of truth.

## 2. Business Problem

Banks need to monitor loan approvals, outstanding balances, overdue repayments and risk indicators across different branches and loan categories.

This project helps organise banking information, identify unusual records and provide financial insights to support management review.

## 3. Technologies Used

- Python - Data generation and financial calculations
- Pandas - Data processing and analysis
- Microsoft Excel - Data cleaning and preparation
- Power BI - Interactive financial dashboards
- Streamlit - AI-powered financial analysis application
- Plotly - Interactive charts
- Ollama - Local AI model integration
- Llama 3.2 - AI explanations and summaries

- Openpyxl - Excel workbook processing
- Python-docx - Word report generation
- Git and GitHub - Version control

## 4. Dataset Description

The Excel workbook contains four sheets:

| Sheet | Description |
|---|---|
| Customer_Details | Customer information, employment type, income and city |
| Loan_Applications | Loan details, application status, loan amount and risk category |
| Repayment_History | Repayment amounts, payment dates and outstanding balances |
| Branch_Details | Branch identifiers and branch information |

The project uses fictional customer and financial records.

## 5. Part 1 - Data Generation and Preparation

### Python Data Generation

The Python program generates the initial multi-sheet Excel workbook.

### Excel Data Preparation

The initial workbook was reviewed and prepared in Microsoft Excel.

The preparation process included:

- Reviewing duplicate and missing records.
- Standardising fields and data formats.
- Checking identifiers and relationships.
- Reviewing loan and repayment information.
- Preparing the final workbook for Power BI and Part 2 analysis.

### Final Workbook Record Counts

| Sheet | Records |
|---|---:|
| Customer_Details | 500 |
| Loan_Applications | 700 |
| Repayment_History | 3,000 |
| Branch_Details | 20 |

## 6. Part 1 - Power BI Dashboard

The Power BI report contains three pages.

### Page 1 - Executive Financial Overview

Shows headline financial KPIs, loan volume, loan value, outstanding amounts and loan trends.

### Page 2 - Loan Portfolio Analysis

Compares loan categories, branches, cities and customer segments.

### Page 3 - Repayment and Risk Analysis

Shows monthly repayment trends, outstanding amounts, overdue accounts and risk categories across branches and loan types.

### Key Business Insights

- 236 approved loans out of 700 applications.
- The Part 1 overdue-account measure reports 173 accounts and 85.22%, using its existing measure denominator.
- July has the highest repayment collection, while January has the lowest.
- Critical Risk appears frequently across branches and requires further review.
- Vehicle loans show the highest Critical Risk count in the loan-type comparison.

## 7. Part 2 - AI Financial Analyzer

Part 2 extends the project with a Python-based financial analysis system and an interactive Streamlit dashboard.

### Main Features

1. Excel Workbook Validation
   - Upload the cleaned Excel workbook.
   - Validate workbook structure and records.
   - Display record counts for all four sheets.

2. Financial KPI Analysis
   - Total customers.
   - Total loan applications.
   - Approved loans.
   - Loan approval rate.
   - Total application amount.
   - Approved loan amount.
   - Repayments received.
   - Outstanding amount.
   - Loans with outstanding repayment balances.
   - Overdue loans.

3. Branch and Loan Category Analysis
   - Branch-wise financial summaries.
   - Loan category summaries.
   - Interactive charts and comparisons.

4. AI-Powered Executive Summary
   - Python calculates verified financial figures.
   - Ollama generates an optional management summary.

5. Measurable Financial Observations
   - Python calculates financial observations.
   - AI provides explanations and management recommendations.

6. Natural Language Manager Q&A
   - Answers supported financial questions using verified Python calculations.
   - Unsupported questions are identified rather than answered with invented figures.

7. Banking Anomaly Detection
   - Identifies unusual loan amounts.
   - Detects long overdue loans.
   - Identifies unknown loan categories.
   - Flags repayments linked to non-approved loan applications.

8. AI-Assisted Anomaly Explanations
   - Explains detected anomaly categories.
   - Provides management recommendations.
   - Requires human verification of flagged records.

9. What-If Financial Scenario Analysis
   - Simulates changes in loan approval rate.
   - Simulates changes in repayments.
   - Simulates reductions in overdue loans.

10. Period Comparison
    - Compares 2024 and 2025 loan applications.
    - Compares approval rates and loan amounts.
    - Compares repayment records and amounts.

11. Word Management Report
    - Generates a downloadable Word report.
    - Includes financial KPIs, branch analysis, loan category analysis, observations, explanations and period comparison.

## 8. Part 2 - Verified Financial Results

The validated workbook produces the following results:

| KPI | Result |
|---|---:|
| Total Customers | 500 |
| Total Loan Applications | 700 |
| Approved Loans | 236 |
| Approval Rate | 33.71% |
| Overdue Loans | 203 |
| Overdue Loan Rate | 29.00% |
| Loans with Outstanding Repayment Balance | 173 |
| Outstanding Amount | ₹10,761,951.48 |
| Repayments Received | ₹28,684,126.22 |

The 203 overdue loans and 173 loans with outstanding repayment balances are different measures and should not be treated as interchangeable.

## 9. Period Comparison

The application data covers 2024 and 2025.

| Metric | 2024 | 2025 |
|---|---:|---:|
| Loan Applications | 271 | 185 |
| Approved Loans | 78 | 62 |
| Approval Rate | 28.78% | 33.51% |

The 2025 application dataset ends on 27 September 2025. Therefore, 2025 represents a partial year and should not be interpreted as a full-year comparison.

Repayment comparisons use actual payment dates and records marked for inclusion in the analysis.

## 10. Project Limitations and Responsible AI

- The dataset contains synthetic records and does not represent actual bank customers.
- Python calculations are the source of truth for financial figures.
- AI-generated explanations do not replace financial calculations or human decisions.
- Anomaly flags are indicators for investigation, not proof of fraud, default or misconduct.
- Risk indicators are simplified analytical measures, not official banking credit scores.
- What-if results are hypothetical scenarios, not forecasts or guaranteed outcomes.
- The 2025 loan application data covers only part of the year.
- Management recommendations require human review.

The system does not automatically approve or reject loan applications.

## 11. Project Structure

```text
Banking-Financial-Risk-Analytics/
|
|-- Python/
|   |-- generate_banking_data.py
|
|-- Excel/
|   |-- Banking_Risk_Analysis_Raw.xlsx
|   |-- Banking_Risk_Analysis_Final.xlsx
|
|-- PowerBI/
|   |-- Banking_Risk_Dashboard.pbix
|
|-- Documentation/
|   |-- Management_Insights.md
|
|-- Part2_AI_Financial_Analyzer/
|   |-- app.py
|   |-- analysis.py
|   |-- validation.py
|   |-- observations.py
|   |-- ai_observations.py
|   |-- ai_report.py
|   |-- qa_assistant.py
|   |-- anomaly_detection.py
|   |-- ai_anomaly_explainer.py
|   |-- what_if_analysis.py
|   |-- period_comparison.py
|   |-- report_builder.py
|   |-- requirements.txt
|   |-- test_*.py
|   |-- sample_reports/
|   |-- screenshots/
|
|-- README.md
|-- .gitignore
```

## 12. Conclusion

This project demonstrates an end-to-end banking financial analytics workflow using Python, Excel, Power BI, Streamlit and local AI integration.

Part 1 focuses on banking data preparation and visual analytics.

Part 2 extends the solution with financial KPI analysis, AI-assisted explanations, anomaly detection, manager Q&A, what-if analysis, period comparison and Word report generation.

The platform supports data-driven management review while maintaining human oversight.

## 13. GitHub Repository Workflow

The project is maintained using Git and GitHub.

- The main branch contains the project files.
- Changes are tracked through meaningful Git commits.
- Pull Requests can be used to review and merge project updates.
