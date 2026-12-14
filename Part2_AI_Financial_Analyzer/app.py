
# Import Streamlit to build the interactive banking dashboard
import streamlit as st

# Import Plotly Express to create interactive charts
import plotly.express as px

# Import Excel file validation
from validation import validate_workbook

# Import financial analysis functions
from analysis import (
    calculate_kpis,
    branch_summary,
    loan_category_summary
)

# Import hypothetical financial scenario calculations
from what_if_analysis import perform_what_if_analysis

# Import financial period comparison functions
from period_comparison import compare_financial_periods

# Import the Word management report generator
from report_builder import generate_management_report

# Import verified financial executive summary
from ai_report import generate_executive_summary

# Import natural-language manager Q&A
from qa_assistant import answer_manager_question

# Import Python financial observations
from observations import generate_observations

# Import AI financial observation explanations
from ai_observations import generate_ai_observations

# Import anomaly detection and AI explanations
from anomaly_detection import detect_anomalies
from ai_anomaly_explainer import generate_anomaly_explanations


# Configure the browser page
st.set_page_config(
    page_title="Banking & Financial Risk Analytics",
    page_icon="🏦",
    layout="wide"
)


# Display the dashboard heading
st.title("🏦 Banking & Financial Risk Analytics")

# Display the project description
st.subheader("AI-Powered Financial Analysis & Report Generator")

# Explain the purpose of the dashboard
st.write(
    "Upload your cleaned Part 1 Excel workbook to validate "
    "the data and perform financial risk analysis."
)

st.divider()


# Create an Excel workbook uploader
uploaded_file = st.file_uploader(
    "Upload your Banking Risk Analysis Excel Workbook",
    type=["xlsx"]
)


