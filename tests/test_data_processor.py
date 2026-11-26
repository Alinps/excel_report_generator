
import pandas as pd
import pytest

from services.data_processor import calculate_transaction_sales
from services.data_processor import (
    calculate_transaction_sales,
    generate_product_summary,identify_best_selling_products
)


def test_calculate_transaction_sales():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard"],
        "Quantity": [2, 5, 3],
        "Unit Price": [45000, 500, 1200]
    })

    result = calculate_transaction_sales(df)

    assert result["Total Sales"].tolist() == [
        90000, 2500, 3600
    ]


def test_empty_dataframe():
    df = pd.DataFrame()

    result = calculate_transaction_sales(df)

    assert result.empty
    assert "Total Sales" in result.columns


def test_original_dataframe_is_not_modified():
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Quantity": [2],
        "Unit Price": [45000]
    })

    original_df = df.copy(deep=True)

    calculate_transaction_sales(df)

    pd.testing.assert_frame_equal(df, original_df)


def test_missing_required_columns():
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Quantity": [2]
    })

    with pytest.raises(ValueError):
        calculate_transaction_sales(df)




def test_generate_product_summary():
    df = pd.DataFrame({
        "Product": [
            "Laptop",
            "Mouse",
            "Laptop",
            "Keyboard",
            "Mouse"
        ],
        "Quantity": [2, 5, 1, 3, 10],
        "Total Sales": [
            90000,
            2500,
            45000,
            3600,
            5000
        ]
    })

    result = generate_product_summary(df)

    assert result["Product"].tolist() == [
        "Laptop",
        "Mouse",
        "Keyboard"
    ]

    assert result["Total Quantity Sold"].tolist() == [
        3, 15, 3
    ]

    assert result["Total Revenue"].tolist() == [
        135000, 7500, 3600
    ]


def test_product_summary_empty_dataframe():
    df = pd.DataFrame()

    result = generate_product_summary(df)

    assert result.empty
    assert list(result.columns) == [
        "Product",
        "Total Quantity Sold",
        "Total Revenue"
    ]


def test_product_summary_does_not_modify_original():
    df = pd.DataFrame({
        "Product": ["Laptop", "Laptop", "Mouse"],
        "Quantity": [2, 1, 5],
        "Total Sales": [90000, 45000, 2500]
    })

    original_df = df.copy(deep=True)

    generate_product_summary(df)

    pd.testing.assert_frame_equal(df, original_df)


def test_product_summary_missing_columns():
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Quantity": [2]
    })

    with pytest.raises(ValueError):
        generate_product_summary(df)




def test_identify_best_selling_products():
    df = pd.DataFrame({
        "Product": [
            "Laptop",
            "Mouse",
            "Keyboard",
            "Monitor",
            "Headphones"
        ],
        "Total Quantity Sold": [3, 15, 3, 8, 20],
        "Total Revenue": [135000, 7500, 3600, 120000, 10000]
    })

    result = identify_best_selling_products(df)

    assert result["Product"].tolist() == [
        "Headphones",
        "Mouse",
        "Monitor",
        "Laptop",
        "Keyboard"
    ]


def test_identify_top_three_products():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse", "Keyboard", "Monitor"],
        "Total Quantity Sold": [3, 15, 8, 20],
        "Total Revenue": [135000, 7500, 3600, 120000]
    })

    result = identify_best_selling_products(df, top_n=3)

    assert len(result) == 3
    assert result["Product"].tolist() == [
        "Monitor",
        "Mouse",
        "Keyboard"
    ]


def test_equal_quantity_sorted_by_revenue():
    df = pd.DataFrame({
        "Product": ["Laptop", "Keyboard", "Mouse"],
        "Total Quantity Sold": [5, 5, 10],
        "Total Revenue": [100000, 5000, 7000]
    })

    result = identify_best_selling_products(df)

    assert result["Product"].tolist() == [
        "Mouse",
        "Laptop",
        "Keyboard"
    ]


def test_empty_product_summary():
    df = pd.DataFrame(columns=[
        "Product",
        "Total Quantity Sold",
        "Total Revenue"
    ])

    result = identify_best_selling_products(df)

    assert result.empty


def test_original_dataframe_is_not_modified():
    df = pd.DataFrame({
        "Product": ["Laptop", "Mouse"],
        "Total Quantity Sold": [3, 15],
        "Total Revenue": [135000, 7500]
    })

    original_df = df.copy(deep=True)

    identify_best_selling_products(df)

    pd.testing.assert_frame_equal(df, original_df)


@pytest.mark.parametrize("top_n", [0, -1, -5])
def test_invalid_top_n(top_n):
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Total Quantity Sold": [3],
        "Total Revenue": [135000]
    })

    with pytest.raises(ValueError):
        identify_best_selling_products(df, top_n=top_n)


def test_missing_required_columns():
    df = pd.DataFrame({
        "Product": ["Laptop"],
        "Total Quantity Sold": [3]
    })

    with pytest.raises(ValueError):
        identify_best_selling_products(df)
