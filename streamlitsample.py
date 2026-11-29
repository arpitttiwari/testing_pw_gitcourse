import streamlit as st
import time

name = st.text_input("Your name")
st.write("Welcome,", name)
st.title("Hello, World!")

1+2

with st.spinner("Loading data..."):
    time.sleep(2)
st.success("Done!")

progress = st.progress(0)
for i in range(100):
    progress.progress(i + 1)