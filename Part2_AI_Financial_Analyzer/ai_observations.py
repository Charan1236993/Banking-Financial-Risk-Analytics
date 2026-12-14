
# Import Ollama to communicate with the local AI model
import ollama


# Format numbers using the Indian numbering system
def format_indian_currency(value):

    # Convert the value into a float
    amount = float(value)

    # Separate the integer and decimal portions
    integer_part = int(abs(amount))
    decimal_part = f"{abs(amount):.2f}".split(".")[1]

    # Format the last three digits
    number = str(integer_part)
    last_three = number[-3:]
    remaining = number[:-3]

    # Add commas to the remaining digits in groups of two
    if remaining:
        formatted_remaining = ""

        while len(remaining) > 2:
            formatted_remaining = "," + remaining[-2:] + formatted_remaining
            remaining = remaining[:-2]

        formatted_remaining = remaining + formatted_remaining
        formatted_number = formatted_remaining + "," + last_three

    else:
        formatted_number = last_three

    # Add the negative sign when required
    sign = "-" if amount < 0 else ""

    # Return the formatted Indian currency value
    return f"{sign}₹{formatted_number}.{decimal_part}"


# Generate verified explanations for financial observations
def generate_ai_observations(observations):

    # Convert observation values into readable text
    observation_text = "\n".join(
        f"- {name}: {value}"
        for name, value in observations.items()
    )

    # Create a prompt for neutral AI explanation
    prompt = f"""
You are a neutral banking data analyst.

Explain these verified financial observations:

{observation_text}

IMPORTANT LIMITATIONS:

- The dataset is synthetic.
- No industry benchmarks are available.
- A limited comparison of available 2024 and 2025
  records is included in the overall report.
- The 2025 loan application dataset ends on
  27 September 2025 and represents a partial year.
- Do not describe the comparison as a complete
  full-year comparison.
- No verified reasons for loan rejection are available.
- No borrower financial distress assessments are available.
- Overdue loans do not automatically mean defaults.
- Outstanding balances do not prove financial distress.

STRICT RULES:

- Do not invent numerical figures.
- Do not invent causes or trends.
- Do not describe figures as good, bad, high, or low.
- Do not make claims about borrower financial conditions.
- Do not recommend changing lending approval criteria.
- Suggest only neutral data checks.
- Keep the explanation short and factual.
"""

    # Generate an optional explanation using the local Ollama model
    try:

        response = ollama.chat(
            model="llama3.2:3b",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            options={
                "temperature": 0
            }
        )

        # Store the AI-generated explanation for optional review
        ai_explanation = response["message"]["content"]

        # Explain that the AI draft is not part of the verified report
        ollama_status = (
            "Ollama generated an optional explanation draft. "
            "It is not included in the verified Python report."
        )

    except Exception:

        # Continue report generation even if Ollama is unavailable
        ai_explanation = None

        # Record the Ollama integration status
        ollama_status = (
            "Ollama explanation unavailable. "
            "Verified Python explanations were generated instead."
        )

    # Build verified explanations using Python
    verified_report = """
VERIFIED FINANCIAL OBSERVATION REPORT

1. Verified Observations

The following observations were calculated using Python
from the validated synthetic banking workbook.
"""

    # Explain each verified observation
    for name, value in observations.items():

        # Explain the loan approval rate
        if name == "Loan Approval Rate":

            verified_report += f"""

{name}: {value:.2f}%

This represents the percentage of total loan applications
that were approved.

Management Check:
Verify approved application counts against the loan
application records.

Additional Data Needed:
Historical application records and approval criteria
would be required for a more detailed trend analysis.
The available 2024–2025 comparison is limited because
the 2025 application data covers only part of the year.
"""

        # Explain pending loan applications
        elif name == "Pending Loan Applications":

            verified_report += f"""

{name}: {value:,}

This represents the number of applications recorded
with Pending status.

Management Check:
Review the current status of pending applications.

Additional Data Needed:
Application submission dates and processing timestamps
would be needed to calculate processing time.
"""

        # Explain rejected loan applications
        elif name == "Rejected Loan Applications":

            verified_report += f"""

{name}: {value:,}

This represents the number of applications recorded
with Rejected status.

Management Check:
Verify rejected application records.

Additional Data Needed:
Documented rejection reasons would be needed to
understand the reasons for rejection.
"""

        # Explain the overdue loan rate
        elif name == "Overdue Loan Rate":

            verified_report += f"""

{name}: {value:.2f}%

This represents overdue loans as a percentage of
the total loan applications in this workbook.

Management Check:
Verify due dates, payment dates, and overdue records.

Additional Data Needed:
Repayment timelines and documented payment information
would be required for further analysis.

Note:
An overdue indicator alone does not establish loan default.
"""

        # Explain the outstanding repayment amount
        elif name == "Outstanding Repayment Amount":

            # Format the amount using Indian currency grouping
            formatted_amount = format_indian_currency(value)

            verified_report += f"""

{name}: {formatted_amount}

This represents the total outstanding repayment amount
calculated from the validated banking workbook.

Management Check:
Reconcile outstanding balances with repayment records.

Additional Data Needed:
Detailed repayment schedules and payment histories
would be required for further analysis.

Note:
An outstanding balance alone does not establish
borrower financial distress.
"""

    # Add management checks and data limitations
    verified_report += f"""

2. Suggested Management Checks

- Verify the underlying loan application records.
- Review pending and rejected application statuses.
- Reconcile repayment and outstanding balance records.
- Verify overdue calculations using due dates and payment dates.
- Investigate data-quality exceptions.

3. Data Limitations

- The workbook contains synthetic banking data.
- No industry benchmarks are available.
- A limited 2024–2025 period comparison is available.
- The 2025 loan application data ends on 27 September 2025.
- The 2025 loan application comparison therefore represents
  a partial year, not a complete annual comparison.
- No verified fraud investigation records are available.
- No borrower financial distress assessments are available.

4. Human Review

These observations are descriptive analytical results.
They do not independently establish loan default, fraud,
borrower financial distress, or lending performance.

Management should verify the underlying records before
making financial or operational decisions.

5. AI Integration Status

{ollama_status}

Python calculations and predefined explanations remain
the source of truth for the final report.
"""

    # Return the verified Python-generated observation report
    return verified_report
