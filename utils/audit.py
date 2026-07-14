from database import get_connection


def insert_audit_log(
    file_name,
    total_records,
    success_records,
    rejected_records,
    status
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO audit_log
        (
            file_name,
            total_records,
            success_records,
            rejected_records,
            status
        )
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            file_name,
            total_records,
            success_records,
            rejected_records,
            status
        )
    )

    conn.commit()
    cursor.close()
    conn.close()


def insert_rejected_record(
    invoice_no,
    customer_id,
    product_id,
    error_type,
    error_message
):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO rejected_records
        (
            invoice_no,
            customer_id,
            product_id,
            error_type,
            error_message
        )
        VALUES (%s,%s,%s,%s,%s)
        """,
        (
            invoice_no,
            customer_id,
            product_id,
            error_type,
            error_message
        )
    )

    conn.commit()
    cursor.close()
    conn.close()