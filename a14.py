import streamlit as st
import pandas as pd
pages = st.sidebar.radio("Select", ["Dashboard", "Data viewer", "Settings"])
if pages == "Dashboard":
    st.header("Welcome to dashboard page")
elif pages == "Data viewer":
    df = pd.read_csv("emp.csv")
    st.dataframe(df)
elif pages == "Settings":
    page = st.sidebar.radio("Select", ["Home", "About"])
    if page == "Home":
        st.write("Welcome to home page")
    elif page == "About":
        st.write("Welcome to about page")
