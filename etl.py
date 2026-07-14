import pandas as pd

from utils.validation import (
    check_required_columns,
    check_null_values,
    check_duplicate_invoice,
    check_negative_quantity,
    check_negative_price,
    check_invalid_payment_mode,
    check_future_dates,
    check_customer_exists,
    check_product_exists
)

from logger import logger


def main():

    logger.info("ETL Started")

    sales_df = pd.read_csv("data/sales.csv")
    customers_df = pd.read_csv("data/customers.csv")
    products_df = pd.read_csv("data/products.csv")

    logger.info("CSV files loaded successfully.")

    required_columns = [
        "invoice_no",
        "customer_id",
        "product_id",
        "quantity",
        "unit_price",
        "discount",
        "tax",
        "total_amount",
        "payment_mode",
        "sale_date"
    ]

    validation_results = []

    # -----------------------------
    # Required Columns
    # -----------------------------
    status, _ = check_required_columns(
        sales_df,
        required_columns
    )

    validation_results.append(
        ("Required Columns", status)
    )

    # -----------------------------
    # Null Validation
    # -----------------------------
    status, _ = check_null_values(
        sales_df,
        required_columns
    )

    validation_results.append(
        ("Null Validation", status)
    )

    # -----------------------------
    # Duplicate Invoice
    # -----------------------------
    status, _ = check_duplicate_invoice(sales_df)

    validation_results.append(
        ("Duplicate Invoice", status)
    )

    # -----------------------------
    # Negative Quantity
    # -----------------------------
    status, _ = check_negative_quantity(sales_df)

    validation_results.append(
        ("Negative Quantity", status)
    )

    # -----------------------------
    # Negative Price
    # -----------------------------
    status, _ = check_negative_price(sales_df)

    validation_results.append(
        ("Negative Price", status)
    )

    # -----------------------------
    # Payment Mode
    # -----------------------------
    status, _ = check_invalid_payment_mode(sales_df)

    validation_results.append(
        ("Payment Mode", status)
    )

    # -----------------------------
    # Future Date
    # -----------------------------
    status, _ = check_future_dates(sales_df)

    validation_results.append(
        ("Future Date", status)
    )

    # -----------------------------
    # Customer Validation
    # -----------------------------
    status, _ = check_customer_exists(
        sales_df,
        customers_df
    )

    validation_results.append(
        ("Customer Validation", status)
    )

    # -----------------------------
    # Product Validation
    # -----------------------------
    status, _ = check_product_exists(
        sales_df,
        products_df
    )

    validation_results.append(
        ("Product Validation", status)
    )

    print("\nRetailIQ Validation Report\n")

    for validation, result in validation_results:

        print(
            f"{validation:<30} {'PASSED' if result else 'FAILED'}"
        )

    print("\nTotal Records :", len(sales_df))


if __name__ == "__main__":
    main()