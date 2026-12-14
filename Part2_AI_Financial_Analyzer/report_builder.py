# Import libraries required to create and format Word documents
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from datetime import date


# Format currency using the Indian numbering system
def format_indian_currency(value):

    # Convert the value into a floating-point number
    amount = float(value)

    # Separate integer and decimal portions
    integer_part = str(int(abs(amount)))
    decimal_part = f"{abs(amount):.2f}".split(".")[1]

    # Apply Indian comma grouping
    if len(integer_part) > 3:

        last_three = integer_part[-3:]
        remaining = integer_part[:-3]
        groups = []

        while len(remaining) > 2:
            groups.insert(0, remaining[-2:])
            remaining = remaining[:-2]

        if remaining:
            groups.insert(0, remaining)

        formatted_integer = ",".join(groups) + "," + last_three

    else:
        formatted_integer = integer_part

    # Add negative sign when required
    sign = "-" if amount < 0 else ""

    # Return formatted Indian currency
    return f"{sign}₹{formatted_integer}.{decimal_part}"


# Format values displayed in financial tables
def format_value(value, column_name=""):

    # Normalize the column name for consistent checking
    normalized_column = str(column_name).strip().lower()

    # Display year values without comma separators
    if normalized_column == "year":

        try:
            return str(int(float(value)))

        except (ValueError, TypeError):
            return str(value)

    # Identify monetary columns
    monetary_keywords = [
        "Amount",
        "Outstanding",
        "Repayments",
        "Revenue",
        "EMI"
    ]

    # Format monetary values using Indian currency grouping
    if any(
        keyword.lower() in normalized_column
        for keyword in monetary_keywords
    ):

        try:
            return format_indian_currency(value)

        except (ValueError, TypeError):
            return str(value)

    # Format percentage columns
    if "rate" in normalized_column:

        try:
            return f"{float(value):.2f}%"

        except (ValueError, TypeError):
            return str(value)

    # Format whole numbers and decimal numbers
    try:

        numeric_value = float(value)

        # Display whole numbers without decimal places
        if numeric_value.is_integer():
            return f"{int(numeric_value):,}"

        # Display other numeric values with two decimal places
        return f"{numeric_value:,.2f}"

    except (ValueError, TypeError):

        # Keep text values unchanged
        return str(value)


# Apply background shading to a Word table cell
def shade_cell(cell, fill):

    shading = OxmlElement("w:shd")
    shading.set(qn("w:fill"), fill)
    cell._tc.get_or_add_tcPr().append(shading)


# Format a Word table header
def format_table_header(row):

    for cell in row.cells:

        shade_cell(cell, "1F4E78")

        cell.vertical_alignment = (
            WD_CELL_VERTICAL_ALIGNMENT.CENTER
        )

        for paragraph in cell.paragraphs:

            paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

            for run in paragraph.runs:

                run.bold = True
                run.font.color.rgb = RGBColor(255, 255, 255)
                run.font.size = Pt(9)


# Format the body of a Word table
def format_table_body(table):

    for row in table.rows[1:]:

        for cell in row.cells:

            cell.vertical_alignment = (
                WD_CELL_VERTICAL_ALIGNMENT.CENTER
            )

            for paragraph in cell.paragraphs:

                for run in paragraph.runs:
                    run.font.size = Pt(8)


# Add a formatted heading to the report
def add_heading(document, text, level=1):

    heading = document.add_heading(text, level=level)

    for run in heading.runs:

        run.font.color.rgb = RGBColor(31, 78, 121)
        run.font.bold = True

    return heading


# Add a DataFrame as a formatted Word table
def add_dataframe_table(document, dataframe):

    # Check whether data is available
    if dataframe is None or dataframe.empty:

        document.add_paragraph("No data available.")
        return

    # Create the table
    table = document.add_table(
        rows=1,
        cols=len(dataframe.columns)
    )

    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER

    # Add column headings
    for index, column in enumerate(dataframe.columns):
        table.rows[0].cells[index].text = str(column)

    format_table_header(table.rows[0])

    # Insert DataFrame records
    for _, row in dataframe.iterrows():

        cells = table.add_row().cells

        for index, value in enumerate(row):

            column_name = dataframe.columns[index]

            cells[index].text = format_value(
                value,
                column_name
            )

    format_table_body(table)


