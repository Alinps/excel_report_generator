
import pandas as pd
import pytest

from services.data_validator import (
    normalize_column_names,
    validate_required_columns,
    validate_sales_data
)


@pytest.fixture
def sample_sales_data():
    """Provide sample sales transactions."""

    return pd.DataFrame({
        "Date": [
            "01-01-2026",
            "invalid",
            "03-01-2026",
            "04-01-2026",
            "05-01-2026"
        ],
        "Product": [
            "Laptop",
            "Mouse",
            "Keyboard",
            "Monitor",
            None
        ],
        "Category": [
            "Electronics",
            "Accessories",
            "Accessories",
            "Electronics",
            "Electronics"
        ],
        "Quantity": [2, 5, -3, 2, 1],
        "Unit Price": [45000, 500, 1200, 15000, 20000]
    })


def test_normalize_column_names():
    """Test column name normalization."""

    df = pd.DataFrame(columns=[
        " DATE ",
        "PRODUCT",
        "Category",
        "Quantity ",
        "Unit Price"
    ])

    result = normalize_column_names(df)

    assert list(result.columns) == [
        "Date",
        "Product",
        "Category",
        "Quantity",
        "Unit Price"
    ]


def test_missing_required_columns():
    """Test missing required column detection."""

    df = pd.DataFrame({
        "Date": ["01-01-2026"],
        "Product": ["Laptop"]
    })

    with pytest.raises(ValueError):
        validate_required_columns(df)


def test_valid_and_rejected_records(sample_sales_data):
    """Test separation of valid and rejected records."""

    valid_df, rejected_df = validate_sales_data(
        sample_sales_data
    )

    assert len(valid_df) == 2
    assert len(rejected_df) == 3

    assert "Rejection Reason" in rejected_df.columns

    assert valid_df["Product"].notna().all()


def test_invalid_date_is_rejected(sample_sales_data):
    """Test invalid date detection."""

    _, rejected_df = validate_sales_data(
        sample_sales_data
    )

    assert rejected_df["Rejection Reason"].str.contains(
        "Invalid or missing date"
    ).any()


def test_negative_quantity_is_rejected(sample_sales_data):
    """Test negative quantity detection."""

    _, rejected_df = validate_sales_data(
        sample_sales_data
    )

    assert rejected_df["Rejection Reason"].str.contains(
        "Quantity must be greater than zero"
    ).any()


def test_original_dataframe_is_not_modified(sample_sales_data):
    """Ensure validation does not modify the input DataFrame."""

    original_df = sample_sales_data.copy(deep=True)

    validate_sales_data(sample_sales_data)

    pd.testing.assert_frame_equal(
        sample_sales_data,
        original_df
    )


def test_empty_dataframe():
    """Test empty input handling."""

    with pytest.raises(ValueError):
        validate_sales_data(pd.DataFrame())
