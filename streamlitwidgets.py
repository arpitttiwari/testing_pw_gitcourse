# %%writefile widgets.py
from datetime import date

import streamlit as st

st.title("Widgets Playground")

# ---------- Text and numbers ----------
st.header("Text and numbers")
name = st.text_input("Name", placeholder="Type your name")
bio = st.text_area("About you", height=80)
amount = st.number_input("Amount (₹)", min_value=0.0, max_value=10000.0, value=500.0, step=50.0)
age = st.slider("Age", 0, 100, 25)
low, high = st.slider("Price range", 0, 1000, (200, 800))

# ---------- Choices ----------
st.header("Choices")
agree = st.checkbox("I agree to the terms")
dark = st.toggle("Dark mode")
city = st.selectbox("City", ["Delhi", "Mumbai", "Pune", "Chennai"])
size = st.radio("Size", ["Small", "Medium", "Large"], horizontal=True)
tags = st.multiselect("Tags", ["sale", "new", "popular", "limited"], default=["new"])

# ---------- Dates and files ----------
st.header("Dates and files")
when = st.date_input("Pick a date", value=date.today())
colour = st.color_picker("Pick a colour", "#ff4b4b")
upload = st.file_uploader("Upload a CSV", type="csv")

# ---------- Results ----------
st.header("What the widgets returned")
st.write({
    "name": name,
    "amount": amount,
    "age": age,
    "price_range": (low, high),
    "agree": agree,
    "dark": dark,
    "city": city,
    "size": size,
    "tags": tags,
    "date": str(when),
    "colour": colour,
    "file_uploaded": upload is not None,
})

# # 1. Prefix the call
# city = st.sidebar.selectbox("City", ["Delhi", "Mumbai"])

# # 2. Use a with block
# with st.sidebar:
#     city = st.selectbox("City", ["Delhi", "Mumbai"])
#     year = st.slider("Year", 2020, 2025)


col1, col2, col3 = st.columns(3)
col1.metric("Revenue", "₹4.2L")
col2.metric("Orders", "1,284")
col3.metric("Growth", "+8.5%")

if st.button("Save"):
    st.success("Saved!")

with st.form("expense_form"):
    title = st.text_input("Title")
    amount = st.number_input("Amount", min_value=0.0)
    submitted = st.form_submit_button("Add expense")

if submitted:
    st.success(f"Added {title}: ₹{amount}")