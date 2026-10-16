import streamlit as st

st.title("My Streamlit Practice")
st.write("Hello! Streamlit is working 🎉")

name = st.text_input("What is your name?")

if st.button("Say hello"):
    if name:
        st.success(f"Hello, {name}! 👋")
    else:
        st.warning("Please enter your name.")