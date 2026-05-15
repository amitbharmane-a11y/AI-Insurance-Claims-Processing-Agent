import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000/process-claim"

st.title("AI Insurance Claims Processing Agent")

uploaded_file = st.file_uploader(
    "Upload FNOL PDF",
    type=["pdf"]
)

if uploaded_file:

    files = {
        "file": uploaded_file
    }

    with st.spinner("Processing Claim..."):

        response = requests.post(
            API_URL,
            files=files
        )

    if response.status_code == 200:

        result = response.json()

        st.success("Claim Processed")

        st.json(result)

    else:
        st.error("Error processing claim")