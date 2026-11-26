# Excel Report Generator

A Python-based Excel Report Generator that consolidates monthly sales data from multiple Excel files, validates and cleans records, calculates sales revenue, generates sales summaries, and filters transactions based on a specified date range.

## Features

- **Excel File Discovery:** Automatically discovers `.xlsx` and `.xls` files from the sales directory.
- **Data Consolidation:** Reads multiple Excel files and combines them into a single Pandas DataFrame.
- **Data Validation:** Identifies missing, invalid, and incorrect transaction records.
- **Data Cleaning:** Normalizes column names, removes unnecessary whitespace, and converts data types.
- **Transaction Sales Calculation:** Calculates total sales using quantity multiplied by unit price.
- **Product Summary:** Calculates total quantity sold and revenue for each product.
- **Category Summary:** Calculates total quantity sold and revenue for each category.
- **Best-Selling Products:** Identifies top-selling products based on quantity sold.
- **Date Range Filtering:** Filters transactions using user-defined start and end dates.
- **Error Handling:** Handles invalid files, missing columns, incorrect values, and invalid date ranges.
- **Unit Testing:** Uses Pytest to verify application functionality.

## Technologies Used

- Python
- Pandas
- OpenPyXL
- xlrd
- Pytest

## Project Structure

```text
excel_report_generator/
│
├── config/
│   └── settings.py
│
├── services/
│   ├── __init__.py
│   ├── file_reader.py
│   ├── data_validator.py
│   ├── data_processor.py
│   ├── report_generator.py
│   └── date_filter.py
│
├── utils/
│   ├── __init__.py
│   └── logger.py
│
├── tests/
│   ├── __init__.py
│   ├── test_file_reader.py
│   ├── test_data_validator.py
│   ├── test_data_processor.py
│   └── test_date_filter.py
│
├── sales/
│   └── monthly_sales.xlsx
│
├── reports/
│
├── logs/
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Alinps/excel_report_generator
```

### 2. Navigate to the project directory

```bash
cd excel_report_generator
```

### 3. Create a virtual environment

```bash
python3 -m venv .venv
```

### 4. Activate the virtual environment

**Linux / Ubuntu:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## Dependencies

The project uses the following Python libraries:

```text
pandas
openpyxl
xlrd
pytest
```

## Input Excel File Format

Place monthly sales Excel files inside the `sales/` directory.

Each Excel file should contain the following columns:

| Column | Description | Example |
|---|---|---|
| Date | Transaction date | 2026-01-01 |
| Product | Product name | Laptop |
| Category | Product category | Electronics |
| Quantity | Number of units sold | 2 |
| Unit Price | Price per unit | 45000 |

Example:

| Date | Product | Category | Quantity | Unit Price |
|---|---|---|---:|---:|
| 2026-01-01 | Laptop | Electronics | 2 | 45000 |
| 2026-01-02 | Mouse | Accessories | 5 | 500 |
| 2026-01-03 | Keyboard | Accessories | 3 | 1200 |

Multiple monthly Excel files can be placed in the same directory.

## Running the Application

Execute the following command from the project root:

```bash
python main.py
```

The application will:

1. Discover Excel files in the sales directory.
2. Read and combine the available sales records.
3. Validate and clean transaction data.
4. Display the number of valid and rejected transactions.
5. Ask the user to enter a reporting date range.
6. Filter transactions based on the selected dates.
7. Calculate transaction-level revenue.
8. Generate product-wise and category-wise summaries.
9. Identify the top five best-selling products.
10. Display the processed results.

### Example Interaction

```text
Found 3 Excel files.
Total records loaded: 7

Data Validation Summary
-----------------------
Valid transactions: 7
Rejected transactions: 0

Enter Reporting Period
----------------------
Enter start date (YYYY-MM-DD): 2026-01-01
Enter end date (YYYY-MM-DD): 2026-02-28

Transactions within date range: 5
```

## Sales Calculation

Transaction revenue is calculated using:

```python
Total Sales = Quantity * Unit Price
```

### Product Summary

Groups transactions by product and calculates:

- Total Quantity Sold
- Total Revenue

### Category Summary

Groups transactions by category and calculates:

- Total Quantity Sold
- Total Revenue

### Best-Selling Products

Products are ranked using:

1. Total Quantity Sold (descending).
2. Total Revenue (descending) when quantities are equal.

## Running Tests

The project uses Pytest for automated testing.

Run all tests:

```bash
pytest -v
```

Run individual test modules:

```bash
pytest tests/test_file_reader.py -v

pytest tests/test_data_validator.py -v

pytest tests/test_data_processor.py -v

pytest tests/test_date_filter.py -v
```

## Error Handling

The application handles:

- Missing sales directory.
- Invalid Excel files.
- Empty input datasets.
- Missing required columns.
- Invalid dates.
- Missing product or category names.
- Invalid quantities and unit prices.
- Invalid date ranges.
- Missing required DataFrame columns.

Invalid transaction records are separated from valid records, with rejection reasons provided for inspection.

## Future Enhancements

- Generate formatted Excel reports with multiple worksheets.
- Add charts and visualizations.
- Export rejected transactions into a separate worksheet.
- Add command-line arguments for date selection.
- Improve logging and application monitoring.
- Add report formatting, filters, and conditional formatting.

## License

This project is developed for educational purposes and can be extended for real-world sales reporting applications.
