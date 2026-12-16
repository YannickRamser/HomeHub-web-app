import streamlit as st

st.set_page_config(
    page_title="HomeHub",
    page_icon="🏠",
    layout="wide",
)

st.title("🏠 HomeHub")
st.write("Welcome to HomeHub. Use the sidebar to navigate between pages.")

col1, col2, col3 = st.columns(3)
col1.metric("Devices", "0")
col2.metric("Tasks", "0")
col3.metric("Notes", "0")
