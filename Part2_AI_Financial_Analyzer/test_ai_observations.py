
# Import the workbook validation function
from validation import validate_workbook

# Import the financial KPI calculation function
from analysis import calculate_kpis

# Import the Python observation calculation function
from observations import generate_observations

# Import the AI explanation function
from ai_observations import generate_ai_observations


# Ask for the cleaned Excel workbook path
file_path = input(
    "Enter the full path of your Excel workbook: "
)

# Validate and load the Excel workbook
data, errors, sheet_counts = validate_workbook(file_path)

# Stop if workbook validation fails
if errors:

    print("\nWorkbook validation failed!")

    for error in errors:
        print(error)

else:

    # Calculate financial KPIs using Python
    kpis = calculate_kpis(data)

    # Generate the five measurable observations
    observations = generate_observations(data, kpis)

    # Display the Python-calculated observations
    print("\n========== PYTHON FINANCIAL OBSERVATIONS ==========")

    for name, value in observations.items():
        print(f"{name}: {value}")

    # Generate AI explanations using Ollama
    print("\n========== AI FINANCIAL EXPLANATIONS ==========")

    try:

        # Call the local AI model
        ai_report = generate_ai_observations(observations)

        # Display the AI-generated report
        print(ai_report)

        print("\nAI financial observation report generated successfully!")

    except Exception as e:

        # Display an error if AI generation fails
        print(f"\nUnable to generate AI explanations: {e}")
