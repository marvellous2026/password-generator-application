import streamlit as st
from password_generator_cli import generate_password

st.title("marvelous password generator application")
st.write("Welcome to Marvelous Password Generator App!")

n_letters = st.slider("Number of letters", min_value=0, max_value=100, value=10)
n_symbols = st.slider("Number of symbols", min_value=0, max_value=100, value=5)
n_numbers = st.slider("Number of numbers", min_value=0, max_value=100, value=5)

if st.button("Generate Password"):
    password = generate_password(n_letters, n_symbols, n_numbers)
    st.success(f"Your generated password: {password}")