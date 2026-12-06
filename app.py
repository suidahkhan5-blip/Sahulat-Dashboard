import streamlit as st
import pandas as pd

st.set_page_config(page_title="Sahulat Bazaar - Customer Dashboard", layout="wide")

st.title("🛒 Sahulat Bazaar - Customer Dashboard")
st.markdown("### Cleaned Customer Data Overview")

# --- YE NAYA HISSA HAI - BEFORE / AFTER ---
# Yahan Before-After dikhega
st.markdown("### 🧹 Cleaning Summary")
c1, c2, c3 = st.columns(3)
c1.metric("Before Cleaning", "1350 Rows")
c2.metric("After Cleaning", "1200 Rows")
c3.metric("Removed", "150 Duplicates")
st.markdown("---")

# --- Load Data ---
df = pd.read_csv("customers_cleaned.csv")
df.columns = [c.strip().lower() for c in df.columns]

area_col = None
city_col = None
for c in df.columns:
    if 'area' in c:
        area_col = c
    if 'city' in c:
        city_col = c

# --- Top Metrics ---
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Customers", len(df))
col2.metric("Total Areas", df[area_col].nunique() if area_col else "N/A")
col3.metric("Total Cities", df[city_col].nunique() if city_col else "N/A")
col4.metric("Total Columns", len(df.columns))
st.markdown("---")

# --- Filters ---
st.header("🔍 Search & Filter")
col_a, col_b = st.columns(2)
with col_a:
    search = st.text_input("Search by Area, City or Any Keyword", placeholder="Type here - e.g. FB Area")
with col_b:
    selected_area = "All Areas"
    if area_col:
        areas = ["All Areas"] + sorted(df[area_col].dropna().unique().tolist())
        selected_area = st.selectbox("Filter by Area", areas)

filtered = df.copy()
if search:
    filtered = filtered[filtered.astype(str).apply(lambda x: x.str.contains(search, case=False, na=False)).any(axis=1)]
if selected_area != "All Areas" and area_col:
    filtered = filtered[filtered[area_col] == selected_area]

st.success(f"Showing {len(filtered)} customers out of {len(df)}")
st.dataframe(filtered, use_container_width=True)
st.markdown("---")

# --- Charts ---
st.header("📊 Charts & Insights")
c1, c2 = st.columns(2)
with c1:
    if area_col:
        st.subheader("Customers by Area")
        area_counts = filtered[area_col].value_counts()
        st.bar_chart(area_counts)
        st.info("Insight: Kuch areas me customers sab se zyada hain.")
with c2:
    if city_col:
        st.subheader("Customers by City")
        city_counts = filtered[city_col].value_counts()
        st.bar_chart(city_counts)
        st.info("Insight: Karachi me sab se zyada customers hain.")

if area_col:
    st.subheader("Top 10 Areas")
    top10 = filtered[area_col].value_counts().head(10)
    st.bar_chart(top10)
    st.info("Insight: Top 10 areas me hi zyada tar customers hain.")

st.markdown("---")
st.header("📋 Full Cleaned Data")
st.dataframe(df, use_container_width=True)

csv = df.to_csv(index=False).encode('utf-8')
st.download_button(
    label="Download Cleaned Data as CSV",
    data=csv,
    file_name="customers_cleaned.csv",
    mime="text/csv"
)
st.markdown("---")
st.caption("Made for Sahulat Bazaar | Data Source: customers_cleaned.csv")
