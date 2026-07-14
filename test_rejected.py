from utils.audit import insert_rejected_record

insert_rejected_record(
    invoice_no="INV999999",
    customer_id=999,
    product_id=999,
    error_type="Foreign Key",
    error_message="Customer does not exist"
)

print("Rejected Record Inserted")