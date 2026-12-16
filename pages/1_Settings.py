import streamlit as st

st.set_page_config(page_title="Settings · HomeHub", page_icon="⚙️")

st.title("⚙️ Settings")
name = st.text_input("Display name", value=st.session_state.get("name", ""))
if st.button("Save"):
    st.session_state["name"] = name
    st.success("Saved.")
