import pandas as pd
from datetime import datetime


def validate_sales_data(sales_df, customers_df, products_df):

    rejected = []

    valid_df = sales_df.copy()

    # ----------------------------------------
    # Required Columns
    # ----------------------------------------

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

    missing_columns = [
        col for col in required_columns
        if col not in valid_df.columns
    ]

    if missing_columns:
        raise Exception(
            f"Missing Required Columns : {missing_columns}"
        )

    # ----------------------------------------
    # Null Validation
    # ----------------------------------------

    null_mask = valid_df[required_columns].isnull().any(axis=1)

    for _, row in valid_df[null_mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "NULL",
            "error_message": "Null values found"
        })

    valid_df = valid_df[~null_mask]

    # ----------------------------------------
    # Duplicate Invoice
    # ----------------------------------------

    duplicate_mask = valid_df.duplicated(
        subset=["invoice_no"],
        keep=False
    )

    for _, row in valid_df[duplicate_mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Duplicate Invoice",
            "error_message": "Duplicate invoice number"
        })

    valid_df = valid_df[~duplicate_mask]

    # ----------------------------------------
    # Negative Quantity
    # ----------------------------------------

    mask = valid_df["quantity"] <= 0

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Negative Quantity",
            "error_message": "Quantity must be greater than zero"
        })

    valid_df = valid_df[~mask]

    # ----------------------------------------
    # Negative Price
    # ----------------------------------------

    mask = valid_df["unit_price"] <= 0

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Negative Price",
            "error_message": "Unit price must be greater than zero"
        })

    valid_df = valid_df[~mask]

    # ----------------------------------------
    # Payment Mode
    # ----------------------------------------

    valid_payment_modes = [
        "Cash",
        "UPI",
        "Credit Card",
        "Debit Card",
        "Net Banking"
    ]

    mask = ~valid_df["payment_mode"].isin(valid_payment_modes)

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Payment Mode",
            "error_message": "Invalid payment mode"
        })

    valid_df = valid_df[~mask]

    # ----------------------------------------
    # Future Date
    # ----------------------------------------

    today = pd.Timestamp.today().normalize()

    valid_df["sale_date"] = pd.to_datetime(
        valid_df["sale_date"]
    )

    mask = valid_df["sale_date"] > today

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Future Date",
            "error_message": "Sale date is in the future"
        })

    valid_df = valid_df[~mask]

    # ----------------------------------------
    # Customer Validation
    # ----------------------------------------

    customer_ids = set(customers_df["customer_id"])

    mask = ~valid_df["customer_id"].isin(customer_ids)

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Customer",
            "error_message": "Customer not found"
        })

    valid_df = valid_df[~mask]

    # ----------------------------------------
    # Product Validation
    # ----------------------------------------

    product_ids = set(products_df["product_id"])

    mask = ~valid_df["product_id"].isin(product_ids)

    for _, row in valid_df[mask].iterrows():

        rejected.append({
            "invoice_no": row["invoice_no"],
            "customer_id": row["customer_id"],
            "product_id": row["product_id"],
            "error_type": "Product",
            "error_message": "Product not found"
        })

    valid_df = valid_df[~mask]

    rejected_df = pd.DataFrame(rejected)

    return valid_df, rejected_df