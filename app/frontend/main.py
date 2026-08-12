import streamlit as st
import json
import requests
import os

st.title("Basic Caculator App 🧮")

BACKEND_URL = os.getenv("BACKEND_URL", "http://127.0.0.1:5000")

# taking user inputs
option = st.selectbox('What operation You want to perform?',
                    ('Addition','Subtraction', 'Multiplication', 'Division'))
st.write("")
st.write("Select the numbers from slider below 👇 ")
x = st.slider("X", 0, 100, 20) 
y = st.slider("Y",0, 130, 10)

#converting the inputs into a json format
inputs = {"operation": option, "x": x, "y": y}

# when the user clicks on button it will fetch the API
if st.button('Calculate'):
    try:
        res = requests.post(url = f"{BACKEND_URL}/calculate", json = inputs)
        st.subheader(f"Response from API = {res.text}")
    except requests.exceptions.ConnectionError:
        st.error(f"Could not connect to backend at {BACKEND_URL}")
        