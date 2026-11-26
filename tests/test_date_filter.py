
import pandas as pd
import pytest

from services.date_filter import filter_by_date_range


@pytest.fixture
def sample_sales_data():
    return pd.DataFrame({
        "Date": [
            "2026-01-01",
            "2026-01-15",
            "2026-02-01",
            "2026-03-01"
        ],
        "Product": [
            "Laptop",
            "Mouse",
            "Keyboard",
            "Monitor"
        ],
        "Total Sales": [
            90000,
            2500,
            3600,
            30000
        ]
    })


def test_filter_by_date_range(sample_sales_data):
    result = filter_by_date_range(
        sample_sales_data,
        "2026-01-01",
        "2026-02-01"
    )

    assert len(result) == 3


def test_start_date_is_inclusive(sample_sales_data):
    result = filter_by_date_range(
        sample_sales_data,
        "2026-01-01",
        "2026-01-15"
    )

    assert "Laptop" in result["Product"].values


def test_end_date_is_inclusive(sample_sales_data):
    result = filter_by_date_range(
        sample_sales_data,
        "2026-01-01",
        "2026-02-01"
    )

    assert "Keyboard" in result["Product"].values


def test_empty_dataframe():
    df = pd.DataFrame(columns=["Date", "Product"])

    result = filter_by_date_range(
        df,
        "2026-01-01",
        "2026-02-01"
    )

    assert result.empty


def test_missing_date_column():
    df = pd.DataFrame({
        "Product": ["Laptop"]
    })

    with pytest.raises(ValueError):
        filter_by_date_range(
            df,
            "2026-01-01",
            "2026-02-01"
        )


@pytest.mark.parametrize(
    "start_date,end_date",
    [
        ("invalid", "2026-02-01"),
        ("2026-01-01", "invalid")
    ]
)
def test_invalid_dates(start_date, end_date, sample_sales_data):
    with pytest.raises(ValueError):
        filter_by_date_range(
            sample_sales_data,
            start_date,
            end_date
        )


def test_start_date_after_end_date(sample_sales_data):
    with pytest.raises(ValueError):
        filter_by_date_range(
            sample_sales_data,
            "2026-03-01",
            "2026-01-01"
        )


def test_original_dataframe_not_modified(sample_sales_data):
    original_df = sample_sales_data.copy(deep=True)

    filter_by_date_range(
        sample_sales_data,
        "2026-01-01",
        "2026-02-01"
    )

    pd.testing.assert_frame_equal(
        sample_sales_data,
        original_df
    )
