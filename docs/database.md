# Database ER Diagram

```text
customers
----------
customer_id (PK)
customer_name
gender
city
state
customer_type
registration_date

products
---------
product_id (PK)
product_name
category
brand
unit_price

sales
------
invoice_no (PK)
customer_id (FK)
product_id (FK)
quantity
unit_price
discount
tax
total_amount
payment_mode
sale_date

audit_log
---------
log_id (PK)
file_name
total_records
success_records
rejected_records
status
load_time

rejected_records
----------------
reject_id (PK)
invoice_no
customer_id
product_id
error_type
error_message
rejected_at
```