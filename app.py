import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sahulat Dashboard", layout="wide")

st.title("✨ Sahulat - Data Cleaning Dashboard")
st.write("Cleaned data from customers_cleaned.csv")

try:
    df = pd.read_csv("customers_cleaned.csv")

    col1, col2, col3 = st.columns(3)
    col1.metric("Total Customers", len(df))
    col2.metric("Total Areas", df['area'].nunique())
    col3.metric("Total Cities", df['city'].nunique())

    st.subheader("Customers by Area")
    st.bar_chart(df['area'].value_counts())

    st.subheader("Customers by Language")
    st.bar_chart(df['preferred_language'].value_counts())

    st.subheader("Customers by City")
    st.bar_chart(df['city'].value_counts())

    st.subheader("Search Customer")
    search = st.text_input("Area ya City likho - jaise FB Area")
    if search:
        st.dataframe(df[df['area'].str.contains(search, case=False) | df['city'].str.contains(search, case=False)])

    st.subheader("Full Cleaned Data")
    st.dataframe(df)

except FileNotFoundError:
    st.error("Pehle cleaner.py se 3 dabake file save karo!")

