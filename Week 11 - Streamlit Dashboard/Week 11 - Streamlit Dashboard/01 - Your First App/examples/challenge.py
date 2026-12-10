import streamlit as st
name = st.text_input("Enter your name")
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Add one"):
    st.session_state.count += 1

st.write("Total:", st.session_state.count)