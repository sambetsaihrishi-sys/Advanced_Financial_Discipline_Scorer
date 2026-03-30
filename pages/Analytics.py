import streamlit as st
import pandas as pd
from database import fetch_data

# ---------------- LOGIN CHECK ----------------
if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

user_id = st.session_state.user[0]

st.set_page_config(layout="wide")

st.title("📊 Financial Analytics")
st.markdown("### Detailed Financial History")
st.markdown("---")

# ---------------- FETCH DATA ----------------
data = fetch_data(user_id)

if not data:
    st.info("No financial data found. Please add data first.")

else:
    df = pd.DataFrame(data, columns=[
        "ID", "User ID", "Income", "Expenses",
        "Savings", "Debt", "Score", "Category"
    ])

    # Remove technical columns
    df_display = df.drop(columns=["ID", "User ID"])

    # ---------------- TABLE ----------------
    st.subheader("📄 Financial Records")
    st.dataframe(df_display, use_container_width=True)

    st.markdown("---")

    # ---------------- SAVINGS TREND ----------------
    st.subheader("📈 Savings Trend")
    st.line_chart(df["Savings"])

    st.markdown("---")

    # ---------------- INCOME VS EXPENSES ----------------
    st.subheader("📊 Income vs Expenses")
    chart_df = df[["Income", "Expenses"]]
    st.bar_chart(chart_df)

    st.markdown("---")

    # ---------------- MONTHLY GROWTH ----------------
    st.subheader("📈 Monthly Growth Analysis")

    income_growth = df["Income"].pct_change().mean() * 100
    savings_growth = df["Savings"].pct_change().mean() * 100

    st.write(f"Average Income Growth: {round(income_growth, 2)}%")
    st.write(f"Average Savings Growth: {round(savings_growth, 2)}%")

    st.markdown("---")

    # ---------------- SUMMARY ----------------
    avg_score = round(df["Score"].mean(), 2)
    total_savings = df["Savings"].sum()

    col1, col2 = st.columns(2)

    with col1:
        st.metric("📊 Average Score", avg_score)

    with col2:
        st.metric("💰 Total Savings", f"₹{total_savings}")

    st.markdown("---")

    # ---------------- BACK BUTTON ----------------
    if st.button("⬅ Back to Dashboard"):
        st.switch_page("pages/Dashboard.py")