# Add page numbers to the Word document footer
def add_page_numbers(document):

    footer = document.sections[0].footer
    paragraph = footer.paragraphs[0]

    paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    run = paragraph.add_run("Page ")

    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")

    run._r.addnext(field)


# Add the period comparison section to the Word report
def add_period_comparison_section(
    document,
    loan_comparison,
    repayment_comparison
):

    # Add the Q25 section heading
    add_heading(
        document,
        "8. Period Comparison Analysis (2024 vs 2025)"
    )

    document.add_paragraph(
        "This section compares loan application performance "
        "and repayment collections between calendar years 2024 "
        "and 2025 using the actual dates in the validated workbook."
    )

    # Display loan application comparison
    add_heading(
        document,
        "8.1 Loan Application Comparison",
        level=2
    )

    add_dataframe_table(
        document,
        loan_comparison
    )

    # Display repayment comparison
    add_heading(
        document,
        "8.2 Repayment Comparison",
        level=2
    )

    add_dataframe_table(
        document,
        repayment_comparison
    )

    # Generate comparison observations
    add_heading(
        document,
        "8.3 Period Comparison Observations",
        level=2
    )

    if (
        loan_comparison is not None
        and not loan_comparison.empty
        and repayment_comparison is not None
        and not repayment_comparison.empty
        and len(loan_comparison) >= 2
        and len(repayment_comparison) >= 2
    ):

        year_2024 = loan_comparison.iloc[0]
        year_2025 = loan_comparison.iloc[1]

        repayment_2024 = repayment_comparison.iloc[0]
        repayment_2025 = repayment_comparison.iloc[1]

        # Calculate approval rate difference
        approval_change = (
            year_2025["Approval Rate (%)"]
            - year_2024["Approval Rate (%)"]
        )

        # Calculate application count difference as a whole number
        application_change = int(
            year_2025["Total Applications"]
            - year_2024["Total Applications"]
        )

        # Calculate repayment amount difference
        repayment_change = (
            repayment_2025["Repayments Received"]
            - repayment_2024["Repayments Received"]
        )

        # Add approval rate observation with partial-year warning
        document.add_paragraph(
            f"Approval Rate Change: {approval_change:+.2f} "
            "percentage points (2025 compared with 2024; "
            "partial-year comparison).",
            style="List Bullet"
        )

        # Add application count observation
        document.add_paragraph(
            f"Application Count Change: {application_change:+,}",
            style="List Bullet"
        )

        # Add repayment amount observation
        document.add_paragraph(
            "Repayment Amount Change: "
            f"{format_indian_currency(repayment_change)}",
            style="List Bullet"
        )

    else:

        document.add_paragraph(
            "Comparison observations could not be calculated "
            "because the required period comparison data "
            "was unavailable or incomplete."
        )

    # Explain the partial-year limitation
    add_heading(
        document,
        "8.4 Period Comparison Data Limitation",
        level=2
    )

    document.add_paragraph(
        "The loan application dataset ends on 27 September 2025. "
        "Therefore, the 2025 loan application figures represent "
        "a partial year and should not be interpreted as a full-year "
        "comparison with 2024."
    )

    document.add_paragraph(
        "Repayment records are grouped using their actual "
        "Payment_Date. Only repayment records marked "
        "Include_In_Analysis = Yes are included in the comparison."
    )

    document.add_paragraph(
        "The observed differences describe changes between "
        "the selected calendar years. They do not independently "
        "establish the reasons behind those changes."
    )


