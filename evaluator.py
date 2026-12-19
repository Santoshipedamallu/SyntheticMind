
import pandas as pd
import re


def evaluate_data(df):

    total_records = len(df)
    total_columns = len(df.columns)

    missing_values = int(df.isnull().sum().sum())
    duplicate_records = int(df.duplicated().sum())

    total_cells = total_records * total_columns

    if total_cells > 0:
        completeness = (
            (total_cells - missing_values) / total_cells
        ) * 100
    else:
        completeness = 0

    if total_records > 0:
        uniqueness = (
            (total_records - duplicate_records) / total_records
        ) * 100
    else:
        uniqueness = 0

    quality_score = round(
        (completeness + uniqueness) / 2, 2
    )

    report = {
        "Total Records": total_records,
        "Total Columns": total_columns,
        "Missing Values": missing_values,
        "Duplicate Records": duplicate_records,
        "Completeness": round(completeness, 2),
        "Uniqueness": round(uniqueness, 2),
        "Quality Score": quality_score
    }

    return report


def column_quality_report(df):

    results = []

    for column in df.columns:

        missing = int(df[column].isnull().sum())
        unique = int(df[column].nunique())
        total = len(df)

        status = "Pass"
        issue = "No issues found"

        if missing > 0:
            status = "Check"
            issue = f"{missing} missing values"

        key = column.lower()

        if "age" in key:
            numeric = pd.to_numeric(df[column], errors="coerce")
            invalid = int(((numeric < 0) | (numeric > 100)).sum())

            if invalid > 0:
                status = "Check"
                issue = f"{invalid} invalid age values"

        elif "cgpa" in key or "gpa" in key:
            numeric = pd.to_numeric(df[column], errors="coerce")
            invalid = int(((numeric < 0) | (numeric > 10)).sum())

            if invalid > 0:
                status = "Check"
                issue = f"{invalid} invalid CGPA/GPA values"

        elif "attendance" in key:
            numeric = pd.to_numeric(df[column], errors="coerce")
            invalid = int(((numeric < 0) | (numeric > 100)).sum())

            if invalid > 0:
                status = "Check"
                issue = f"{invalid} invalid attendance values"

        elif "email" in key:
            invalid = int(
                (~df[column].astype(str).str.match(
                    r"^[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}$"
                )).sum()
            )

            if invalid > 0:
                status = "Check"
                issue = f"{invalid} invalid email addresses"

            elif df[column].duplicated().any():
                status = "Check"
                issue = "Duplicate email addresses"

        results.append({
            "Column": column,
            "Total Values": total,
            "Missing Values": missing,
            "Unique Values": unique,
            "Status": status,
            "Quality Details": issue
        })

    return pd.DataFrame(results)