# Process the uploaded workbook
if uploaded_file is not None:

    # Validate the uploaded workbook
    st.subheader("Excel Workbook Validation")

    with st.spinner("Validating your Excel workbook..."):
        data, errors, sheet_counts = validate_workbook(uploaded_file)

    # Display validation errors
    if errors:

        st.error("Workbook validation failed.")

        for error in errors:
            st.write(f"❌ {error}")

    # Continue if validation is successful
    else:

        st.success("Workbook validation successful!")

        # Display workbook record counts
        st.subheader("Workbook Record Counts")

        columns = st.columns(len(sheet_counts))

        for column, (sheet, count) in zip(columns, sheet_counts.items()):
            column.metric(sheet, f"{count:,}")

        st.divider()

        # Calculate financial KPIs
        st.header("Financial Performance Overview")

        with st.spinner("Calculating financial KPIs..."):
            kpis = calculate_kpis(data)

        # Display financial KPI cards
        kpi_columns = st.columns(4)

        kpi_columns[0].metric(
            "Total Customers",
            f"{kpis['Total Customers']:,}"
        )

        kpi_columns[1].metric(
            "Total Loan Applications",
            f"{kpis['Total Loan Applications']:,}"
        )

        kpi_columns[2].metric(
            "Approved Loans",
            f"{kpis['Approved Loans']:,}"
        )

        kpi_columns[3].metric(
            "Overdue Loans",
            f"{kpis['Overdue Loans']:,}"
        )

        # Display financial amounts
        st.subheader("Financial Summary")

        amount_columns = st.columns(3)

        amount_columns[0].metric(
            "Total Application Amount",
            f"₹{kpis['Total Application Amount']:,.2f}"
        )

        amount_columns[1].metric(
            "Approved Loan Amount",
            f"₹{kpis['Approved Loan Amount']:,.2f}"
        )

        amount_columns[2].metric(
            "Repayments Received",
            f"₹{kpis['Repayments Received']:,.2f}"
        )

        # Display outstanding repayment information
        balance_columns = st.columns(2)

        balance_columns[0].metric(
            "Outstanding Amount",
            f"₹{kpis['Outstanding Amount']:,.2f}"
        )

        balance_columns[1].metric(
            "Loans with Outstanding Repayment Balance",
            f"{kpis['Loans with Outstanding Repayment Balance']:,}"
        )

        st.divider()

        # Generate branch-wise financial analysis
        st.header("Branch-Wise Financial Analysis")

        branch_data = branch_summary(data)

        st.dataframe(
            branch_data,
            width="stretch",
            hide_index=True
        )

        st.divider()

        # Generate loan-category financial analysis
        st.header("Loan Category Analysis")

        category_data = loan_category_summary(data)

        st.dataframe(
            category_data,
            width="stretch",
            hide_index=True
        )

        st.divider()

        # Prepare loan application status distribution
        st.header("Loan Application Status Distribution")

        status_data = (
            data["Loan_Applications"]["Loan_Status"]
            .value_counts(dropna=False)
            .rename_axis("Loan Status")
            .reset_index(name="Number of Applications")
        )

        # Create the loan status pie chart
        status_chart = px.pie(
            status_data,
            names="Loan Status",
            values="Number of Applications",
            title="Approved vs Pending vs Rejected Applications",
            hole=0.4
        )

        st.plotly_chart(
            status_chart,
            width="stretch"
        )

        st.divider()

        # Display loan category distribution
        st.header("Loan Category Distribution")

        category_chart = px.bar(
            category_data,
            x="Loan_Type",
            y="Total_Loans",
            title="Number of Loans by Category",
            labels={
                "Loan_Type": "Loan Category",
                "Total_Loans": "Number of Loans"
            },
            text="Total_Loans"
        )

        st.plotly_chart(
            category_chart,
            width="stretch"
        )

        st.divider()

        # Display outstanding amounts across branches
        st.header("Outstanding Amount by Branch")

        branch_chart = px.bar(
            branch_data,
            x="Branch_ID",
            y="Outstanding_Amount",
            title="Outstanding Loan Amount Across Branches",
            labels={
                "Branch_ID": "Branch",
                "Outstanding_Amount": "Outstanding Amount (₹)"
            }
        )

        st.plotly_chart(
            branch_chart,
            width="stretch"
        )

        st.divider()

        # Display overdue loans by category
        st.header("Overdue Loans by Loan Category")

        overdue_chart = px.bar(
            category_data,
            x="Loan_Type",
            y="Overdue_Loans",
            title="Overdue Loans Across Loan Categories",
            labels={
                "Loan_Type": "Loan Category",
                "Overdue_Loans": "Number of Overdue Loans"
            },
            text="Overdue_Loans"
        )

        st.plotly_chart(
            overdue_chart,
            width="stretch"
        )

        st.divider()

        # Display the financial executive summary section
        st.header("AI-Powered Financial Executive Summary")

        st.write(
            "Generate a verified management summary using "
            "Python-calculated financial figures and the "
            "local Ollama model."
        )

        # Generate the summary when the user clicks the button
        if st.button(
            "Generate AI Executive Summary",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Generating the financial executive summary..."
                ):

                    ai_summary = generate_executive_summary(
                        kpis,
                        data
                    )

                st.subheader("Generated Executive Summary")

                st.markdown(ai_summary)

                st.info(
                    "Financial figures are calculated by Python. "
                    "Management should verify the underlying "
                    "records before taking any action."
                )

            except Exception as e:

                st.error(
                    f"Unable to generate executive summary: {e}"
                )

        st.divider()

        # Display measurable financial observations
        st.header("Measurable Financial Observations")

        st.write(
            "Python calculates five measurable financial observations "
            "from the validated banking workbook."
        )

        observations = generate_observations(data, kpis)

        # Display the calculated observations
        observation_columns = st.columns(3)

        for index, (name, value) in enumerate(observations.items()):

            if "Rate" in name:

                display_value = f"{value:.2f}%"

            elif "Amount" in name:

                display_value = f"₹{value:,.2f}"

            else:

                display_value = f"{value:,}"

            observation_columns[index % 3].metric(
                name,
                display_value
            )

        st.divider()

        # Display AI observation explanations
        st.header("AI Explanations and Management Recommendations")

        st.write(
            "Ollama explains the Python-calculated observations "
            "and provides suggestions for further investigation."
        )

        if st.button("Generate AI Observation Explanations"):

            try:

                with st.spinner(
                    "AI is preparing financial explanations..."
                ):

                    observation_report = generate_ai_observations(
                        observations
                    )

                st.subheader("AI Financial Observation Report")

                st.markdown(observation_report)

                st.warning(
                    "Human Review Required: Verify AI explanations "
                    "against the underlying financial records "
                    "before taking action."
                )

            except Exception as e:

                st.error(
                    f"Unable to generate AI observations: {e}"
                )

        st.divider()

        # Display natural-language manager Q&A
        st.header("Natural Language Manager Q&A")

        st.write(
            "Ask questions about customers, loans, outstanding "
            "amounts, overdue loans, branches, and customer age."
        )

        manager_question = st.text_input(
            "Enter your financial question",
            placeholder="Example: Which branch has the highest outstanding amount?"
        )

        # Process the manager question
        if st.button("Ask Financial Assistant"):

            if manager_question.strip():

                try:

                    manager_answer = answer_manager_question(
                        manager_question,
                        kpis,
                        branch_data,
                        data
                    )

                    st.subheader("Financial Assistant Answer")

                    st.success(manager_answer)

                except Exception as e:

                    st.error(
                        f"Unable to process your question: {e}"
                    )

            else:

                st.warning(
                    "Please enter a question before submitting."
                )

        # Display supported example questions
        with st.expander("View supported example questions"):

            st.write(
                """
                1. How many customers are there?
                2. How many loans were approved?
                3. What is the total outstanding amount?
                4. How many loans are overdue?
                5. Which branch has the highest outstanding amount?
                6. What is the average age of customers?
                7. What is the bank's fraud rate?
                """
            )

        st.divider()

        # Display banking anomaly detection
        st.header("Banking Anomaly Detection")

        st.write(
            "Identify unusual loan amounts, long overdue loans, "
            "unknown loan categories, invalid amounts, and "
            "repayments linked to non-approved loan applications."
        )

        with st.spinner("Checking banking records for anomalies..."):
            anomaly_results = detect_anomalies(data)

        # Display the total number of anomaly records
        st.metric(
            "Total Anomaly Records",
            f"{len(anomaly_results):,}"
        )

        if anomaly_results.empty:

            st.success("No anomalies detected in the workbook.")

        else:

            # Display anomaly counts by category
            st.subheader("Anomaly Summary")

            anomaly_summary = (
                anomaly_results["Anomaly_Type"]
                .value_counts()
                .reset_index()
            )

            anomaly_summary.columns = [
                "Anomaly Type",
                "Record Count"
            ]

            st.dataframe(
                anomaly_summary,
                width="stretch",
                hide_index=True
            )

            # Display anomaly severity distribution
            st.subheader("Anomaly Severity Summary")

            severity_summary = (
                anomaly_results["Severity"]
                .value_counts()
                .reset_index()
            )

            severity_summary.columns = [
                "Severity",
                "Record Count"
            ]

            st.dataframe(
                severity_summary,
                width="stretch",
                hide_index=True
            )

            # Display detailed anomaly records
            st.subheader("Detailed Anomaly Records")

            st.dataframe(
                anomaly_results,
                width="stretch",
                hide_index=True
            )

        st.warning(
            "Anomaly flags are indicators for investigation, "
            "not proof of fraud, default, or misconduct. "
            "The detected records require human verification."
        )

        # Display AI-assisted anomaly explanations
        st.subheader("AI-Assisted Anomaly Explanations")

        st.write(
            "Generate management explanations and recommendations "
            "from the detected anomaly counts."
        )

        if st.button("Generate AI Anomaly Explanations"):

            try:

                with st.spinner(
                    "Preparing anomaly explanations..."
                ):

                    anomaly_explanation_report = (
                        generate_anomaly_explanations(
                            anomaly_results
                        )
                    )

                st.markdown(anomaly_explanation_report)

                st.info(
                    "Python-generated anomaly counts and explanations "
                    "are the verified source of truth. "
                    "Review all flagged records before taking action."
                )

            except Exception as e:

                st.error(
                    f"Unable to generate anomaly explanations: {e}"
                )

        st.divider()

        # Display interactive What-If Financial Scenario Analysis
        st.header("What-If Financial Scenario Analysis")

        st.write(
            "Adjust hypothetical financial assumptions to understand "
            "how changes could affect the banking portfolio."
        )

        approval_increase = st.slider(
            "Loan Approval Rate Increase (percentage points)",
            min_value=0,
            max_value=20,
            value=5,
            step=1
        )

        repayment_increase = st.slider(
            "Repayments Received Increase (%)",
            min_value=0,
            max_value=50,
            value=10,
            step=1
        )

        overdue_reduction = st.slider(
            "Overdue Loans Reduction (%)",
            min_value=0,
            max_value=50,
            value=5,
            step=1
        )

        # Calculate hypothetical financial scenarios
        what_if_results = perform_what_if_analysis(
            kpis,
            approval_increase=approval_increase,
            repayment_increase=repayment_increase,
            overdue_reduction=overdue_reduction
        )

        # Display the loan approval scenario
        st.subheader("1. Loan Approval Scenario")

        approval_results = what_if_results[
            "Loan Approval Scenario"
        ]

        approval_columns = st.columns(3)

        approval_columns[0].metric(
            "Original Approval Rate",
            f"{approval_results['Original Approval Rate (%)']:.2f}%"
        )

        approval_columns[1].metric(
            "Projected Approval Rate",
            f"{approval_results['Projected Approval Rate (%)']:.2f}%",
            delta=f"+{approval_increase} percentage points"
            if approval_increase > 0 else "No change"
        )

        approval_columns[2].metric(
            "Additional Approved Loans",
            f"{approval_results['Additional Approved Loans']:,}"
        )

        st.divider()

        # Display the repayment scenario
        st.subheader("2. Repayment Scenario")

        repayment_results = what_if_results[
            "Repayment Scenario"
        ]

        repayment_columns = st.columns(3)

        repayment_columns[0].metric(
            "Original Repayments",
            f"₹{repayment_results['Original Repayments Received']:,.2f}"
        )

        repayment_columns[1].metric(
            "Projected Repayments",
            f"₹{repayment_results['Projected Repayments Received']:,.2f}",
            delta=f"+{repayment_increase}%"
            if repayment_increase > 0 else "No change"
        )

        repayment_columns[2].metric(
            "Additional Repayments",
            f"₹{repayment_results['Additional Repayments']:,.2f}"
        )

        st.divider()

        # Display the overdue reduction scenario
        st.subheader("3. Overdue Loan Reduction Scenario")

        overdue_results = what_if_results[
            "Overdue Reduction Scenario"
        ]

        overdue_columns = st.columns(3)

        overdue_columns[0].metric(
            "Original Overdue Loans",
            f"{overdue_results['Original Overdue Loans']:,}"
        )

        overdue_columns[1].metric(
            "Projected Overdue Loans",
            f"{overdue_results['Projected Overdue Loans']:,}",
            delta=f"-{overdue_reduction}%"
            if overdue_reduction > 0 else "No change",
            delta_color="normal"
        )

        overdue_columns[2].metric(
            "Reduced Overdue Loans",
            f"{overdue_results['Reduced Overdue Loans']:,}"
        )

        st.warning(
            "These figures are hypothetical scenarios, not forecasts "
            "or guaranteed results. Changes in approval rates must "
            "consider credit quality, affordability, and banking policy. "
            "Projected repayment increases are assumptions, not guaranteed "
            "cash collections."
        )

        st.divider()

        # ==========================================================
        # Q25: FINANCIAL PERIOD COMPARISON ANALYSIS
        # ==========================================================

        st.header("Period Comparison Analysis")

        st.write(
            "Compare loan applications, approvals, approval rates, "
            "loan amounts, and repayments between 2024 and 2025."
        )

        # Calculate the period comparison using the Python module
        with st.spinner("Comparing financial performance across periods..."):

            loan_comparison, repayment_comparison = (
                compare_financial_periods(
                    data,
                    year_one=2024,
                    year_two=2025
                )
            )

        # Display loan application comparison
        st.subheader("1. Loan Application Comparison")

        st.dataframe(
            loan_comparison,
            width="stretch",
            hide_index=True
        )

        # Display approval rate comparison chart
        approval_chart = px.bar(
            loan_comparison,
            x="Year",
            y="Approval Rate (%)",
            title="Loan Approval Rate: 2024 vs 2025",
            text="Approval Rate (%)",
            labels={
                "Year": "Financial Year",
                "Approval Rate (%)": "Approval Rate (%)"
            }
        )

        st.plotly_chart(
            approval_chart,
            width="stretch"
        )

        # Display loan application volume comparison chart
        application_chart = px.bar(
            loan_comparison,
            x="Year",
            y="Total Applications",
            title="Loan Applications: 2024 vs 2025",
            text="Total Applications",
            labels={
                "Year": "Financial Year",
                "Total Applications": "Number of Applications"
            }
        )

        st.plotly_chart(
            application_chart,
            width="stretch"
        )

        # Display loan amount comparison chart
        loan_amount_chart_data = loan_comparison.melt(
            id_vars=["Year"],
            value_vars=[
                "Total Application Amount",
                "Approved Loan Amount"
            ],
            var_name="Loan Amount Type",
            value_name="Amount"
        )

        loan_amount_chart = px.bar(
            loan_amount_chart_data,
            x="Year",
            y="Amount",
            color="Loan Amount Type",
            barmode="group",
            title="Loan Amount Comparison: 2024 vs 2025",
            labels={
                "Year": "Financial Year",
                "Amount": "Loan Amount (₹)",
                "Loan Amount Type": "Amount Category"
            }
        )

        st.plotly_chart(
            loan_amount_chart,
            width="stretch"
        )

        st.divider()

        # Display repayment comparison
        st.subheader("2. Repayment Comparison")

        st.dataframe(
            repayment_comparison,
            width="stretch",
            hide_index=True
        )

        # Display repayment amount comparison chart
        repayment_chart = px.bar(
            repayment_comparison,
            x="Year",
            y="Repayments Received",
            title="Repayments Received: 2024 vs 2025",
            text="Repayments Received",
            labels={
                "Year": "Financial Year",
                "Repayments Received": "Repayments Received (₹)"
            }
        )

        st.plotly_chart(
            repayment_chart,
            width="stretch"
        )

        # Display repayment record comparison chart
        repayment_count_chart = px.bar(
            repayment_comparison,
            x="Year",
            y="Repayment Records",
            title="Repayment Records: 2024 vs 2025",
            text="Repayment Records",
            labels={
                "Year": "Financial Year",
                "Repayment Records": "Number of Repayment Records"
            }
        )

        st.plotly_chart(
            repayment_count_chart,
            width="stretch"
        )

        # Explain the partial-year application data limitation
        st.warning(
            "Period Comparison Limitation: The loan application "
            "dataset ends on 27 September 2025. Therefore, 2025 "
            "loan application figures represent a partial year and "
            "should not be directly interpreted as a full-year "
            "comparison with 2024. Repayments are grouped by their "
            "actual Payment_Date and include only records marked "
            "Include_In_Analysis = Yes."
        )

        # Display period comparison observations
        st.subheader("3. Period Comparison Observations")

        # Extract the comparison values
        year_2024 = loan_comparison.iloc[0]
        year_2025 = loan_comparison.iloc[1]

        repayment_2024 = repayment_comparison.iloc[0]
        repayment_2025 = repayment_comparison.iloc[1]

        # Calculate differences between the two periods
        approval_rate_change = (
            year_2025["Approval Rate (%)"]
            - year_2024["Approval Rate (%)"]
        )

        application_count_change = (
            year_2025["Total Applications"]
            - year_2024["Total Applications"]
        )

        repayment_amount_change = (
            repayment_2025["Repayments Received"]
            - repayment_2024["Repayments Received"]
        )

        observation_columns = st.columns(3)

        observation_columns[0].metric(
            "Approval Rate Change",
            f"{approval_rate_change:+.2f} percentage points"
        )

        observation_columns[1].metric(
            "Application Count Change",
            f"{application_count_change:+,.0f}"
        )

        observation_columns[2].metric(
            "Repayment Amount Change",
            f"₹{repayment_amount_change:+,.2f}"
        )

        st.info(
            "These observations describe differences between the "
            "selected calendar years. They do not establish the "
            "reasons behind those changes."
        )

        st.divider()

        # Allow users to preview a validated Excel worksheet
        st.header("Excel Data Preview")

        selected_sheet = st.selectbox(
            "Select a sheet to preview",
            list(data.keys())
        )

        st.dataframe(
            data[selected_sheet].head(10),
            width="stretch",
            hide_index=True
        )

        st.divider()

        # ==========================================================
        # WORD MANAGEMENT REPORT GENERATION
        # ==========================================================

        st.header("Word Management Report Generation")

        st.write(
            "Generate a downloadable Word management report "
            "containing financial KPIs, branch analysis, loan "
            "category analysis, Python observations, period "
            "comparison, and management explanations."
        )

        st.info(
            "The report uses Python-calculated financial figures. "
            "AI-generated explanations are included for management "
            "review."
        )

        # Generate and prepare the Word report
        if st.button(
            "Generate Word Management Report",
            type="primary"
        ):

            try:

                with st.spinner(
                    "Generating AI summaries and preparing the Word report..."
                ):

                    # Generate the financial executive summary
                    executive_summary = generate_executive_summary(
                        kpis,
                        data
                    )

                    # Generate AI explanations for financial observations
                    observation_report = generate_ai_observations(
                        observations
                    )

                    # Create the Word management report
                    # Pass both period comparison DataFrames to the report builder
                    report_path = generate_management_report(
                        kpis=kpis,
                        branch_data=branch_data,
                        loan_category_data=category_data,
                        observations=observations,
                        executive_summary=executive_summary,
                        observation_report=observation_report,
                        output_path="Banking_Financial_Management_Report_AI_Final.docx",
                        loan_comparison=loan_comparison,
                        repayment_comparison=repayment_comparison
                    )

                st.success(
                    "Word Management Report Generated Successfully!"
                )

                st.write(
                    f"Report Location: {report_path}"
                )

                # Open the generated Word document
                with open(report_path, "rb") as report_file:

                    report_bytes = report_file.read()

                # Provide the Word document download button
                st.download_button(
                    label="Download Word Report",
                    data=report_bytes,
                    file_name="Banking_Financial_Management_Report_AI_Final.docx",
                    mime=(
                        "application/vnd.openxmlformats-officedocument."
                        "wordprocessingml.document"
                    )
                )

                st.info(
                    "Review the generated management report before "
                    "sharing it or using it for financial decisions."
                )

            except Exception as e:

                st.error(
                    f"Unable to generate Word management report: {e}"
                )

        st.divider()

        # Display the final dashboard success message
        st.success(
            "Financial analysis, executive summary, financial "
            "observations, manager Q&A, anomaly detection, "
            "what-if scenario analysis, period comparison, "
            "and Word report generation dashboard completed!"
        )

# Display a message before workbook upload
else:

    st.info(
        "Please upload your cleaned Excel workbook to get started."
    )
