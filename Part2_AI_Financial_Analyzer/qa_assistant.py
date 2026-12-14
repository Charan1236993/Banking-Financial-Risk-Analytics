
# Answer manager questions using verified Python financial data
def answer_manager_question(question, kpis, branch_data, data):

    # Convert the manager's question to lowercase
    user_question = question.lower().strip()

    # Answer customer count questions
    if "how many customers" in user_question:

        return (
            f"The total number of customers is "
            f"{kpis['Total Customers']:,}."
        )

    # Answer approved loan questions
    elif "how many loans were approved" in user_question:

        return (
            f"The total number of approved loans is "
            f"{kpis['Approved Loans']:,}."
        )

    # Answer loan approval rate questions
    elif "approval rate" in user_question:

        return (
            f"The overall loan approval rate is "
            f"{kpis['Approval Rate']:.2f}%."
        )

    # Identify the branch with the highest outstanding amount
    elif "highest outstanding" in user_question:

        # Find the branch with the maximum outstanding amount
        highest_branch = branch_data.loc[
            branch_data["Outstanding_Amount"].idxmax()
        ]

        # Return the branch ID, branch name, and outstanding amount
        return (
            f"Branch {highest_branch['Branch_ID']} "
            f"({highest_branch['Branch_Name']}) has the highest "
            f"outstanding amount of "
            f"₹{highest_branch['Outstanding_Amount']:,.2f}."
        )

    # Answer general outstanding amount questions
    elif "outstanding amount" in user_question:

        return (
            f"The total outstanding amount is "
            f"₹{kpis['Outstanding Amount']:,.2f}."
        )

    # Answer overdue loan questions
    elif "how many loans are overdue" in user_question:

        return (
            f"The total number of overdue loans is "
            f"{kpis['Overdue Loans']:,}."
        )

    # Calculate and answer average customer age questions
    elif "average age" in user_question:

        # Calculate the average age using the customer data
        average_age = data["Customer_Details"]["Age"].mean()

        return (
            f"The average customer age is "
            f"{average_age:.2f} years."
        )

    # Reject fraud questions because verified fraud data is unavailable
    elif "fraud rate" in user_question or "fraud" in user_question:

        return (
            "Insufficient data: The workbook does not contain "
            "verified fraud investigation records. "
            "A fraud rate cannot be calculated."
        )

    # Reject questions that are not supported by the workbook
    else:

        return (
            "Insufficient data: This question is not currently "
            "supported by the available financial analysis."
        )
