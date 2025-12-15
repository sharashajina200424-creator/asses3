import streamlit as st
num1= st.number_input("Enter number1:",step=1)
num2= st.number_input("Enter number2:",step=1)
operation = st.selectbox("operation",["add","sub","mul","div"])
if operation == "add":
    output= num1 + num2
elif operation == "sub":
    output = num1 - num2
elif operation == "mul":
    output = num1 * num2
elif operation == "div":
    output = num1 / num2
if st.button("click"):
    result = st.button("submit")
if result:
    st.session_state.append(output)
    st.write(f"output:{output}")
