
# Import the workbook validation function
from validation import validate_workbook

# Import the financial KPI calculation function
from analysis import calculate_kpis

# Import the observation calculation function
from observations import generate_observations


# Ask for the cleaned Excel workbook path
file_path = input(
    "Enter the full path of your Excel workbook: "
)

# Validate and load the Excel workbook
data, errors, sheet_counts = validate_workbook(file_path)

# Stop execution if workbook validation fails
if errors:

    print("\nWorkbook validation failed!")

    for error in errors:
        print(error)

else:

    # Calculate the financial KPIs
    kpis = calculate_kpis(data)

    # Generate the five financial observations
    observations = generate_observations(data, kpis)

    # Display the calculated observations
    print("\n========== FINANCIAL OBSERVATIONS ==========")

    for observation, value in observations.items():

        print(f"{observation}: {value}")

    print("\nFinancial observations generated successfully!")