# Generate the complete banking management report
def generate_management_report(
    kpis,
    branch_data,
    loan_category_data,
    observations,
    executive_summary="",
    observation_report="",
    output_path="Banking_Financial_Management_Report.docx",
    loan_comparison=None,
    repayment_comparison=None
):

    # Create a new Word document
    document = Document()

    # Configure document margins
    section = document.sections[0]

    section.top_margin = Inches(0.65)
    section.bottom_margin = Inches(0.65)
    section.left_margin = Inches(0.65)
    section.right_margin = Inches(0.65)

    # Configure default document font
    normal_style = document.styles["Normal"]

    normal_style.font.name = "Arial"
    normal_style.font.size = Pt(9)
    normal_style.font.color.rgb = RGBColor(50, 50, 50)

    # Create report title
    title = document.add_heading(
        "BANKING & FINANCIAL RISK ANALYTICS",
        level=0
    )

    title.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for run in title.runs:

        run.font.color.rgb = RGBColor(31, 78, 121)
        run.font.size = Pt(20)
        run.bold = True

    # Add report subtitle
    subtitle = document.add_paragraph(
        "Financial Analysis & Management Report"
    )

    subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

    for run in subtitle.runs:

        run.font.size = Pt(13)
        run.bold = True

    # Add report date
    date_paragraph = document.add_paragraph()

    date_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER

    date_run = date_paragraph.add_run(
        f"Report Date: {date.today().strftime('%d-%m-%Y')}"
    )

    date_run.bold = True

    # Add report introduction
    document.add_paragraph(
        "This report presents financial analysis based on the "
        "validated banking Excel workbook. Python calculations "
        "provide the source of truth for all reported figures."
    )

    # Section 1: Financial performance overview
    add_heading(
        document,
        "1. Financial Performance Overview"
    )

    kpi_table = document.add_table(rows=1, cols=2)

    kpi_table.style = "Table Grid"
    kpi_table.alignment = WD_TABLE_ALIGNMENT.CENTER

    kpi_table.rows[0].cells[0].text = "Financial Metric"
    kpi_table.rows[0].cells[1].text = "Value"

    format_table_header(kpi_table.rows[0])

    for name, value in kpis.items():

        cells = kpi_table.add_row().cells
        cells[0].text = str(name)

        if "Amount" in name or "Repayments" in name:

            cells[1].text = format_indian_currency(value)

        else:

            cells[1].text = format_value(value)

    format_table_body(kpi_table)

    # Section 2: Branch-wise financial analysis
    add_heading(
        document,
        "2. Branch-Wise Financial Analysis"
    )

    add_dataframe_table(document, branch_data)

    # Section 3: Loan category analysis
    add_heading(
        document,
        "3. Loan Category Analysis"
    )

    add_dataframe_table(document, loan_category_data)

    # Section 4: Measurable financial observations
    add_heading(
        document,
        "4. Measurable Financial Observations"
    )

    for name, value in observations.items():

        if "Amount" in name:

            formatted_value = format_indian_currency(value)

        elif "Rate" in name:

            formatted_value = f"{float(value):.2f}%"

        else:

            formatted_value = format_value(value)

        paragraph = document.add_paragraph(
            style="List Bullet"
        )

        paragraph.add_run(
            f"{name}: {formatted_value}"
        )

    # Section 5: Verified financial executive summary
    add_heading(
        document,
        "5. Verified Financial Executive Summary"
    )

    if executive_summary:

        document.add_paragraph(executive_summary)

    else:

        document.add_paragraph(
            "Financial executive summary has not been generated."
        )

    # Section 6: Financial observation explanations
    add_heading(
        document,
        "6. Financial Observation Explanations and Management Checks"
    )

    if observation_report:

        document.add_paragraph(observation_report)

    else:

        document.add_paragraph(
            "Financial observation explanations have not been generated."
        )

    # Section 7: Data limitations and human review
    add_heading(
        document,
        "7. Data Limitations and Human Review"
    )

    document.add_paragraph(
        "This analysis uses a synthetic banking dataset. "
        "Python calculations are the source of truth for "
        "the reported financial figures."
    )

    document.add_paragraph(
        "The observation explanations are generated using "
        "predefined Python logic. Ollama is integrated for "
        "optional AI explanation generation, but its unverified "
        "response is not included in the final report."
    )

    document.add_paragraph(
        "The report includes a limited comparison of available "
        "2024 and 2025 records. The 2025 loan application data "
        "covers only part of the year, so it should not be treated "
        "as a complete annual comparison."
    )

    document.add_paragraph(
        "Risk indicators and overdue records do not independently "
        "prove fraud, default, or borrower financial distress. "
        "This report must not be used for automated loan approval "
        "or rejection decisions."
    )

    document.add_paragraph(
        "Management should verify the underlying records and "
        "perform human review before taking financial or "
        "operational decisions."
    )

    # Section 8: Period comparison analysis
    add_period_comparison_section(
        document,
        loan_comparison,
        repayment_comparison
    )

    # Add page numbers
    add_page_numbers(document)

    # Save the completed Word document
    document.save(output_path)

    # Return the generated report path
    return output_path