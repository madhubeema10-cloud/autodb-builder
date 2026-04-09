import streamlit as st

def show_title():
    st.title("🚀 AutoDB Builder AI")
    st.write("Convert business requirements into database schema & SQL")

def get_user_input():
    return st.text_area("📝 Enter your requirement")

def show_output(result):
    parts = result.split("SQL:")

    st.subheader("📦 Tables")
    st.write(parts[0])

    if len(parts) > 1:
        st.subheader("💻 SQL Code")
        st.code(parts[1], language="sql")
    else:
        st.warning("No SQL generated")

def download_button(result):
    st.download_button("📥 Download SQL", result, file_name="schema.sql")