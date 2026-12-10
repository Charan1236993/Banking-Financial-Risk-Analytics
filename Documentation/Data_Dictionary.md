# Banking Risk Project – Data Dictionary

## 1. Customer_Details

| Field | Data Type | Description | Valid values / rules |
|---|---|---|---|
| Customer_ID | Text | Unique customer identifier | Format: CUST followed by four digits |
| Customer_Name | Text | Fictional customer name | Synthetic name |
| Age | Integer | Customer age | Generated range: 21–65 |
| Employment_Type | Text | Employment category | Salaried, Self-Employed, Business, Retired |
| Monthly_Income | Numeric | Monthly customer income | Generated range: 15,000–200,000 |
| City | Text | Customer city | Hyderabad, Bengaluru, Chennai, Mumbai, Delhi, Pune, Kolkata, Koratla, Warangal, Vijayawada |
| Branch_ID | Text | Customer's branch identifier | References Branch_Details |

## 2. Loan_Applications

| Field | Data Type | Description | Valid values / rules |
|---|---|---|---|
| Loan_ID | Text | Unique loan identifier | Format: LOAN followed by five digits |
| Customer_ID | Text | Customer associated with the loan | References Customer_Details |
| Loan_Type | Text | Loan category | Personal, Home, Vehicle |
| Loan_Amount | Numeric | Requested loan amount | Positive amount |
| Interest_Rate | Numeric | Annual interest rate | Percentage |
| Loan_Tenure_Months | Integer | Loan duration | 12, 24, 36, 48, 60, 120, 180, 240 |
| EMI_Amount | Numeric | Calculated monthly installment | Positive amount |
| Application_Date | Date | Loan application date | Generated between 2023-01-01 and the following 1,000 days |
| Loan_Status | Text | Application status | Approved, Rejected, Pending |
| Branch_ID | Text | Loan-associated branch | References Branch_Details |

## 3. Repayment_History

| Field | Data Type | Description | Valid values / rules |
|---|---|---|---|
| Repayment_ID | Text | Unique repayment identifier | Format: REP followed by six digits |
| Loan_ID | Text | Associated loan | References Loan_Applications |
| Due_Date | Date | Scheduled repayment date | Date value |
| Payment_Date | Date | Actual payment date | Date value or blank for unpaid records |
| Amount_Due | Numeric | Scheduled amount | Non-negative amount |
| Amount_Paid | Numeric | Amount received | Non-negative amount |
| Payment_Status | Text | Repayment status | Paid, Pending, Overdue, Partially Paid |

## 4. Branch_Details

| Field | Data Type | Description | Valid values / rules |
|---|---|---|---|
| Branch_ID | Text | Unique branch identifier | Format: BR followed by three digits |
| Branch_Name | Text | Fictional branch name | Fictional Bank Branch |
| City | Text | Branch city | Selected from the generated city list |
| Region | Text | Branch region | North, South, East, West |

## 5. Primary and Foreign Keys

| Dataset | Primary Key | Foreign Keys |
|---|---|---|
| Customer_Details | Customer_ID | Branch_ID |
| Loan_Applications | Loan_ID | Customer_ID, Branch_ID |
| Repayment_History | Repayment_ID | Loan_ID |
| Branch_Details | Branch_ID | None |

## 6. Dataset Relationships

- One customer can have multiple loan applications.
- One branch can be associated with multiple customers and loans.
- One loan can have multiple repayment records.
- All identifiers are generated using consistent formats.

## 7. Synthetic Data and Quality Notes

- All names and financial records are fictional.
- No real customer or confidential banking information is used.
- The generator intentionally introduces missing values, duplicate IDs, inconsistent labels, unusual numeric values and inconsistent date formats.
- Customer_ID has one intentional duplicate.
- Age and income values outside the generated valid ranges are intentional data-quality issues.
- Repayment records may exist for Rejected or Pending loans. This is a documented business consistency limitation.

**Important:** The valid ranges describe the intended generated data. They do not mean every raw record already satisfies these rules. Intentional data-quality issues must be handled during Excel cleaning.