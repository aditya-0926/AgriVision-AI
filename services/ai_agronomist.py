from google import genai
import streamlit as st

client = genai.Client(
    api_key=st.secrets["GEMINI_API_KEY"]
)

def ask_agri_expert(disease, question, disease_report, language="English"):

    prompt = f"""
    You are an expert agricultural advisor.

    Reply only in {language}.

    Disease:
    {disease}

    Disease Information:
    {disease_report}

    Farmer Question:
    {question}

    Give simple, practical farmer-friendly advice.

    Include:
    1. What is the problem?
    2. What should the farmer do immediately?
    3. Treatment
    4. Prevention
    5. Low-cost suggestion
    """

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )

    return response.text