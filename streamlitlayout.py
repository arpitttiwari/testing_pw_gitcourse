#%%writefile layout.py
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Layout Demo", layout="wide")
st.title("Layout Demo")

# ---------- Sidebar ----------
with st.sidebar:
    st.header("Settings")
    budget = st.slider("Monthly budget (₹)", 1000, 50000, 20000, step=1000)
    category = st.selectbox("Category", ["All", "Food", "Transport", "Rent"])

# ---------- Data ----------
data = pd.DataFrame({
    "category": ["Food", "Transport", "Rent", "Food", "Transport"],
    "amount": [3200, 1500, 9000, 2100, 800],
})
if category != "All":
    data = data[data["category"] == category]
spent = int(data["amount"].sum())

# ---------- Columns ----------
c1, c2, c3 = st.columns(3)
c1.metric("Budget", f"₹{budget:,}")
c2.metric("Spent", f"₹{spent:,}")
c3.metric("Left", f"₹{budget - spent:,}")

# ---------- Tabs ----------
tab_chart, tab_table, tab_add = st.tabs(["Chart", "Table", "Add expense"])

with tab_chart:
    st.bar_chart(data.groupby("category")["amount"].sum())

with tab_table:
    st.dataframe(data)
    with st.expander("How is this calculated?"):
        st.write("The amounts are added for the selected category.")

with tab_add:
    with st.form("add_form"):
        title = st.text_input("Title")
        amount = st.number_input("Amount (₹)", min_value=0, value=100)
        submitted = st.form_submit_button("Add")
    if submitted:
        st.success(f"Added '{title}' for ₹{amount}")