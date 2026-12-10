# Banking & Financial Risk Analytics Platform

## 1. Project Overview

This project develops an AI-assisted Banking & Financial Risk Analytics Platform to analyse loan portfolio performance, customer information, repayment behaviour and financial risk indicators.

The project uses synthetic banking data generated with Python, prepares the data in Microsoft Excel, and presents financial insights through an interactive Power BI dashboard.

## 2. Business Problem

The banking organisation needs to monitor loan approvals, outstanding balances, overdue repayments and risk categories across different branches, cities and loan types.

This project helps organise banking information and identify areas that may require further management review.

## 3. Technologies Used

- Generative AI – Dataset design and project assistance
- Python – Synthetic data generation
- Microsoft Excel – Data cleaning and preparation
- Power BI – Data modelling, DAX measures and dashboards
- Git and GitHub – Version control and project publishing

## 4. Dataset Description

The Excel workbook contains four sheets:

| Sheet | Description |
|---|---|
| Customer_Details | Customer information, employment type, income and city |
| Loan_Applications | Loan details, application status, loan amount and risk category |
| Repayment_History | Repayment amounts, payment dates and outstanding balances |
| Branch_Details | Branch identifiers and branch information |

The project uses fictional customer and financial records.

## 5. Python Data Generation

The Python program generates the initial multi-sheet Excel workbook.

### Run the program

From the project root folder, activate the virtual environment and run:

```powershell
.\venv\Scripts\Activate.ps1
python .\Python\generate_banking_data.py
```

The generated workbook is saved in the Excel folder.

## 6. Excel Data Preparation

The initial workbook was reviewed and prepared in Microsoft Excel.

The preparation process included:

- Reviewing duplicate and missing records.
- Standardising fields and data formats.
- Checking identifiers and relationships.
- Reviewing loan and repayment information.
- Preparing the final workbook for Power BI.

The raw and final workbooks are retained as project evidence.

## 7. Power BI Dashboard

The Power BI report contains three pages.

### Page 1 – Executive Financial Overview

Shows headline financial KPIs, loan volume, loan value, outstanding amounts, overdue accounts and loan trends.

### Page 2 – Loan Portfolio Analysis

Compares loan categories, branches, cities and customer segments.

### Page 3 – Repayment and Risk Analysis

Shows monthly repayment trends, outstanding amounts, overdue accounts and risk categories across branches and loan types.

### Key KPIs

- Total Customers
- Total Loans
- Approved Loans
- Total Loan Amount
- Average Loan Amount
- Total Outstanding
- Total Repayments Received
- Overdue Accounts
- Overdue Account Percentage
- High Risk Accounts

## 8. Key Business Insights

1. The dashboard shows 236 approved loans out of 700 total loans.
2. The dashboard shows 173 overdue accounts and an overdue account percentage of 85.22%, based on the existing measure denominator.
3. July has the highest repayment collection, while January has the lowest. Collections fluctuate throughout the year.
4. Critical Risk appears frequently across branches and requires further review.
5. Vehicle loans show the highest Critical Risk count in the loan-type comparison.

These observations are intended to support further investigation and management review.

## 9. Project Limitations

- The dataset contains synthetic records and does not represent actual bank customers.
- Risk categories are simplified analytical indicators.
- A risk category does not prove that a customer will default.
- Dashboard results depend on the definitions and filters used in the measures.

## 10. Project Structure

```text
Banking-Financial-Risk-Analytics/
│
├── Python/
│   └── generate_banking_data.py
│
├── Excel/
│   ├── Banking_Risk_Analysis_Raw.xlsx
│   └── Banking_Risk_Analysis_Final.xlsx
│
├── PowerBI/
│   └── Banking_Risk_Dashboard.pbix
│
├── Documentation/
│   └── Management_Insights.md
│
└── README.md
```

## 11. Conclusion

This project demonstrates an end-to-end financial analytics workflow using Generative AI, Python, Excel, Power BI and GitHub. It provides an organised view of loan portfolio performance, repayment behaviour and financial risk indicators to support data-driven management review.
## GitHub Repository Workflow

The project is maintained using Git and GitHub for version control.

- The `main` branch contains the completed project files.
- The `documentation` branch is used for documentation updates.
- Project changes are tracked through meaningful Git commits.
- Documentation updates are submitted through a Pull Request and merged into the main branch.