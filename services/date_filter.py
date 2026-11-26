
import pandas as pd


def filter_by_date_range(
    df: pd.DataFrame,
    start_date: str,
    end_date: str
) -> pd.DataFrame:
    """
    Filter sales transactions within a specified date range.

    Args:
        df: Sales transaction DataFrame.
        start_date: Beginning of the date range (inclusive).
        end_date: End of the date range (inclusive).

    Returns:
        Filtered DataFrame.
    """
    # Validate required column
    if "Date" not in df.columns:
        raise ValueError("Missing required column: Date")

    # Convert input dates into pandas datetime objects
    try:
        start = pd.to_datetime(start_date, errors="raise")
        end = pd.to_datetime(end_date, errors="raise")
    except (ValueError, TypeError) as error:
        raise ValueError("Invalid start date or end date.") from error

    # Validate date range
    if start > end:
        raise ValueError(
            "Start date cannot be later than end date."
        )

    # Handle empty DataFrame
    if df.empty:
        return df.copy()

    # Create a copy to avoid modifying original DataFrame
    result_df = df.copy()

    # Convert Date column to datetime
    result_df["Date"] = pd.to_datetime(
        result_df["Date"],
        errors="coerce"
    )

    # Filter records using inclusive date boundaries
    filtered_df = result_df.loc[
        result_df["Date"].between(
            start,
            end,
            inclusive="both"
        )
    ].copy()

    return filtered_df.reset_index(drop=True)
