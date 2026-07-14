import pandas as pd


def check_required_columns(df: pd.DataFrame, required_columns: list):
    """
    Checks whether all required columns are present in the dataframe.

    Parameters:
        df (pd.DataFrame): Input dataframe.
        required_columns (list): List of mandatory columns.

    Returns:
        tuple:
            bool -> True if all columns exist, otherwise False
            list -> Missing columns
    """

    missing_columns = [
        column for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        return False, missing_columns

    return True, []
def check_null_values(df: pd.DataFrame, required_columns: list):
    """
    Checks for null values in mandatory columns.

    Parameters:
        df (pd.DataFrame): Input dataframe.
        required_columns (list): Mandatory columns to validate.

    Returns:
        tuple:
            bool -> True if no nulls exist
            pd.DataFrame -> Rows containing null values
    """

    null_rows = df[df[required_columns].isnull().any(axis=1)]

    if not null_rows.empty:
        return False, null_rows

    return True, pd.DataFrame()
def check_duplicate_invoice(df: pd.DataFrame):
    """
    Checks for duplicate invoice numbers.

    Parameters:
        df (pd.DataFrame): Input dataframe.

    Returns:
        tuple:
            bool -> True if no duplicate invoices exist
            pd.DataFrame -> Duplicate invoice rows
    """

    duplicate_rows = df[df.duplicated(subset=["invoice_no"], keep=False)]

    if not duplicate_rows.empty:
        return False, duplicate_rows

    return True, pd.DataFrame()
def check_negative_quantity(df: pd.DataFrame):
    """
    Checks for invalid quantity values.

    Parameters:
        df (pd.DataFrame): Input dataframe.

    Returns:
        tuple:
            bool -> True if all quantities are valid
            pd.DataFrame -> Rows having invalid quantity
    """

    invalid_rows = df[df["quantity"] <= 0]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()
def check_negative_price(df: pd.DataFrame):
    """
    Checks for invalid unit prices.

    Parameters:
        df (pd.DataFrame): Input dataframe.

    Returns:
        tuple:
            bool -> True if all prices are valid
            pd.DataFrame -> Rows having invalid prices
    """

    invalid_rows = df[df["unit_price"] <= 0]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()
def check_invalid_payment_mode(df: pd.DataFrame):
    """
    Checks whether payment_mode contains only valid values.

    Parameters:
        df (pd.DataFrame): Input dataframe.

    Returns:
        tuple:
            bool -> True if all payment modes are valid
            pd.DataFrame -> Rows containing invalid payment modes
    """

    valid_payment_modes = [
        "Cash",
        "UPI",
        "Credit Card",
        "Debit Card",
        "Net Banking"
    ]

    invalid_rows = df[
        ~df["payment_mode"].isin(valid_payment_modes)
    ]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()
from datetime import datetime


def check_future_dates(df: pd.DataFrame):
    """
    Checks whether sale_date contains future dates.

    Parameters:
        df (pd.DataFrame): Input dataframe.

    Returns:
        tuple:
            bool -> True if no future dates exist
            pd.DataFrame -> Rows containing future dates
    """

    # Convert sale_date to datetime
    df["sale_date"] = pd.to_datetime(df["sale_date"], errors="coerce")

    today = pd.Timestamp.today().normalize()

    invalid_rows = df[df["sale_date"] > today]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()
def check_customer_exists(df: pd.DataFrame, customers_df: pd.DataFrame):
    """
    Checks whether customer_id exists in customers table.

    Parameters:
        df (pd.DataFrame): Sales dataframe.
        customers_df (pd.DataFrame): Customers dataframe.

    Returns:
        tuple:
            bool -> True if all customer_ids are valid
            pd.DataFrame -> Invalid customer rows
    """

    valid_customer_ids = customers_df["customer_id"]

    invalid_rows = df[
        ~df["customer_id"].isin(valid_customer_ids)
    ]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()
def check_product_exists(df: pd.DataFrame, products_df: pd.DataFrame):
    """
    Checks whether product_id exists in products table.

    Parameters:
        df (pd.DataFrame): Sales dataframe.
        products_df (pd.DataFrame): Products dataframe.

    Returns:
        tuple:
            bool -> True if all product_ids are valid
            pd.DataFrame -> Invalid product rows
    """

    valid_product_ids = products_df["product_id"]

    invalid_rows = df[
        ~df["product_id"].isin(valid_product_ids)
    ]

    if not invalid_rows.empty:
        return False, invalid_rows

    return True, pd.DataFrame()