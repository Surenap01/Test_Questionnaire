import streamlit as st
import pandas as pd
from datetime import datetime
from zoneinfo import ZoneInfo
import os

st.set_page_config(
    page_title="Research Questionnaire",
    layout="centered"
)

st.title("Research Questionnaire")

st.header("Section A: Demographic Information")

st.write(
    "Please tick or select the most appropriate answer for each item."
)

with st.form("questionnaire"):

    age = st.radio(
        "A1. Age Group",
        [
            "Under 25",
            "25–34",
            "35–44",
            "45–54",
            "55 or above"
        ],
        index=None
    )

    gender = st.radio(
        "A2. Gender",
        [
            "Male",
            "Female"
        ],
        index=None
    )

    submitted = st.form_submit_button(
        "Submit Questionnaire"
    )

if submitted:

    if age is None or gender is None:

        st.error(
            "Please answer all questions before submitting."
        )

    else:

        timestamp = datetime.now(
            ZoneInfo("Asia/Colombo")
        ).strftime("%Y-%m-%d %H:%M:%S")

        new_response = pd.DataFrame([{
            "Timestamp": timestamp,
            "A1_Age_Group": age,
            "A2_Gender": gender
        }])

        file_name = "responses.csv"

        if os.path.exists(file_name):

            new_response.to_csv(
                file_name,
                mode="a",
                header=False,
                index=False
            )

        else:

            new_response.to_csv(
                file_name,
                index=False
            )

        st.success(
            "Thank you. Your response has been successfully submitted."
        )