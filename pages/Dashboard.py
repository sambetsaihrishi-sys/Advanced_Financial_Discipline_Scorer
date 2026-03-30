import streamlit as st
from database import insert_data, fetch_user_financial_data, delete_user_data
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# ---------------- LOGIN CHECK ----------------
if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

user_id = st.session_state.user[0]

st.set_page_config(layout="wide")

st.markdown("""
<h1 style='text-align:center;
background: linear-gradient(90deg,#00ADB5,#6BCB77);
padding:20px;
border-radius:12px;
color:white;'>
📊 Financial Discipline Dashboard
</h1>
""", unsafe_allow_html=True)
st.markdown("### Manage Your Financial Discipline")

st.markdown("---")

# ---------------- FETCH EXISTING DATA ----------------
data = fetch_user_financial_data(user_id)

if data:
    income, expenses, savings, debt = data
else:
    income = expenses = savings = debt = 0

# ---------------- KPI CARDS ----------------
st.markdown("""
<style>
.card {
background-color:#2A2A40;
padding:20px;
border-radius:15px;
text-align:center;
box-shadow:0px 4px 10px rgba(0,0,0,0.4);
}

.card-title{
font-size:18px;
color:#BBBBBB;
}

.card-value{
font-size:30px;
font-weight:bold;
}
</style>
""", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"""
<div class='card'>
<div class='card-title'>Income</div>
<div class='card-value'>₹{income}</div>
</div>
""", unsafe_allow_html=True)

col2.markdown(f"""
<div class='card'>
<div class='card-title'>Expenses</div>
<div class='card-value'>₹{expenses}</div>
</div>
""", unsafe_allow_html=True)

col3.markdown(f"""
<div class='card'>
<div class='card-title'>Savings</div>
<div class='card-value'>₹{savings}</div>
</div>
""", unsafe_allow_html=True)

col4.markdown(f"""
<div class='card'>
<div class='card-title'>Debt</div>
<div class='card-value'>₹{debt}</div>
</div>
""", unsafe_allow_html=True)

st.markdown("---")
# ---------------- FINANCIAL HEALTH RADAR ----------------
st.subheader("📊 Financial Health Radar")

radar = go.Figure()

radar.add_trace(go.Scatterpolar(
    r=[income, savings, expenses, debt],
    theta=['Income','Savings','Expenses','Debt'],
    fill='toself'
))

radar.update_layout(
    polar=dict(radialaxis=dict(visible=True)),
)

st.plotly_chart(radar,width="stretch")

# ---------------- FINANCIAL DISTRIBUTION CHART ----------------
st.subheader("📈 Financial Distribution")

chart_data = pd.DataFrame({
    "Category": ["Expenses", "Savings", "Debt"],
    "Amount": [expenses, savings, debt]
})

fig = px.pie(
    chart_data,
    values="Amount",
    names="Category",
    title="Where Your Money Goes",
    hole=0.4
)

st.plotly_chart(fig,width="stretch")

st.markdown("---")

# ---------------- FINANCIAL DISCIPLINE SCORE GAUGE ----------------
st.subheader("🏆 Financial Discipline Score")

if income > 0:
    score = round((savings / income) * 100)
else:
    score = 0

gauge = go.Figure(go.Indicator(
    mode="gauge+number",
    value=score,
    title={'text': "Discipline Score"},
    gauge={
        'axis': {'range': [0, 100]},
        'bar': {'color': "#00ADB5"},
        'steps': [
            {'range': [0, 30], 'color': "#FF6B6B"},
            {'range': [30, 60], 'color': "#FFD93D"},
            {'range': [60, 100], 'color': "#6BCB77"}
        ],
    }
))

st.plotly_chart(gauge,width="stretch")

st.markdown("---")

# ---------------- PROFESSIONAL DATA ENTRY ----------------
st.subheader("✏️ Update Financial Details")

with st.form("finance_form"):

    col1, col2 = st.columns(2)

    with col1:
        new_income = st.number_input("Monthly Income (₹)", min_value=0.0, step=1000.0)
        new_expenses = st.number_input("Monthly Expenses (₹)", min_value=0.0, step=500.0)

    with col2:
        new_savings = st.number_input("Monthly Savings (₹)", min_value=0.0, step=500.0)
        new_debt = st.number_input("Total Debt (₹)", min_value=0.0, step=1000.0)

    submit = st.form_submit_button("💾 Save Financial Data")

    if submit:
        if new_income == 0:
            st.error("Income cannot be zero.")
        else:
            score = round((new_savings / new_income) * 100)

            if score >= 30:
                category = "Excellent"
            elif score >= 20:
                category = "Good"
            elif score >= 10:
                category = "Average"
            else:
                category = "Poor"

            insert_data(user_id, new_income, new_expenses,
                        new_savings, new_debt, score, category)

            st.success("Financial data updated successfully!")
            st.rerun()

st.markdown("---")

# ---------------- AI FINANCIAL ADVISOR ----------------
st.subheader("🤖 AI Financial Advisor")

latest_data = fetch_user_financial_data(user_id)

if latest_data:
    income, expenses, savings, debt = latest_data

    if income > 0:
        savings_ratio = savings / income
        expense_ratio = expenses / income
        debt_ratio = debt / income
    else:
        savings_ratio = expense_ratio = debt_ratio = 0

    if st.button("🧠 Generate AI Advice"):

        advice = ""

        if savings_ratio < 0.15:
            advice += "• Your savings rate is critically low. Aim to save at least 20-30% of your income.\n\n"
        elif savings_ratio < 0.25:
            advice += "• Your savings are moderate. Increasing savings will improve financial stability.\n\n"
        else:
            advice += "• Excellent savings discipline. You are building strong financial security.\n\n"

        if expense_ratio > 0.75:
            advice += "• Expenses are consuming most of your income. Review your lifestyle spending.\n\n"
        elif expense_ratio > 0.6:
            advice += "• Expenses are manageable but could be optimized.\n\n"
        else:
            advice += "• Good expense control detected.\n\n"

        if debt_ratio > 1:
            advice += "• Your debt exceeds monthly income. Immediate debt reduction is recommended.\n\n"
        elif debt_ratio > 0.5:
            advice += "• Debt level is moderate. Focus on structured repayment.\n\n"
        else:
            advice += "• Debt level is under control.\n\n"

        risk_score = (expense_ratio * 0.4) + ((1 - savings_ratio) * 0.4) + (debt_ratio * 0.2)

        if risk_score > 0.75:
            risk_level = "🔴 High Financial Risk"
        elif risk_score > 0.5:
            risk_level = "🟠 Moderate Financial Risk"
        else:
            risk_level = "🟢 Low Financial Risk"

        st.markdown(f"### {risk_level}")
        st.info(advice)

else:
    st.info("No financial data available yet.")

st.markdown("---")

# ---------------- NAVIGATION ----------------
col1, col2 = st.columns(2)

with col1:
    if st.button("📊 View Detailed Analytics"):
        st.switch_page("pages/Analytics.py")

with col2:
    if st.button("🎯 Manage Financial Goals"):
        st.switch_page("pages/Goals.py")

st.markdown("---")

# ---------------- DATA MANAGEMENT ----------------
st.subheader("⚙️ Data Management")

col1, col2 = st.columns(2)

with col1:
    if st.button("🔄 Refresh Dashboard"):
        st.rerun()

with col2:
    if st.button("🗑 Reset All My Financial Data"):
        delete_user_data(user_id)
        st.success("All financial records deleted.")
        st.rerun()