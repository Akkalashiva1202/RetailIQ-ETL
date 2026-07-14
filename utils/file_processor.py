import os
import shutil
import pandas as pd

from logger import logger

from utils.validator_engine import validate_sales_data
from utils.loader import load_dataframe
from utils.audit import (
    insert_audit_log,
    insert_rejected_record
)
from utils.report_utils import save_report


def process_file(file_path, customers_df, products_df):

    file_name = os.path.basename(file_path)
    base_name = os.path.splitext(file_name)[0]

    logger.info(f"Processing {file_name}")

    print(f"\nProcessing : {file_name}")

    try:

        # -------------------------
        # Read CSV
        # -------------------------

        sales_df = pd.read_csv(file_path)

        print(f"Records Found : {len(sales_df)}")

        # -------------------------
        # Validation
        # -------------------------

        valid_df, rejected_df = validate_sales_data(
            sales_df,
            customers_df,
            products_df
        )

        # -------------------------
        # Reports
        # -------------------------

        save_report(
            valid_df,
            f"{base_name}_valid.csv"
        )

        save_report(
            rejected_df,
            f"{base_name}_rejected.csv"
        )

        # -------------------------
        # Load Valid Records
        # -------------------------

        if not valid_df.empty:

            load_dataframe(
                valid_df,
                "sales"
            )

        # -------------------------
        # Load Rejected Records
        # -------------------------

        if not rejected_df.empty:

            for _, row in rejected_df.iterrows():

                insert_rejected_record(
                    invoice_no=row["invoice_no"],
                    customer_id=row["customer_id"],
                    product_id=row["product_id"],
                    error_type=row["error_type"],
                    error_message=row["error_message"]
                )

        # -------------------------
        # Audit
        # -------------------------

        insert_audit_log(
            file_name=file_name,
            total_records=len(sales_df),
            success_records=len(valid_df),
            rejected_records=len(rejected_df),
            status="SUCCESS"
        )

        # -------------------------
        # Archive
        # -------------------------

        shutil.move(
            file_path,
            os.path.join(
                "archive",
                file_name
            )
        )

        print(f"✅ {file_name} processed successfully.")

        logger.info(f"{file_name} completed.")

    except Exception as e:

        logger.error(str(e))

        print(f"❌ {file_name} Failed")

        print(e)

        insert_audit_log(
            file_name=file_name,
            total_records=0,
            success_records=0,
            rejected_records=0,
            status="FAILED"
        )

        shutil.move(
            file_path,
            os.path.join(
                "rejected",
                file_name
            )
        )