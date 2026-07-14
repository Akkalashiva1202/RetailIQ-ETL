from utils.audit import insert_audit_log

insert_audit_log(
    file_name="sales.csv",
    total_records=10000,
    success_records=10000,
    rejected_records=0,
    status="SUCCESS"
)

print("Audit Log Inserted Successfully")