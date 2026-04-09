import streamlit as st
from frontend import show_title, get_user_input, show_output, download_button
from backend import process_input

st.set_page_config(page_title="AutoDB Builder", layout="centered")

show_title()

user_input = get_user_input()

if st.button("⚡ Generate"):
    result = process_input(user_input)

    st.success("✅ Generated Successfully!")
    show_output(result)
    download_button(result)

if st.button("🗑 Clear"):
    st.rerun()