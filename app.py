import subprocess
import streamlit as st
import psycopg2
import plotly.express as px

from config import DB_CONFIG
from queries import execute_query

# ----------------------------------------------------
# Page Configuration
# ----------------------------------------------------

st.set_page_config(
    page_title="RetailIQ ETL Dashboard",
    page_icon="📊",
    layout="wide"
)

# ----------------------------------------------------
# Sidebar
# ----------------------------------------------------

st.sidebar.title("RetailIQ")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Audit Log",
        "Rejected Records"
    ]
)

# ----------------------------------------------------
# Database Helper
# ----------------------------------------------------

def get_count(table_name):

    conn = psycopg2.connect(
        host=DB_CONFIG["host"],
        database=DB_CONFIG["database"],
        user=DB_CONFIG["user"],
        password=DB_CONFIG["password"],
        port=DB_CONFIG["port"]
    )

    cur = conn.cursor()

    cur.execute(f"SELECT COUNT(*) FROM {table_name}")

    count = cur.fetchone()[0]

    cur.close()
    conn.close()

    return count


# ====================================================
# DASHBOARD
# ====================================================

if page == "Dashboard":

    st.title("📊 RetailIQ ETL Dashboard")

    customers = get_count("customers")
    products = get_count("products")
    sales = get_count("sales")
    rejected = get_count("rejected_records")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Customers", customers)
    col2.metric("Products", products)
    col3.metric("Sales", sales)
    col4.metric("Rejected", rejected)

    st.markdown("---")

    # ------------------------------------------------
    # Run ETL Button
    # ------------------------------------------------

    if st.button("▶ Run ETL Pipeline"):

        with st.spinner("Running ETL Pipeline..."):

            result = subprocess.run(
                ["python", "etl.py"],
                capture_output=True,
                text=True
            )

        if result.returncode == 0:

            st.success("ETL Pipeline Completed Successfully!")

            st.text(result.stdout)

            st.rerun()

        else:

            st.error("ETL Pipeline Failed!")

            st.text(result.stderr)

    st.markdown("---")

    # ------------------------------------------------
    # Sales by Payment Mode
    # ------------------------------------------------

    st.subheader("💳 Sales by Payment Mode")

    query = """
    SELECT payment_mode,
           COUNT(*) AS total_sales
    FROM sales
    GROUP BY payment_mode
    ORDER BY total_sales DESC;
    """

    df = execute_query(query)

    fig = px.pie(
        df,
        values="total_sales",
        names="payment_mode",
        title="Sales by Payment Mode"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ------------------------------------------------
    # Top Products
    # ------------------------------------------------

    st.subheader("🏆 Top 10 Products")

    query = """
    SELECT
        product_id,
        COUNT(*) AS total_sales
    FROM sales
    GROUP BY product_id
    ORDER BY total_sales DESC
    LIMIT 10;
    """

    df = execute_query(query)

    fig = px.bar(
        df,
        x="product_id",
        y="total_sales",
        title="Top 10 Products"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ------------------------------------------------
    # Sales by Month
    # ------------------------------------------------

    st.subheader("📈 Monthly Sales Trend")

    query = """
    SELECT
        TO_CHAR(sale_date,'YYYY-MM') AS month,
        SUM(total_amount) AS total_sales
    FROM sales
    GROUP BY month
    ORDER BY month;
    """

    df = execute_query(query)

    fig = px.line(
        df,
        x="month",
        y="total_sales",
        markers=True,
        title="Monthly Sales"
    )

    st.plotly_chart(fig, use_container_width=True)

    st.markdown("---")

    # ------------------------------------------------
    # Top Customers
    # ------------------------------------------------

    st.subheader("🏆 Top 10 Customers")

    query = """
    SELECT
        customer_id,
        SUM(total_amount) AS total_sales
    FROM sales
    GROUP BY customer_id
    ORDER BY total_sales DESC
    LIMIT 10;
    """

    df = execute_query(query)

    fig = px.bar(
        df,
        x="customer_id",
        y="total_sales",
        title="Top Customers"
    )

    st.plotly_chart(fig, use_container_width=True)

# ====================================================
# AUDIT LOG
# ====================================================

elif page == "Audit Log":

    st.title("📋 Audit Log")

    query = """
    SELECT *
    FROM audit_log
    ORDER BY log_id DESC;
    """

    df = execute_query(query)

    st.dataframe(
        df,
        use_container_width=True
    )

# ====================================================
# REJECTED RECORDS
# ====================================================

elif page == "Rejected Records":

    st.title("❌ Rejected Records")

    query = """
    SELECT *
    FROM rejected_records
    ORDER BY reject_id DESC;
    """

    df = execute_query(query)

    st.dataframe(
        df,
        use_container_width=True
    )