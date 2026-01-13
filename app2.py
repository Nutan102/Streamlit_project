import streamlit as st

st.title("Some Basic Commands like Slider, Button, etc")

age = st.slider("Enter Your Age", 1, 100)
city = st.selectbox("Choose Your City", ["Delhi", "Mumbai", "Pune", "Bangalore"])
if st.button("Show Details"):
    st.write("Age", age)
    st.write("City", city)
