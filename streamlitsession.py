import streamlit as st

st.title("Counter with Session State")

if "count" not in st.session_state:
    st.session_state.count = 0

col1, col2, col3 = st.columns(3)

if col1.button("Add one"):
    st.session_state.count += 1
if col2.button("Subtract one"):
    st.session_state.count -= 1
if col3.button("Reset"):
    st.session_state.count = 0

st.metric("Count", st.session_state.count)

