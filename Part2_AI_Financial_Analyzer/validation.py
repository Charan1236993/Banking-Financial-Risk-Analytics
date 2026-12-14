
# Import pandas to read and validate Excel workbook data
import pandas as pd

# Define the required Excel sheets and the columns needed from each sheet
REQUIRED_COLUMNS = {
    "Customer_Details": [
        "Customer_ID",
        "Age",
        "Employment_Type",
        "Monthly_Income",
        "City",
        "Branch_ID"
    ],
    "Loan_Applications": [
        "Loan_ID",
        "Customer_ID",
        "Loan_Type",
        "Loan_Amount",
        "Interest_Rate",
        "Loan_Status",
        "Branch_ID",
        "Outstanding_Amount",
        "Max_Overdue_Days",
        "Loan_Risk_Category"
    ],
    "Repayment_History": [
        "Repayment_ID",
        "Loan_ID",
        "Amount_Due",
        "Amount_Paid",
        "Payment_Status",
        "Include_In_Analysis",
        "Overdue_Days",
        "Branch_ID"
    ],
    "Branch_Details": [
        "Branch_ID",
        "Branch_Name",
        "City",
        "Region"
    ]
}


# Validate the uploaded Excel workbook
def validate_workbook(uploaded_file):

    errors = []
    data = {}
    sheet_counts = {}

    try:
        # Read the workbook and get its sheet names
        excel_file = pd.ExcelFile(uploaded_file)
        available_sheets = excel_file.sheet_names

        # Check whether all required sheets are available
        for sheet_name, required_columns in REQUIRED_COLUMNS.items():

            if sheet_name not in available_sheets:
                errors.append(f"Missing required sheet: {sheet_name}")
                continue

            # Read the current sheet into a pandas DataFrame
            df = pd.read_excel(excel_file, sheet_name=sheet_name)

            # Identify missing required columns
            missing_columns = [
                column for column in required_columns
                if column not in df.columns
            ]

            if missing_columns:
                errors.append(
                    f"{sheet_name} is missing columns: {missing_columns}"
                )
                continue

            # Store valid sheet data and its record count
            data[sheet_name] = df
            sheet_counts[sheet_name] = len(df)

    except Exception as error:
        errors.append(f"Unable to read Excel workbook: {error}")

    return data, errors, sheet_counts
