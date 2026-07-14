import streamlit as st

from pages.dashboard import dashboard_page
from pages.audit import audit_page
from pages.rejected import rejected_page

st.set_page_config(
    page_title="RetailIQ ETL Dashboard",
    page_icon="📊",
    layout="wide"
)

st.sidebar.title("RetailIQ")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Audit Log",
        "Rejected Records"
    ]
)

if page == "Dashboard":
    dashboard_page()

elif page == "Audit Log":
    audit_page()

elif page == "Rejected Records":
    rejected_page()