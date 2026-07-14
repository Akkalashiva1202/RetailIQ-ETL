import pandas as pd

from logger import logger

from utils.validator_engine import validate_sales_data
from utils.loader import load_dataframe
from utils.audit import (
    insert_audit_log,
    insert_rejected_record
)
from utils.report_utils import save_report


def main():

    try:

        logger.info("ETL Started")

        sales_df = pd.read_csv("data/sales.csv")
        customers_df = pd.read_csv("data/customers.csv")
        products_df = pd.read_csv("data/products.csv")

        logger.info("CSV files loaded successfully.")

        # ---------------------------------------
        # Validation Engine
        # ---------------------------------------

        valid_sales_df, rejected_df = validate_sales_data(
            sales_df,
            customers_df,
            products_df
        )

        # ---------------------------------------
        # Save Reports
        # ---------------------------------------

        save_report(
            valid_sales_df,
            "valid_sales.csv"
        )

        save_report(
            rejected_df,
            "rejected_records.csv"
        )

        print("\n======================================")
        print("RetailIQ Validation Summary")
        print("======================================")

        print(f"Total Records    : {len(sales_df)}")
        print(f"Valid Records    : {len(valid_sales_df)}")
        print(f"Rejected Records : {len(rejected_df)}")

        # ---------------------------------------
        # Load Valid Records
        # ---------------------------------------

        if len(valid_sales_df) > 0:

            load_dataframe(
                valid_sales_df,
                "sales"
            )

            print("✅ Valid records loaded into sales table.")

        # ---------------------------------------
        # Load Rejected Records
        # ---------------------------------------

        if len(rejected_df) > 0:

            for _, row in rejected_df.iterrows():

                insert_rejected_record(
                    invoice_no=row["invoice_no"],
                    customer_id=row["customer_id"],
                    product_id=row["product_id"],
                    error_type=row["error_type"],
                    error_message=row["error_message"]
                )

            print("✅ Rejected records inserted.")

        # ---------------------------------------
        # Audit Log
        # ---------------------------------------

        insert_audit_log(
            file_name="sales.csv",
            total_records=len(sales_df),
            success_records=len(valid_sales_df),
            rejected_records=len(rejected_df),
            status="SUCCESS"
        )

        logger.info("Audit Log Inserted Successfully")

        print("\n✅ ETL Completed Successfully")

    except Exception as e:

        logger.error(str(e))

        insert_audit_log(
            file_name="sales.csv",
            total_records=0,
            success_records=0,
            rejected_records=0,
            status="FAILED"
        )

        print("\n❌ ETL Failed")
        print(e)


if __name__ == "__main__":
    main()