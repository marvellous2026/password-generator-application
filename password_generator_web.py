import streamlit as st
from password_generator_cli import generate_password
import json
import os

# ---------------------------------------------------------------------------
# A very basic registration & login system
# - credentials stored locally in a JSON file
# - suitable for learning/demo purposes only (not secure)
# - works both when running locally and on Streamlit Cloud
# ---------------------------------------------------------------------------

USERS_FILE = "users.json"


def load_users():
    """Load the user dictionary (email->password) from disk.
    Returns an empty dict if no file exists or if it is invalid.
    """
    if os.path.exists(USERS_FILE):
        try:
            with open(USERS_FILE, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, OSError):
            # file corrupted or unreadable
            return {}
    return {}


def save_users(users: dict):
    """Persist the user dictionary to disk as JSON."""
    with open(USERS_FILE, "w") as f:
        json.dump(users, f)


def register_user(email: str, password: str):
    """Register a new user.

    Returns (success, message) tuple so callers can show feedback.
    """
    if not email or not password:
        return False, "Email and password are required."
    users = load_users()
    if email in users:
        return False, "An account with that email already exists."
    users[email] = password
    save_users(users)
    return True, "Registration successful! You may now log in."


def authenticate_user(email: str, password: str) -> bool:
    """Return True if the credentials match a stored user."""
    users = load_users()
    return users.get(email) == password


# ---------------------------------------------------------------------------
# Streamlit application begins here
# ---------------------------------------------------------------------------

st.title("Marvelous Password Generator Application")

# session state variables used by the authentication flow
if "authenticated" not in st.session_state:
    st.session_state.authenticated = False
if "current_user" not in st.session_state:
    st.session_state.current_user = None

# show login/registration in sidebar when not authenticated
if not st.session_state.authenticated:
    st.sidebar.header("Account")
    choice = st.sidebar.selectbox("Action", ("Login", "Register"))

    if choice == "Register":
        with st.sidebar.form("register_form"):
            email = st.text_input("Email")
            password = st.text_input("Password", type="password")
            submitted = st.form_submit_button("Register")
            if submitted:
                success, msg = register_user(email, password)
                if success:
                    st.sidebar.success(msg)
                else:
                    st.sidebar.error(msg)
    else:  # Login
        # Use simple inputs and a normal button instead of a form.  Forms can
        # sometimes require a second click due to Streamlit's internal rerun
        # behavior, so this approach makes the login feel instantaneous.
        email = st.sidebar.text_input("Email")
        password = st.sidebar.text_input("Password", type="password")
        if st.sidebar.button("Login"):
            if authenticate_user(email, password):
                st.session_state.authenticated = True
                st.session_state.current_user = email
                st.sidebar.success("Logged in successfully.")
            else:
                st.sidebar.error("Invalid email or password.")

    # stop here; rest of the app is only for authenticated users
    st.stop()

# ---------------------------------------------------------------------------
# content visible after login
# ---------------------------------------------------------------------------

st.write(f"Welcome, **{st.session_state.current_user}**!")
st.write("Use the controls below to generate a password.")

n_letters = st.slider("Number of letters", min_value=0, max_value=100, value=10)
n_symbols = st.slider("Number of symbols", min_value=0, max_value=100, value=5)
n_numbers = st.slider("Number of numbers", min_value=0, max_value=100, value=5)

if st.button("Generate Password"):
    password = generate_password(n_letters, n_symbols, n_numbers)
    st.success(f"Your generated password: {password}")

if st.button("Logout"):
    # clear authentication state and force Streamlit to refresh the
    # script from the top; the simpler `st.rerun()` call replaces the
    # older `experimental_rerun` which is not available in newer versions.
    st.session_state.authenticated = False
    st.session_state.current_user = None
    st.rerun()