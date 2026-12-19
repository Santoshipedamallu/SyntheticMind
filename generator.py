
import pandas as pd
import numpy as np
import os
import random
from dotenv import load_dotenv
from google import genai

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=api_key) if api_key else None


# -------------------------------
# NORMAL DATASET GENERATORS
# -------------------------------

def generate_student_data(rows):
    return pd.DataFrame({
        "Student_ID": [f"STU{i:04d}" for i in range(1, rows + 1)],
        "Age": np.random.randint(18, 26, rows),
        "Department": np.random.choice(
            ["CSE", "ECE", "EEE", "IT", "MECH"], rows
        ),
        "CGPA": np.round(np.random.uniform(5, 10, rows), 2),
        "Attendance": np.random.randint(60, 101, rows)
    })


def generate_customer_data(rows):
    return pd.DataFrame({
        "Customer_ID": [f"CUS{i:04d}" for i in range(1, rows + 1)],
        "Age": np.random.randint(18, 70, rows),
        "City": np.random.choice(
            ["Hyderabad", "Chennai", "Mumbai", "Delhi", "Bangalore"], rows
        ),
        "Annual_Income": np.random.randint(20000, 150000, rows),
        "Purchase_Amount": np.random.randint(500, 20000, rows)
    })


def generate_hospital_data(rows):
    return pd.DataFrame({
        "Patient_ID": [f"PAT{i:04d}" for i in range(1, rows + 1)],
        "Age": np.random.randint(1, 90, rows),
        "Gender": np.random.choice(["Male", "Female"], rows),
        "Department": np.random.choice(
            ["General", "Cardiology", "Orthopedics", "ENT"], rows
        ),
        "Stay_Days": np.random.randint(1, 15, rows)
    })


def generate_banking_data(rows):
    return pd.DataFrame({
        "Transaction_ID": [f"TXN{i:04d}" for i in range(1, rows + 1)],
        "Account_Type": np.random.choice(
            ["Savings", "Current"], rows
        ),
        "Transaction_Type": np.random.choice(
            ["Credit", "Debit"], rows
        ),
        "Amount": np.round(np.random.uniform(100, 50000, rows), 2),
        "Status": np.random.choice(
            ["Success", "Pending", "Failed"], rows
        )
    })


def generate_dataset(dataset_type, rows):
    generators = {
        "Student Records": generate_student_data,
        "Customer Records": generate_customer_data,
        "Hospital Records": generate_hospital_data,
        "Banking Transactions": generate_banking_data
    }

    return generators[dataset_type](rows)


# -------------------------------
# GEMINI AI SCHEMA GENERATION
# -------------------------------

