# Banking & Financial Risk Analytics — Data Validation Rules

## 1. Unique Identifier Rules

The project uses four identifiers:

| Identifier | Dataset | Validation rule |
|---|---|---|
| Customer_ID | Customer_Details | Each original customer must have a unique ID |
| Loan_ID | Loan_Applications | Every loan must have a unique ID |
| Repayment_ID | Repayment_History | Every repayment must have a unique ID |
| Branch_ID | Branch_Details | Every branch must have a unique ID |

Identifiers are generated programmatically by Python and stored consistently as text.

Duplicate Customer_ID values are intentionally introduced as a data-quality issue in the initial workbook. They must be identified and handled during Excel cleaning.

## 2. Relationship Validation

The following relationships must be checked:

- Customer_Details.Customer_ID → Loan_Applications.Customer_ID
- Branch_Details.Branch_ID → Customer_Details.Branch_ID
- Branch_Details.Branch_ID → Loan_Applications.Branch_ID
- Loan_Applications.Loan_ID → Repayment_History.Loan_ID

Every foreign key should refer to an existing identifier in its parent dataset.

## 3. Fictional Data Validation

- Customer names must be synthetic.
- Customer financial information must be generated for this project.
- Loan and repayment records must be fictional.
- Branch names and locations must be used only as synthetic project records.
- No real customer records or confidential banking information may be used.

## 4. Data Quality Validation

The generated workbook must be inspected for:

- Missing values.
- Duplicate customer identifiers.
- Inconsistent date formats.
- Inconsistent status labels.
- Invalid or unusual numeric values.
- Invalid or unmatched identifiers.

## 5. Validation Purpose

These checks help ensure that the final Excel workbook is consistent and suitable for Power BI analysis.

All intentional data-quality issues must be corrected or documented during Excel preparation.
