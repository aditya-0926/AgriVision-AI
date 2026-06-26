import requests
import streamlit as st

def get_weather(city):

    api_key = st.secrets[
        "OPENWEATHER_API_KEY"
    ]

    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?q={city}"
        f"&appid={api_key}"
        f"&units=metric"
    )

    data = requests.get(url).json()

    return data