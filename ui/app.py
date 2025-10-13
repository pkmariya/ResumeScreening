

import streamlit as st
import requests
import json

st.title("Resume Screening App")

uploaded_file = st.file_uploader("Upload your resume", type="pdf")

if uploaded_file is not None:
    st.write("file uploaded successfully", uploaded_file.name)

    if st.button("Screen Resume"):
        response = requests.post(
            "http://localhost:8000/screening/",
            files={"resume": uploaded_file}
        )
        if response.status_code == 200:
            st.write("Resume screened successfully!")
            response_data = response.json()
            print("\n*********************\n")
            print("response_data type:", type(response_data), response_data)
            print("\n*********************\n")
            
            # Handle case where response_data might be a string
            if isinstance(response_data, str):
                try:
                    response_data = json.loads(response_data)
                except json.JSONDecodeError:
                    response_data = {"extracted_text": response_data}
            
            st.write("Candidate Status: ", response_data.get("candidate_status"))
            st.write("Selection/Rejection Reasons: ", response_data.get("reason"))
        else:
            st.write("Error in screening the resume.")