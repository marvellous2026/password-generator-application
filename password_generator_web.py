import streamlit as st
from password_generator_cli import generate_password
import sqlite3
from sqlite3 import Connection, IntegrityError
import os

# ---------------------------------------------------------------------------
# A very basic registration & login system
# - credentials stored locally in a SQLite database
# - suitable for learning/demo purposes only (not secure)
# - works both when running locally and on Streamlit Cloud
# ---------------------------------------------------------------------------

# when deploying on Streamlit Cloud or storing the workspace in GitHub
# the SQLite file will live next to this script. To keep user accounts
# between deploys you can commit the database file (`users.db`) to your
# repo or configure Streamlit to use a persistent volume. Be aware that
# storing plaintext passwords is insecure; this is purely for demo.
DB_FILE = "users.db"


def get_db_connection() -> Connection:
    """Return a connection to the SQLite database, creating it if necessary."""
    # ensure directory exists if path contains folders
    os.makedirs(os.path.dirname(DB_FILE), exist_ok=True) if os.path.dirname(DB_FILE) else None
    conn = sqlite3.connect(DB_FILE)
    # make sure the users table exists
    conn.execute(
        """CREATE TABLE IF NOT EXISTS users (
               email TEXT PRIMARY KEY,
               password TEXT NOT NULL
           )"""
    )
    conn.commit()
    return conn


# JSON-based helpers removed; database will handle storage directly.
# the functions below operate using SQLite rather than a flat file.


def register_user(email: str, password: str):
    """Register a new user using SQLite.

    Returns a (success, message) tuple for feedback.
    """
    if not email or not password:
        return False, "Email and password are required."
    conn = get_db_connection()
    try:
        conn.execute(
            "INSERT INTO users (email, password) VALUES (?, ?)",
            (email, password),
        )
        conn.commit()
    except IntegrityError:
        return False, "An account with that email already exists."
    finally:
        conn.close()
    return True, "Registration successful! You may now log in."


def authenticate_user(email: str, password: str) -> bool:
    """Return True if the credentials match a stored user in the database."""
    if not email or not password:
        return False
    conn = get_db_connection()
    cur = conn.execute(
        "SELECT password FROM users WHERE email = ?", (email,)
    )
    row = cur.fetchone()
    conn.close()
    return row is not None and row[0] == password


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

# current_user should always be set when authenticated, but just in case
# Streamlit state isn't behaving (or someone manually toggled it) we avoid
# showing the literal ``None`` value to end users.
user = st.session_state.current_user if st.session_state.current_user else ""
if user:
    st.write(f"Welcome, **{user}**!")
else:
    # fallback message; this branch should be rare
    st.write("Welcome! (no username available)")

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