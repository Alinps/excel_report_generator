
import pandas as pd

from config.settings import SALES_DIR


def create_sample_data():
    """Create sample monthly sales workbooks."""

    SALES_DIR.mkdir(parents=True, exist_ok=True)

    january = pd.DataFrame({
        "Date": [
            "01-01-2026",
            "02-01-2026",
            "03-01-2026"
        ],
        "Product": [
            "Laptop",
            "Mouse",
            "Keyboard"
        ],
        "Category": [
            "Electronics",
            "Accessories",
            "Accessories"
        ],
        "Quantity": [2, 5, 3],
        "Unit Price": [45000, 500, 1200]
    })

    february = pd.DataFrame({
        "Date": [
            "01-02-2026",
            "02-02-2026"
        ],
        "Product": [
            "Laptop",
            "Monitor"
        ],
        "Category": [
            "Electronics",
            "Electronics"
        ],
        "Quantity": [1, 2],
        "Unit Price": [45000, 15000]
    })


    march = pd.DataFrame({
    "Date": [
        "01-03-2026",
        "02-03-2026"
    ],
    "Product": [
        "Monitor",
        "Mouse"
    ],
    "Category": [
        "Electronics",
        "Accessories"
    ],
    "Quantity": [2, 10],
    "Unit Price": [15000, 500]
})

    march.to_excel(
        SALES_DIR / "march.xlsx",
        index=False
    )

    january.to_excel(
        SALES_DIR / "january.xlsx",
        index=False
    )

    february.to_excel(
        SALES_DIR / "february.xlsx",
        index=False
    )


if __name__ == "__main__":
    create_sample_data()