def generate_with_gemini(user_prompt):

    if client is None:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    prompt = f"""
    You are a synthetic data schema generation assistant.

    User requirement: {user_prompt}

    Return only a valid JSON object containing:
    - dataset_name
    - columns: list of column names
    - data_types: corresponding data types
    - sample_values: one realistic example value per column

    Use suitable data types: string, integer, float, boolean.
    Do not include markdown or explanations.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text


# -------------------------------
# REALISTIC SYNTHETIC ROW GENERATOR
# -------------------------------

def generate_synthetic_data(schema, rows=100):

    columns = schema["columns"]
    sample_values = schema["sample_values"]

    if len(columns) != len(sample_values):
        raise ValueError(
            "Columns and sample values count do not match."
        )

    data = {}

    first_names = [
        "Aarav", "Priya", "Rahul", "Ananya", "Arjun",
        "Sneha", "Kiran", "Divya", "Rohan", "Meera",
        "Sai", "Kavya", "Vikram", "Pooja", "Aditya",
        "Sravani", "Nikhil", "Harsha", "Keerthi", "Manoj"
    ]

    last_names = [
        "Sharma", "Reddy", "Kumar", "Patel", "Rao",
        "Singh", "Verma", "Gupta", "Naidu", "Das"
    ]

    departments = [
        "Computer Science",
        "Information Technology",
        "Electronics",
        "Electrical Engineering",
        "Mechanical Engineering",
        "Civil Engineering"
    ]

    cities = [
        "Hyderabad", "Chennai", "Bangalore",
        "Mumbai", "Delhi", "Visakhapatnam",
        "Vijayawada", "Pune"
    ]

    for column, sample in zip(columns, sample_values):

        key = column.lower().replace(" ", "_")

        # ID columns
        if key == "id" or key.endswith("_id"):

            prefix = (
                column.upper()
                .replace("_ID", "")
                .replace("ID", "")
            )

            data[column] = [
                f"{prefix or 'REC'}{i:04d}"
                for i in range(1, rows + 1)
            ]

        # Names
        elif "name" in key:

            names = [
                f"{first} {last}"
                for first in first_names
                for last in last_names
            ]

            if rows <= len(names):
                data[column] = random.sample(names, rows)
            else:
                data[column] = [
                    f"{random.choice(names)} {i}"
                    for i in range(1, rows + 1)
                ]

        # Email addresses
        elif "email" in key:

            data[column] = [
                f"student{i}@example.com"
                for i in range(1, rows + 1)
            ]

        # Department
        elif "department" in key:

            data[column] = np.random.choice(
                departments, rows
            ).tolist()

        # City
        elif "city" in key:

            data[column] = np.random.choice(
                cities, rows
            ).tolist()

        # Age - corrected range
        elif "age" in key:

            data[column] = np.random.randint(
                18, 26, rows
            ).tolist()

        # CGPA / GPA
        elif "cgpa" in key or "gpa" in key:

            data[column] = np.round(
                np.random.uniform(5.0, 10.0, rows), 2
            ).tolist()

        # Attendance
        elif "attendance" in key:

            data[column] = np.random.randint(
                60, 101, rows
            ).tolist()

        # Gender
        elif "gender" in key:

            data[column] = np.random.choice(
                ["Male", "Female"], rows
            ).tolist()

        # Boolean columns
        elif isinstance(sample, bool):

            data[column] = np.random.choice(
                [True, False], rows
            ).tolist()

        # Other integer columns
        elif isinstance(sample, int):

            data[column] = np.random.randint(
                max(0, sample - 20),
                sample + 21,
                rows
            ).tolist()

        # Other float columns
        elif isinstance(sample, float):

            data[column] = np.round(
                np.random.uniform(
                    max(0, sample - 2),
                    sample + 2,
                    rows
                ), 2
            ).tolist()

        # Other text columns
        else:

            data[column] = [str(sample)] * rows

    df = pd.DataFrame(data)

    # Final validation for student age
    for column in df.columns:
        if "age" in column.lower():
            df[column] = np.random.randint(
                18, 26, rows
            )

    return df

# --------------------------------
# AI DATASET INSIGHTS
# --------------------------------

def generate_dataset_insights(df):

    if client is None:
        raise ValueError(
            "Gemini API key not found. Check your .env file."
        )

    if df.empty:
        raise ValueError("The dataset is empty.")

    # Create a dataset summary without sending full records
    summary = {
        "total_records": int(len(df)),
        "total_columns": int(len(df.columns)),
        "columns": {}
    }

    for column in df.columns:

        column_info = {
            "data_type": str(df[column].dtype),
            "missing_values": int(df[column].isnull().sum()),
            "unique_values": int(df[column].nunique())
        }

        if pd.api.types.is_numeric_dtype(df[column]):

            column_info["statistics"] = {
                "minimum": float(df[column].min())
                if pd.notna(df[column].min()) else None,

                "maximum": float(df[column].max())
                if pd.notna(df[column].max()) else None,

                "average": float(df[column].mean())
                if pd.notna(df[column].mean()) else None
            }

        else:

            top_values = (
                df[column]
                .dropna()
                .astype(str)
                .value_counts()
                .head(5)
                .to_dict()
            )

            column_info["top_categories"] = top_values

        summary["columns"][str(column)] = column_info

    prompt = f"""
    You are a professional data analyst.

    Analyze this dataset summary:

    {summary}

    Provide a clear report with these sections:

    1. Dataset Overview
    2. Important Data Patterns
    3. Numerical Column Insights
    4. Missing Values and Data Quality Observations
    5. Suggestions for Improvement
    6. Final Conclusion

    Give simple, meaningful English explanations.
    Use bullet points.
    Do not invent information that is not present
    in the dataset summary.
    """

    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt
    )

    return response.text
