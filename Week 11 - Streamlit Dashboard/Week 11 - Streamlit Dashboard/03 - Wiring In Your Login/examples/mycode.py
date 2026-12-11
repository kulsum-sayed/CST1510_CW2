import streamlit as st
with st.form("device_form"):
    device_name = st.text_input("Device name")
    location = st.text_input("Location")
    submitted = st.form_submit_button("Add device")
if submitted:
    st.success(f"Added {device_name} in {location}.")
import bcrypt
import streamlit as st

if "users" not in st.session_state:
    st.session_state.users = {}
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    with st.form("register"):
        u = st.text_input("new username")
        p = st.text_input("new password", type="password")
        if st.form_submit_button("Register"):
            st.session_state.users[u] = bcrypt.hashpw(p.encode(), bcrypt.gensalt())
            st.success("registered.")
    with st.form("login"):
        u = st.text_input("Username")
        p = st.text_input("Password", type="password")
        if st.form_submit_button("Log in"):
            hashed = st.session_state.users.get(u)
            if hashed is not None and bcrypt.checkpw(p.encode(), hashed):
                st.session_state.logged_in = True
                st.rerun()
            else:
                st.error("wrong")
    st.stop()
st.title("protected Page")
st.write("logged in")