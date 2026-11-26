
import pandas as pd

from config.settings import REQUIRED_COLUMNS


COLUMN_MAPPING = {
    "date": "Date",
    "product": "Product",
    "product name": "Product",
    "category": "Category",
    "quantity": "Quantity",
    "unit price": "Unit Price"
}


def normalize_column_names(df: pd.DataFrame) -> pd.DataFrame:
    """
    Normalize column names to standard application names.

    Args:
        df: Input sales DataFrame.

    Returns:
        DataFrame with normalized column names.
    """

    df = df.copy()

    normalized_columns = []

    for column in df.columns:
        cleaned_column = str(column).strip().lower()

        standard_column = COLUMN_MAPPING.get(
            cleaned_column,
            str(column).strip()
        )

        normalized_columns.append(standard_column)

    df.columns = normalized_columns

    return df


def validate_required_columns(df: pd.DataFrame) -> None:
    """
    Validate that all required columns exist.

    Args:
        df: Input DataFrame.

    Raises:
        ValueError: If required columns are missing.
    """

    missing_columns = [
        column
        for column in REQUIRED_COLUMNS
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )


def clean_text_columns(df: pd.DataFrame) -> pd.DataFrame:
    """
    Remove unwanted spaces from text columns.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with cleaned text values.
    """

    df = df.copy()

    text_columns = ["Product", "Category"]

    for column in text_columns:
        df[column] = (
            df[column]
            .astype("string")
            .str.strip()
        )

        # Convert empty strings into missing values.
        df[column] = df[column].replace("", pd.NA)

    return df


def validate_dates(df: pd.DataFrame) -> pd.DataFrame:
    """
    Convert transaction dates into datetime values.

    Invalid dates become NaT.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame containing converted dates.
    """

    df = df.copy()

    df["Date"] = pd.to_datetime(
        df["Date"],
        errors="coerce",
        dayfirst=True
    )

    return df


def validate_numeric_columns(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Convert quantity and unit price into numeric values.

    Invalid values become NaN.

    Args:
        df: Input DataFrame.

    Returns:
        DataFrame with converted numeric columns.
    """

    df = df.copy()

    numeric_columns = [
        "Quantity",
        "Unit Price"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    return df


def validate_sales_data(
    df: pd.DataFrame
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """
    Validate and clean sales transaction data.

    Invalid records are separated from valid records.
    Multiple rejection reasons are recorded when applicable.

    Args:
        df: Combined sales DataFrame.

    Returns:
        Tuple containing:
            - Valid transactions DataFrame.
            - Rejected transactions DataFrame.

    Raises:
        ValueError: If required columns are missing.
    """

    if df.empty:
        raise ValueError("Input sales DataFrame is empty.")

    # Step 1: Normalize column names.
    df = normalize_column_names(df)

    # Step 2: Validate required columns.
    validate_required_columns(df)

    # Step 3: Clean text values.
    df = clean_text_columns(df)

    # Step 4: Validate dates.
    df = validate_dates(df)

    # Step 5: Validate numeric values.
    df = validate_numeric_columns(df)

    # Step 6: Initialize rejection reasons.
    rejection_reasons = pd.Series(
        "",
        index=df.index,
        dtype="string"
    )

    def add_rejection_reason(
        mask: pd.Series,
        reason: str
    ) -> None:
        """Append a rejection reason to matching records."""

        existing_reasons = rejection_reasons.loc[mask]

        rejection_reasons.loc[mask] = (
            existing_reasons
            .where(existing_reasons.eq(""), existing_reasons + "; ")
            + reason
        )

    # Step 7: Check missing product names.
    add_rejection_reason(
        df["Product"].isna(),
        "Missing product"
    )

    # Step 8: Check missing categories.
    add_rejection_reason(
        df["Category"].isna(),
        "Missing category"
    )

    # Step 9: Check invalid dates.
    add_rejection_reason(
        df["Date"].isna(),
        "Invalid or missing date"
    )

    # Step 10: Check invalid quantity.
    add_rejection_reason(
        df["Quantity"].isna(),
        "Invalid or missing quantity"
    )

    add_rejection_reason(
        df["Quantity"].notna() & (df["Quantity"] <= 0),
        "Quantity must be greater than zero"
    )

    # Step 11: Check invalid unit price.
    add_rejection_reason(
        df["Unit Price"].isna(),
        "Invalid or missing unit price"
    )

    add_rejection_reason(
        df["Unit Price"].notna() & (df["Unit Price"] < 0),
        "Unit price cannot be negative"
    )

    # Step 12: Separate valid and rejected records.
    invalid_mask = rejection_reasons.ne("")

    valid_df = df.loc[~invalid_mask].copy()

    rejected_df = df.loc[invalid_mask].copy()

    # Step 13: Attach rejection reasons.
    rejected_df["Rejection Reason"] = (
        rejection_reasons.loc[invalid_mask]
    )

    return valid_df, rejected_df
