
# Import the workbook validation function
from validation import validate_workbook

# Ask for the location of your existing Part 1 Excel workbook
file_path = input("Enter the full path of your Part 1 Excel workbook: ").strip().strip('"')

# Validate the workbook
data, errors, sheet_counts = validate_workbook(file_path)

# Display the validation results
print("\n========== EXCEL VALIDATION RESULTS ==========")

if errors:
    print("\nValidation errors:")
    for error in errors:
        print("-", error)
else:
    print("\nSuccess! All required sheets and columns are present.")

# Display the record count for each valid sheet
print("\nSheet record counts:")
for sheet, count in sheet_counts.items():
    print(f"{sheet}: {count} records")

print("\n==============================================")
