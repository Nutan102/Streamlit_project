import streamlit as st

st.title("Some Basic Commands in Streamlit")

name = st.text_input("Enter Your Name.")

if st.button("SUBMIT"):
    st.write("Hello", name)
