import os
import pandas as pd

from logger import logger
from utils.file_processor import process_file


def main():

    logger.info("RetailIQ Version 2 Started")

    incoming_folder = "incoming"

    customers_df = pd.read_csv(
        "data/customers.csv"
    )

    products_df = pd.read_csv(
        "data/products.csv"
    )

    csv_files = [
        os.path.join(
            incoming_folder,
            file
        )
        for file in os.listdir(incoming_folder)
        if file.endswith(".csv")
    ]

    if len(csv_files) == 0:

        print("\nNo CSV files found in incoming folder.")

        logger.info("No CSV files found.")

        return

    print("\n===================================")
    print("RetailIQ Version 2")
    print("===================================")

    for file_path in csv_files:

        process_file(
            file_path,
            customers_df,
            products_df
        )

    print("\n===================================")
    print("All files processed successfully.")
    print("===================================")

    logger.info("RetailIQ Version 2 Completed")


if __name__ == "__main__":

    main()