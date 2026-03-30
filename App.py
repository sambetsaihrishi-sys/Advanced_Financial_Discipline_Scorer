import streamlit as st
from database import create_user_table, create_table, register_user, login_user

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="Advanced Financial Discipline Scorer",
    page_icon="💰",
    layout="wide"
)

# ---------------- FINANCE THEME ----------------
def apply_finance_theme():
    st.markdown("""
        <style>
        
        /* Background Gradient */
        .stApp {
            background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
        }

        /* Sidebar */
        section[data-testid="stSidebar"] {
            background-color: #111827;
            color: white;
        }

        section[data-testid="stSidebar"] * {
            color: white !important;
        }

        /* Text Inputs */
        .stTextInput>div>div>input {
            border-radius: 8px;
            padding: 10px;
        }

        /* Buttons */
        .stButton>button {
            background-color: #16a34a;
            color: white;
            border-radius: 8px;
            height: 45px;
            font-weight: 600;
            width: 100%;
        }

        .stButton>button:hover {
            background-color: #15803d;
            color: white;
        }

        /* Headings */
        h1, h2, h3 {
            color: white;
        }

        </style>
    """, unsafe_allow_html=True)

apply_finance_theme()

# ---------------- DATABASE SETUP ----------------
create_user_table()
create_table()

# ---------------- SESSION STATE ----------------
if "user" not in st.session_state:
    st.session_state.user = None

# ---------------- SIDEBAR ----------------
st.sidebar.title("💼 Financial Discipline System")
st.sidebar.markdown("---")
menu = st.sidebar.radio("Navigation", ["Login", "Register"])

# ---------------- MAIN TITLE ----------------
st.title("💰 Advanced Financial Discipline Scorer")
st.markdown("### Track • Improve • Grow Your Financial Health")

col1, col2, col3 = st.columns([1,2,1])

# ---------------- LOGIN ----------------
if menu == "Login":
    with col2:
        st.subheader("🔐 Login to Your Account")

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):
            user = login_user(username, password)

            if user:
                st.session_state.user = user
                st.success("Login successful!")
                st.switch_page("pages/Dashboard.py")
            else:
                st.error("Invalid credentials")

# ---------------- REGISTER ----------------
elif menu == "Register":
    with col2:
        st.subheader("📝 Create New Account")

        new_user = st.text_input("Choose Username")
        new_pass = st.text_input("Choose Password", type="password")

        if st.button("Register"):
            try:
                register_user(new_user, new_pass)
                st.success("Account created successfully! You can now login.")
            except:
                st.error("Username already exists")