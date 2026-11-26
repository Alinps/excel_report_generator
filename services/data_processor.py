
import pandas as pd


def calculate_transaction_sales(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Calculate total sales for each transaction.

    Args:
        df: Validated sales DataFrame.

    Returns:
        A copy of the DataFrame containing a Total Sales column.
    """
    if df.empty:
        result_df = df.copy()
        result_df["Total Sales"] = pd.Series(dtype="float64")
        return result_df

    required_columns = ["Quantity", "Unit Price"]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    result_df = df.copy()

    result_df["Total Sales"] = (
        result_df["Quantity"] * result_df["Unit Price"]
    )

    return result_df




def generate_product_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Generate product-wise sales summary.

    Args:
        df: DataFrame containing transaction sales.

    Returns:
        DataFrame containing product-wise quantity and revenue.
    """
    required_columns = ["Product", "Quantity", "Total Sales"]

    if df.empty:
        return pd.DataFrame(
            columns=[
                "Product",
                "Total Quantity Sold",
                "Total Revenue"
            ]
        )

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    summary_df = (
        df.groupby("Product", as_index=False)
        .agg({
            "Quantity": "sum",
            "Total Sales": "sum"
        })
        .rename(columns={
            "Quantity": "Total Quantity Sold",
            "Total Sales": "Total Revenue"
        })
        .sort_values(
            by="Total Revenue",
            ascending=False
        )
        .reset_index(drop=True)
    )

    return summary_df




def generate_category_summary(
    df: pd.DataFrame
) -> pd.DataFrame:
    """
    Generate category-wise sales summary.

    Args:
        df: DataFrame containing transaction sales.

    Returns:
        DataFrame containing category-wise quantity and revenue.
    """
    required_columns = [
        "Category",
        "Quantity",
        "Total Sales"
    ]

    if df.empty:
        return pd.DataFrame(
            columns=[
                "Category",
                "Total Quantity Sold",
                "Total Revenue"
            ]
        )

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    summary_df = (
        df.groupby("Category", as_index=False)
        .agg({
            "Quantity": "sum",
            "Total Sales": "sum"
        })
        .rename(columns={
            "Quantity": "Total Quantity Sold",
            "Total Sales": "Total Revenue"
        })
        .sort_values(
            by="Total Revenue",
            ascending=False
        )
        .reset_index(drop=True)
    )

    return summary_df





def identify_best_selling_products(
    product_summary: pd.DataFrame,
    top_n: int | None = None
) -> pd.DataFrame:
    """
    Identify best-selling products based on quantity sold.

    Args:
        product_summary: Product-wise sales summary.
        top_n: Maximum number of top products to return.
              If None, return all products.

    Returns:
        DataFrame containing best-selling products.
    """
    required_columns = [
        "Product",
        "Total Quantity Sold",
        "Total Revenue"
    ]

    if top_n is not None:
        if not isinstance(top_n, int) or isinstance(top_n, bool):
            raise ValueError("top_n must be a positive integer or None.")

        if top_n <= 0:
            raise ValueError("top_n must be greater than zero.")

    if product_summary.empty:
        return product_summary.copy()

    missing_columns = [
        column
        for column in required_columns
        if column not in product_summary.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    result_df = (
        product_summary
        .sort_values(
            by=["Total Quantity Sold", "Total Revenue"],
            ascending=[False, False]
        )
        .reset_index(drop=True)
    )

    if top_n is not None:
        result_df = result_df.head(top_n)

    return result_df
