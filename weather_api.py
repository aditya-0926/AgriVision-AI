import requests
import streamlit as st

def get_weather(city):

    api_key = st.secrets[
        "OPENWEATHER_API_KEY"
    ]

    url = (
        f"https://api.openweathermap.org/"
        f"data/2.5/weather?q={city}"
        f"&appid={api_key}"
        f"&units=metric"
    )

    response = requests.get(url)

    return response.json()