# Banking Risk Project – Data Validation Results

## 1. Record Counts

| Dataset | Actual Records | Expected Records |
|---|---:|---:|
| Customer_Details | 501 | 501 including duplicate |
| Loan_Applications | 700 | 700 |
| Repayment_History | 3000 | 3000 |
| Branch_Details | 20 | 20 |

## 2. Duplicate Identifier Checks

| Identifier | Duplicate Count |
|---|---:|
| Customer_ID | 1 |
| Loan_ID | 0 |
| Repayment_ID | 0 |
| Branch_ID | 0 |

The duplicate Customer_ID is an intentionally introduced data-quality issue.

## 3. Relationship Validation

| Relationship Check | Invalid Records |
|---|---:|
| Customer to Branch | 0 |
| Loan to Customer | 0 |
| Loan to Branch | 0 |
| Repayment to Loan | 0 |

All tested foreign-key references point to existing identifiers.

## 4. Business Validation Finding

Repayments linked to Rejected or Pending loans: **1,980**.

This indicates a business consistency limitation in the generated dataset. These records must be reviewed during Excel cleaning and their treatment documented.

## 5. Conclusion

The generated workbook contains all four required datasets and the expected record counts. Identifier uniqueness and relationship checks passed except for the intentionally duplicated Customer_ID.

Additional business validation is required for repayments linked to Rejected or Pending loans.

The validation script completed successfully without modifying the raw workbook.