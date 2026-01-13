import streamlit as st

st.title("Make a Simple Calculator App")

num1 = st.number_input("Enter First Number:")

num2 = st.number_input("Enter Second Number:")

operation = st.selectbox("Choose Opertaion: ", ["Add", "Subtract", "Multiply", "Division"])

if st.button("Calculate:"):
    if operation == "Add":
        result = num1 + num2
    elif operation == "Subtract":
        result = num1 - num2
    elif operation == "Multiply":
        result = num1 * num2
    elif operation == "Division":
        result = num1 / num2
    else :
        result = "Invalid Operation"
    st.write("The result is: ", result)