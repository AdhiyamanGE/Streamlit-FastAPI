import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.title("?? Car Issue Assistant Bot")
st.write("Type your issue prompt below and get matching car issues.")

user_prompt = st.text_input("Enter your issue prompt:")

if st.button("Search"):
    response = requests.post(
        f"{API_URL}/search", data={"user_prompt": user_prompt}
    )  # <-- POST
    # print(response.text)
    print(response.json())
    st.write(response.json())
