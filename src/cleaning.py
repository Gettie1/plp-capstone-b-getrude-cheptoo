
"""
PesaPap Growth Analytics
Reusable data cleaning and quality assessment functions.

This module:
1. Checks six data-quality dimensions.
2. Cleans common data-quality issues.
3. Returns the cleaned dataset and a cleaning log.
"""

import pandas as pd


def clean_dataset(
    df,
    dataset_name,
    primary_key,
    required_columns,
    date_columns=None,
    categorical_columns=None,
    allowed_categories=None,
    numeric_rules=None,
    binary_columns=None,
    date_bounds=None
):
    """
    Clean a dataset and return:
        1. Cleaned DataFrame
        2. Data cleaning log

    Parameters
    ----------
    df : pandas.DataFrame
        Original dataset.
    dataset_name : str
        Name of the dataset.
    primary_key : str
        Column used to identify duplicate records.
    required_columns : list
        Columns that must not contain missing or invalid values.
    date_columns : list
        Columns that should be converted to dates.
    categorical_columns : list
        Text columns to standardise.
    allowed_categories : dict
        Allowed values for categorical columns.
    numeric_rules : dict
        Numeric limits, e.g. {"amount": (0, None)}.
    binary_columns : list
        Columns restricted to 0 and 1.
    date_bounds : dict
        Optional date limits, e.g.
        {"txn_date": ("2026-01-01", "2026-12-31")}
    """

    # Work on a copy to preserve the original dataset
    cleaned = df.copy()

    # Default configurations
    date_columns = date_columns or []
    categorical_columns = categorical_columns or []
    allowed_categories = allowed_categories or {}
    numeric_rules = numeric_rules or {}
    binary_columns = binary_columns or []
    date_bounds = date_bounds or {}

    cleaning_log = []

    def record(dimension, issue, affected_rows, action):
        """Add an entry to the cleaning log."""
        cleaning_log.append({
            "dataset": dataset_name,
            "dimension": dimension,
            "issue": issue,
            "affected_rows": int(affected_rows),
            "action_taken": action
        })

    initial_rows = len(cleaned)

    # --------------------------------------------------
    # 1. COMPLETENESS
    # --------------------------------------------------

    missing_before = int(cleaned.isna().sum().sum())

    record(
        "Completeness",
        "Missing values found",
        missing_before,
        "Investigate missing values in required fields."
    )

    missing_required = [
        col for col in required_columns
        if col in cleaned.columns
    ]

    rows_before = len(cleaned)

    cleaned = cleaned.dropna(subset=missing_required)

    removed = rows_before - len(cleaned)

    record(
        "Completeness",
        "Rows with missing required values",
        removed,
        "Removed rows missing required fields."
    )

    # --------------------------------------------------
    # 2. UNIQUENESS
    # --------------------------------------------------

    if primary_key not in cleaned.columns:
        raise ValueError(
            f"Primary key '{primary_key}' not found "
            f"in {dataset_name}."
        )

    duplicate_count = int(
        cleaned.duplicated(subset=[primary_key]).sum()
    )

    cleaned = cleaned.drop_duplicates(
        subset=[primary_key],
        keep="first"
    )

    record(
        "Uniqueness",
        f"Duplicate {primary_key} records",
        duplicate_count,
        "Kept the first record for each primary key."
    )

    # --------------------------------------------------
    # 3. CONSISTENCY
    # --------------------------------------------------

    for col in categorical_columns:

        if col not in cleaned.columns:
            continue

        # Count values affected by whitespace
        before = cleaned[col].astype("string")
        after = before.str.strip()

        changed = int(
            (before.fillna("") != after.fillna("")).sum()
        )

        cleaned[col] = after

        record(
            "Consistency",
            f"Inconsistent whitespace in {col}",
            changed,
            "Removed leading and trailing whitespace."
        )

    # --------------------------------------------------
    # 4. VALIDITY
    # --------------------------------------------------

    # Validate date columns
    for col in date_columns:

        if col not in cleaned.columns:
            continue

        original_nonmissing = cleaned[col].notna()

        cleaned[col] = pd.to_datetime(
            cleaned[col],
            errors="coerce"
        )

        invalid_dates = int(
            (original_nonmissing & cleaned[col].isna()).sum()
        )

        record(
            "Validity",
            f"Invalid dates in {col}",
            invalid_dates,
            "Converted invalid dates to missing values."
        )

    # Validate numeric ranges
    for col, limits in numeric_rules.items():

        if col not in cleaned.columns:
            continue

        minimum, maximum = limits

        original_nonmissing = cleaned[col].notna()

        cleaned[col] = pd.to_numeric(
            cleaned[col],
            errors="coerce"
        )

        invalid = pd.Series(
            False,
            index=cleaned.index
        )

        invalid |= (
            original_nonmissing & cleaned[col].isna()
        )

        if minimum is not None:
            invalid |= cleaned[col] < minimum

        if maximum is not None:
            invalid |= cleaned[col] > maximum

        invalid_count = int(invalid.sum())

        record(
            "Validity",
            f"Invalid numeric values in {col}",
            invalid_count,
            "Marked invalid numeric values as missing."
        )

        cleaned.loc[invalid, col] = pd.NA

    # Validate binary columns
    for col in binary_columns:

        if col not in cleaned.columns:
            continue

        invalid = ~cleaned[col].isin([0, 1]) & cleaned[col].notna()

        invalid_count = int(invalid.sum())

        cleaned.loc[invalid, col] = pd.NA

        record(
            "Validity",
            f"Invalid binary values in {col}",
            invalid_count,
            "Marked values outside 0 and 1 as missing."
        )

    # Validate allowed categories
    for col, allowed_values in allowed_categories.items():

        if col not in cleaned.columns:
            continue

        invalid = (
            ~cleaned[col].isin(allowed_values)
            & cleaned[col].notna()
        )

        invalid_count = int(invalid.sum())

        cleaned.loc[invalid, col] = pd.NA

        record(
            "Validity",
            f"Unexpected categories in {col}",
            invalid_count,
            "Marked values outside the approved categories as missing."
        )

    # Remove rows made incomplete by validation
    rows_before = len(cleaned)

    cleaned = cleaned.dropna(subset=required_columns)

    removed = rows_before - len(cleaned)

    record(
        "Validity",
        "Rows containing invalid required values",
        removed,
        "Removed rows with invalid required values."
    )

    # --------------------------------------------------
    # 5. ACCURACY
    # --------------------------------------------------

    # Accuracy cannot be fully verified without an
    # independent trusted source for comparison.
    record(
        "Accuracy",
        "Independent source verification",
        0,
        "Not independently verifiable because the datasets are synthetic."
    )

    # --------------------------------------------------
    # 6. TIMELINESS
    # --------------------------------------------------

    for col in date_columns:

        if col not in cleaned.columns:
            continue

        if cleaned[col].notna().any():

            earliest = cleaned[col].min()
            latest = cleaned[col].max()

            record(
                "Timeliness",
                f"Date coverage in {col}",
                0,
                f"Observed date range: {earliest.date()} to {latest.date()}."
            )

        # Optional date-range validation
        if col in date_bounds:

            start, end = date_bounds[col]

            start = pd.Timestamp(start)
            end = pd.Timestamp(end)

            outside_range = (
                (cleaned[col] < start)
                | (cleaned[col] > end)
            )

            outside_count = int(outside_range.sum())

            cleaned.loc[outside_range, col] = pd.NaT

            record(
                "Timeliness",
                f"Dates outside expected range in {col}",
                outside_count,
                "Marked out-of-range dates as missing."
            )

    # Remove rows made incomplete by date-range validation
    rows_before = len(cleaned)

    cleaned = cleaned.dropna(subset=required_columns)

    removed = rows_before - len(cleaned)

    record(
        "Timeliness",
        "Rows with invalid date ranges",
        removed,
        "Removed rows with invalid required dates."
    )

    # --------------------------------------------------
    # FINAL CLEANING SUMMARY
    # --------------------------------------------------

    final_rows = len(cleaned)
    removed_total = initial_rows - final_rows

    record(
        "Summary",
        "Total rows removed",
        removed_total,
        "Final dataset prepared for analysis."
    )

    log_df = pd.DataFrame(cleaning_log)

    return cleaned.reset_index(drop=True), log_df
