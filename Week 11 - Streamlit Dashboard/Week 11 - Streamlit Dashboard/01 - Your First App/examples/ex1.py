import streamlit as st

# --- 1. st.title, st.header, st.write - the basics ------------------

st.title("Ops Console")
st.header("Welcome")
st.write("This app monitors real repository data.")
st.title("WIDGETS - TEXT INPUTS , BUTTONS, AND CHECKBOXES")
name = st.text_input("Enter your name")
if st.button("scan now"):
    st.write(f"scanning...")
st.slider("slider", 10, 70, 10, 20)