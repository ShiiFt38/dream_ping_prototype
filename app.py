import streamlit as st
import requests

st.title("Dream Ping")

idea = st.text_input("Enter your idea:")

submit_btn = st.button("Send Idea")

if submit_btn:
    if idea:
        try:
            response = requests.post("http://localhost:8000/ping", json={"idea": idea})
            if response.status_code == 200:
                st.success("Idea sent successfully!")
            else:
                st.error(f"Error: {response.status_code}")
        except Exception as e:
            st.error(f"Failed to send idea: {str(e)}")
else:
    st.warning("Please enter an idea.")
