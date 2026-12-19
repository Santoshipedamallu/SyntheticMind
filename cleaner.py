
import pandas as pd


def clean_data(df):

    cleaned_df = df.copy()

    original_rows = len(cleaned_df)

    # Step 1: Remove duplicate records
    duplicates_removed = cleaned_df.duplicated().sum()
    cleaned_df = cleaned_df.drop_duplicates()

    # Step 2: Replace invalid values with missing values
    for column in cleaned_df.columns:

        col = column.lower()

        if col == "age":
            cleaned_df.loc[
                (cleaned_df[column] < 0) |
                (cleaned_df[column] > 100),
                column
            ] = pd.NA

        elif col in ["cgpa", "gpa"]:
            cleaned_df.loc[
                (cleaned_df[column] < 0) |
                (cleaned_df[column] > 10),
                column
            ] = pd.NA

        elif col == "attendance":
            cleaned_df.loc[
                (cleaned_df[column] < 0) |
                (cleaned_df[column] > 100),
                column
            ] = pd.NA

    # Step 3: Fill missing values
    missing_filled = int(cleaned_df.isnull().sum().sum())

    for column in cleaned_df.columns:

        if cleaned_df[column].isnull().any():

            if pd.api.types.is_numeric_dtype(cleaned_df[column]):
                median_value = cleaned_df[column].median()

                if pd.notna(median_value):
                    cleaned_df[column] = cleaned_df[column].fillna(
                        median_value
                    )
            else:
                mode_value = cleaned_df[column].mode()

                if not mode_value.empty:
                    cleaned_df[column] = cleaned_df[column].fillna(
                        mode_value[0]
                    )
                else:
                    cleaned_df[column] = cleaned_df[column].fillna(
                        "Unknown"
                    )

    # Step 4: Create cleaning report
    report = {
        "Original Records": original_rows,
        "Records After Cleaning": len(cleaned_df),
        "Duplicates Removed": int(duplicates_removed),
        "Missing/Invalid Values Filled": missing_filled,
        "Remaining Missing Values": int(
            cleaned_df.isnull().sum().sum()
        )
    }

    return cleaned_df, report
