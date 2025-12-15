import streamlit as st
user={"shara":{"name":"shara","email":"shara2004@gmail.com","age":21},
    "ajitha":{"name":"ajitha","emailid":"ajitha2004@gmail.com","age":20}}
if "login" not in st.session_state:
    st.session_state.login=False
if not st.session_state.login:
    username=st.text_input("Enter the name")
    email=st.text_input("Enter the email")
    if st.button("login  "):
        users=user.get(username)
        st.write(users)
        if username and email==users["email"]:
          st.session_state.login=True
          st.write("successfully login")
        else:
           st.write("invalid error")