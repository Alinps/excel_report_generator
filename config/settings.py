from pathlib import Path


# Project directory
BASE_DIR = Path(__file__).resolve().parent.parent

# Application directories
SALES_DIR = BASE_DIR / "sales"
REPORTS_DIR = BASE_DIR / "reports"
LOGS_DIR = BASE_DIR / "logs"

# Report configuration
REPORT_NAME = "consolidated_sales_report.xlsx"

# Expected Excel columns
REQUIRED_COLUMNS = [
    "Date",
    "Product",
    "Category",
    "Quantity",
    "Unit Price"
]