import streamlit as st
from database import add_goal, fetch_goals, fetch_user_financial_data

# ---------------- LOGIN CHECK ----------------
if "user" not in st.session_state or st.session_state.user is None:
    st.warning("Please login first.")
    st.switch_page("app.py")

user_id = st.session_state.user[0]

st.set_page_config(layout="wide")

st.title("🎯 Financial Goals")
st.markdown("### Plan and Track Your Financial Targets")

st.markdown("---")

# ---------------- ADD GOAL FORM ----------------
st.subheader("➕ Add New Goal")

with st.form("goal_form"):

    goal_name = st.text_input("Goal Name")
    target_amount = st.number_input("Target Amount (₹)", min_value=0)

    submit = st.form_submit_button("Add Goal")

    if submit:
        if goal_name and target_amount > 0:
            add_goal(user_id, goal_name, target_amount)
            st.success("Goal Added Successfully!")
            st.rerun()
        else:
            st.warning("Please enter valid goal details.")

st.markdown("---")

# ---------------- DISPLAY GOALS ----------------
st.subheader("📊 Your Goals Progress")

goals = fetch_goals(user_id)
financial_data = fetch_user_financial_data(user_id)

# Get latest savings
if financial_data:
    income, expenses, savings, debt = financial_data
else:
    savings = 0

if not goals:
    st.info("No goals added yet.")
else:

    for goal_name, target_amount in goals:

        progress = savings / target_amount if target_amount else 0
        progress = min(progress, 1.0)

        progress_percent = int(progress * 100)

        st.subheader(goal_name)

        st.progress(progress)

        st.write(f"🎯 Target Amount: ₹{target_amount}")
        st.write(f"💰 Current Savings: ₹{savings}")
        st.write(f"📈 Progress: {progress_percent}%")

        # completion estimate
        if savings > 0 and target_amount > savings:

            monthly_savings = savings * 0.25  # assumed savings rate
            months = (target_amount - savings) / monthly_savings if monthly_savings else 0

            st.info(f"Estimated completion time: {round(months,1)} months")

        st.markdown("---")

# ---------------- BACK BUTTON ----------------
if st.button("⬅ Back to Dashboard"):
    st.switch_page("pages/Dashboard.py")