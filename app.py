
import streamlit as st
import pandas as pd
import json

from generator import (
    generate_dataset,
    generate_with_gemini,
    generate_synthetic_data,
    generate_dataset_insights
)
from evaluator import evaluate_data, column_quality_report
from cleaner import clean_data


st.set_page_config(
    page_title="SyntheticMind | AI Data Studio",
    page_icon="🧠",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
.stApp {
    background: #0b1120;
    color: #f1f5f9;
}
[data-testid="stSidebar"] {
    background: #111c32;
}
h1, h2, h3 {
    color: #e2e8f0;
}
p, label {
    color: #cbd5e1;
}
[data-testid="stMetric"] {
    background: #17243b;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #293b59;
}
[data-testid="stMetricValue"] {
    color: #a78bfa;
}
.stButton > button {
    background: linear-gradient(90deg, #6366f1, #9333ea);
    color: white;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-weight: 600;
}
.stButton > button:hover {
    background: #7c3aed;
    color: white;
    border: none;
}
[data-testid="stDataFrame"] {
    border: 1px solid #293b59;
    border-radius: 12px;
}
hr {
    border-color: #293b59;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HEADER ----------------

st.markdown("# 🧠 SyntheticMind")
st.markdown("### Intelligent Synthetic Data Studio")
st.caption(
    "Generate • Analyze • Evaluate • Clean synthetic datasets"
)
st.divider()


# ---------------- SIDEBAR ----------------

st.sidebar.title("🧠 SyntheticMind")
st.sidebar.caption("AI Data Workspace")
st.sidebar.divider()

st.sidebar.subheader("⚙️ Dataset Configuration")

generation_mode = st.sidebar.radio(
    "Generation Mode",
    ["Normal Generation", "AI Generation"]
)

st.sidebar.divider()
st.sidebar.subheader("📂 Upload Dataset")

uploaded_file = st.sidebar.file_uploader(
    "Upload your CSV",
    type=["csv"],
    key="custom_csv_upload"
)

if uploaded_file is not None:
    if st.session_state.get("uploaded_file_name") != uploaded_file.name:
        try:
            uploaded_df = pd.read_csv(uploaded_file)

            if uploaded_df.empty or len(uploaded_df.columns) == 0:
                st.sidebar.error("CSV file is empty.")
            else:
                st.session_state["dataset"] = uploaded_df
                st.session_state["dataset_type"] = "Uploaded Custom Dataset"
                st.session_state["uploaded_file_name"] = uploaded_file.name

                for key in [
                    "cleaned_dataset",
                    "cleaning_report",
                    "ai_dataset_insights"
                ]:
                    st.session_state.pop(key, None)

                st.sidebar.success("CSV uploaded successfully!")
        except Exception as e:
            st.sidebar.error(f"Upload Error: {e}")


# ---------------- NORMAL GENERATION ----------------

if generation_mode == "Normal Generation":

    dataset_type = st.sidebar.selectbox(
        "Select Dataset",
        [
            "Student Records",
            "Customer Records",
            "Hospital Records",
            "Banking Transactions"
        ]
    )

    rows = st.sidebar.number_input(
        "Number of Records",
        min_value=10,
        max_value=10000,
        value=100,
        step=10
    )

    if st.sidebar.button("🚀 Generate Dataset", use_container_width=True):

        try:
            df = generate_dataset(dataset_type, int(rows))

            st.session_state["dataset"] = df
            st.session_state["dataset_type"] = dataset_type

            for key in [
                "cleaned_dataset",
                "cleaning_report",
                "ai_dataset_insights",
                "uploaded_file_name"
            ]:
                st.session_state.pop(key, None)

            st.success("Dataset generated successfully!")

        except Exception as e:
            st.error(f"Generation Error: {e}")


# ---------------- AI GENERATION ----------------

else:

    st.subheader("✨ Generate Dataset with Gemini AI")

    user_prompt = st.text_area(
        "Describe your dataset",
        placeholder=(
            "Example: Create an employee dataset with "
            "name, age, department, salary and email"
        )
    )

    ai_rows = st.number_input(
        "Number of Records",
        min_value=10,
        max_value=10000,
        value=100,
        step=10
    )

    if st.button("✨ Generate with AI", use_container_width=True):

        if user_prompt.strip():

            try:
                with st.spinner("Gemini AI is processing your request..."):

                    ai_response = generate_with_gemini(user_prompt)

                    cleaned_response = ai_response.strip()
                    cleaned_response = cleaned_response.replace(
                        "```json", ""
                    ).replace("```", "").strip()

                    schema = json.loads(cleaned_response)

                    if (
                        "columns" not in schema
                        or "sample_values" not in schema
                    ):
                        raise ValueError("Invalid AI schema response.")

                    if len(schema["columns"]) != len(schema["sample_values"]):
                        raise ValueError("Columns and sample values do not match.")

                    df = generate_synthetic_data(schema, int(ai_rows))

                    st.session_state["dataset"] = df
                    st.session_state["dataset_type"] = schema.get(
                        "dataset_name",
                        "AI Generated Dataset"
                    )

                    for key in [
                        "cleaned_dataset",
                        "cleaning_report",
                        "ai_dataset_insights",
                        "uploaded_file_name"
                    ]:
                        st.session_state.pop(key, None)

                st.success("AI dataset generated successfully!")

            except Exception as e:
                st.error(f"AI Generation Error: {e}")

        else:
            st.warning("Please enter a dataset description.")


# ---------------- MAIN DASHBOARD ----------------

if "dataset" in st.session_state:

    df = st.session_state["dataset"]
    report = evaluate_data(df)

    st.divider()

    st.markdown(
        f"## 📁 {st.session_state['dataset_type']}"
    )

    st.caption("Dataset Overview")

    # METRIC CARDS

    m1, m2, m3, m4 = st.columns(4)

    m1.metric("Total Records", len(df))
    m2.metric("Total Columns", len(df.columns))
    m3.metric("Missing Values", report["Missing Values"])
    m4.metric("Duplicates", report["Duplicate Records"])

    st.divider()

    # TABS

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📄 Dataset",
        "📊 Analytics",
        "🔍 Quality",
        "🤖 AI Insights",
        "🧹 Cleaning & Downloads"
    ])

    # ---------------- DATASET TAB ----------------

    with tab1:

        st.subheader("Dataset Preview")
        st.caption("Explore your generated or uploaded records.")

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "📥 Download Dataset CSV",
            data=df.to_csv(index=False).encode("utf-8"),
            file_name="synthetic_dataset.csv",
            mime="text/csv",
            use_container_width=True
        )

    # ---------------- ANALYTICS TAB ----------------

    with tab2:

        st.subheader("📈 Data Visualization Dashboard")

        numeric_columns = df.select_dtypes(
            include="number"
        ).columns.tolist()

        categorical_columns = df.select_dtypes(
            include=["object", "category"]
        ).columns.tolist()

        categorical_columns = [
            col for col in categorical_columns
            if not (
                col.lower() == "id"
                or col.lower().endswith("_id")
            )
        ]

        if numeric_columns:

            st.markdown("### Numeric Data Analysis")

            selected_numeric = st.selectbox(
                "Select Numeric Column",
                numeric_columns,
                key="numeric_chart"
            )

            st.bar_chart(df[selected_numeric])

        if categorical_columns:

            st.markdown("### Category-wise Analysis")

            selected_category = st.selectbox(
                "Select Category Column",
                categorical_columns,
                key="category_chart"
            )

            st.bar_chart(df[selected_category].value_counts())

        if not numeric_columns and not categorical_columns:
            st.info("No suitable columns available for visualization.")

    # ---------------- QUALITY TAB ----------------

    with tab3:

        st.subheader("📋 Data Quality Report")

        q1, q2, q3 = st.columns(3)

        q1.metric("Quality Score", f'{report["Quality Score"]}%')
        q2.metric("Completeness", f'{report["Completeness"]}%')
        q3.metric("Uniqueness", f'{report["Uniqueness"]}%')

        st.progress(
            max(0.0, min(1.0, report["Quality Score"] / 100))
        )

        st.divider()

        st.subheader("Column-wise Quality Report")

        column_report = column_quality_report(df)

        st.dataframe(
            column_report,
            use_container_width=True,
            hide_index=True
        )

        passed = int((column_report["Status"] == "Pass").sum())
        checked = int((column_report["Status"] == "Check").sum())

        c1, c2 = st.columns(2)

        c1.metric("Columns Passed", passed)
        c2.metric("Columns Need Checking", checked)

        st.caption(
            "Validation uses basic rules for recognized column names."
        )

        st.download_button(
            "📥 Download Quality Report CSV",
            data=column_report.to_csv(index=False).encode("utf-8"),
            file_name="syntheticmind_quality_report.csv",
            mime="text/csv",
            use_container_width=True
        )

    # ---------------- AI INSIGHTS TAB ----------------

    with tab4:

        st.subheader("🤖 AI Dataset Insights")

        st.write(
            "Use Gemini AI to understand dataset patterns, "
            "numerical statistics and data quality observations."
        )

        st.info(
            "Privacy: Only summary statistics are sent for AI analysis, "
            "not the complete dataset records."
        )

        if st.button("✨ Generate AI Insights"):

            try:
                with st.spinner("Gemini AI is analyzing your dataset..."):

                    insights = generate_dataset_insights(df)
                    st.session_state["ai_dataset_insights"] = insights

                st.success("AI insights generated successfully!")

            except Exception as e:
                st.error(f"AI Insights Error: {e}")

        if "ai_dataset_insights" in st.session_state:

            st.markdown("### 📊 AI Analysis Report")

            st.markdown(st.session_state["ai_dataset_insights"])

            st.download_button(
                "📥 Download AI Analysis Report",
                data=st.session_state["ai_dataset_insights"],
                file_name="syntheticmind_ai_analysis_report.txt",
                mime="text/plain",
                use_container_width=True
            )

    # ---------------- CLEANING TAB ----------------

    with tab5:

        st.subheader("🧹 Automatic Data Cleaning")

        st.write(
            "Remove duplicate records, handle missing values "
            "and correct recognized invalid values."
        )

        if st.button("✨ Clean Dataset"):

            try:
                with st.spinner("Cleaning your dataset..."):

                    cleaned_df, cleaning_report = clean_data(df)

                    st.session_state["cleaned_dataset"] = cleaned_df
                    st.session_state["cleaning_report"] = cleaning_report

                st.success("Dataset cleaned successfully!")

            except Exception as e:
                st.error(f"Data Cleaning Error: {e}")

        if "cleaned_dataset" in st.session_state:

            cleaned_df = st.session_state["cleaned_dataset"]
            cleaning_report = st.session_state["cleaning_report"]

            st.subheader("📊 Data Cleaning Report")

            c1, c2, c3 = st.columns(3)

            c1.metric(
                "Original Records",
                cleaning_report["Original Records"]
            )

            c2.metric(
                "Records After Cleaning",
                cleaning_report["Records After Cleaning"]
            )

            c3.metric(
                "Duplicates Removed",
                cleaning_report["Duplicates Removed"]
            )

            st.metric(
                "Missing/Invalid Values Filled",
                cleaning_report["Missing/Invalid Values Filled"]
            )

            st.metric(
                "Remaining Missing Values",
                cleaning_report["Remaining Missing Values"]
            )

            st.subheader("✨ Cleaned Dataset Preview")

            st.dataframe(
                cleaned_df,
                use_container_width=True,
                hide_index=True
            )

            st.download_button(
                "📥 Download Cleaned Dataset CSV",
                data=cleaned_df.to_csv(index=False).encode("utf-8"),
                file_name="syntheticmind_cleaned_dataset.csv",
                mime="text/csv",
                use_container_width=True
            )

else:

    st.divider()

    st.info(
        "👈 Generate a dataset or upload your own CSV file "
        "from the sidebar to get started."
    )

    st.markdown("""
    ### 🚀 SyntheticMind Features

    - ✨ Gemini AI Dataset Generation
    - 📊 Interactive Data Visualization
    - 🔍 Data Quality Evaluation
    - 🤖 AI Dataset Insights
    - 🧹 Automatic Data Cleaning
    - 📥 CSV Export
    """)
