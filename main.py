
from config.settings import SALES_DIR
from services.file_reader import (
    discover_excel_files,
    read_excel_files
)
from services.data_validator import validate_sales_data
from services.data_processor import (
    calculate_transaction_sales,
    generate_product_summary,
    generate_category_summary,
    identify_best_selling_products
)
from services.date_filter import filter_by_date_range


def main():
    """Application entry point."""
    try:
        # Step 1: Discover Excel files
        excel_files = discover_excel_files(SALES_DIR)

        if not excel_files:
            print("No Excel files found.")
            return

        print(f"Found {len(excel_files)} Excel files.")

        # Step 2: Read and combine Excel files
        combined_df = read_excel_files(excel_files)

        print(f"Total records loaded: {len(combined_df)}")

        # Step 3: Validate transactions
        valid_df, rejected_df = validate_sales_data(combined_df)

        print("\nData Validation Summary")
        print("-----------------------")
        print(f"Valid transactions: {len(valid_df)}")
        print(f"Rejected transactions: {len(rejected_df)}")

        if valid_df.empty:
            print("\nNo valid transactions available.")
            return

        # Step 4: Ask for reporting period
        print("\nEnter Reporting Period")
        print("----------------------")

        start_date = input("Enter start date (YYYY-MM-DD): ").strip()
        end_date = input("Enter end date (YYYY-MM-DD): ").strip()

        # Step 5: Filter transactions
        filtered_df = filter_by_date_range(
            valid_df,
            start_date,
            end_date
        )

        print(f"\nTransactions within date range: {len(filtered_df)}")

        if filtered_df.empty:
            print("No transactions found in the selected date range.")
            return

        # Step 6: Calculate transaction sales
        sales_df = calculate_transaction_sales(filtered_df)

        # Step 7: Generate summaries
        product_summary = generate_product_summary(sales_df)
        category_summary = generate_category_summary(sales_df)

        best_selling_products = identify_best_selling_products(
            product_summary,
            top_n=5
        )

        # Step 8: Display results
        print("\nTransaction Sales")
        print("-----------------")
        print(sales_df.to_string(index=False))

        print("\nProduct Summary")
        print("---------------")
        print(product_summary.to_string(index=False))

        print("\nCategory Summary")
        print("----------------")
        print(category_summary.to_string(index=False))

        print("\nTop 5 Best-Selling Products")
        print("---------------------------")
        print(best_selling_products.to_string(index=False))

        if not rejected_df.empty:
            print("\nRejected Transactions")
            print("---------------------")
            print(
                rejected_df[
                    ["Product", "Rejection Reason"]
                ].to_string(index=False)
            )

    except (FileNotFoundError, NotADirectoryError) as error:
        print(f"Directory Error: {error}")

    except (RuntimeError, ValueError) as error:
        print(f"Application Error: {error}")


if __name__ == "__main__":
    main()
