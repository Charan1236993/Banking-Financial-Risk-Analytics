
# Import the workbook validation function
from validation import validate_workbook

# Import the financial KPI calculation function
from analysis import calculate_kpis, branch_summary

# Import the manager Q&A assistant
from qa_assistant import answer_manager_question


# Ask the user to provide the Excel workbook path
workbook_path = input("Enter the full path of your Excel workbook: ")

# Validate and load the Excel workbook
data, errors, sheet_counts = validate_workbook(workbook_path)

# Stop execution if workbook validation fails
if errors:

    print("\nWorkbook validation failed!")

    for error in errors:
        print(error)

else:

    print("\nWorkbook validation successful!")

    # Calculate financial KPIs using Python
    kpis = calculate_kpis(data)

    # Calculate branch-wise financial analysis
    branch_data = branch_summary(data)

    # Define manager questions for testing
    test_questions = [
        "How many customers are there?",
        "How many loans were approved?",
        "What is the total outstanding amount?",
        "How many loans are overdue?",
        "Which branch has the highest outstanding amount?",
        "What is the average age of customers?",
        "What is the bank's fraud rate?"
    ]

    # Process each manager question
    for question in test_questions:

        print("\n" + "=" * 60)

        print("Manager Question:", question)

        # Generate the answer using Python and Ollama
        answer = answer_manager_question(
            question,
            kpis,
            branch_data,
            data
        )

        # Display the answer
        print("\nAssistant Answer:")
        print(answer)

    print("\n" + "=" * 60)

    print("Manager Q&A testing completed!")
