import streamlit as st
import psycopg2

from config import DB_CONFIG


# ------------------------------------
# Database Helper
# ------------------------------------

def get_count(table_name):

    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        port=DB_CONFIG["port"]
    )

    cur = conn.cursor()

    cur.execute(
        f"SELECT COUNT(*) FROM {table_name}"
    )

    count = cur.fetchone()[0]

    cur.close()
    conn.close()

    return count


# ------------------------------------
# Dashboard
# ------------------------------------

def dashboard_page():

    st.title("📊 RetailIQ ETL Dashboard")

    customers = get_count("customers")
    products = get_count("products")
    sales = get_count("sales")
    rejected = get_count("rejected_records")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric(
        "Customers",
        customers
    )

    col2.metric(
        "Products",
        products
    )

    col3.metric(
        "Sales",
        sales
    )

    col4.metric(
        "Rejected",
        rejected
    )

    st.markdown("---")

    st.info(
        "Version 2 Upload Pipeline coming next..."
    )