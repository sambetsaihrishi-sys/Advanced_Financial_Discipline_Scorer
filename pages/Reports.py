import streamlit as st
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.platypus import Table
from reportlab.lib.styles import getSampleStyleSheet
from database import fetch_data

if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

user_id = st.session_state.user[0]

st.title("📄 Generate Financial Report")

data = fetch_data(user_id)

if not data:
    st.info("No financial data available.")
else:
    if st.button("Generate PDF Report"):
        file_path = "financial_report.pdf"
        doc = SimpleDocTemplate(file_path, pagesize=letter)
        elements = []

        styles = getSampleStyleSheet()
        elements.append(Paragraph("Financial Performance Report", styles["Heading1"]))
        elements.append(Spacer(1, 12))

        table_data = [["Income", "Expenses", "Savings", "Debt", "Score", "Category"]]

        for row in data:
            table_data.append(row[2:])

        table = Table(table_data)
        elements.append(table)

        doc.build(elements)

        with open(file_path, "rb") as f:
            st.download_button("Download Report", f, file_name="Financial_Report.pdf")