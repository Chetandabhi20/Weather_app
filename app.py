import streamlit as st
import requests 
from dotenv import load_dotenv
import os

load_dotenv()

st.set_page_config(page_title="weather app",page_icon="👑")


API_KEY = os.getenv('WEATHER_API_KEY') 

st.title("Weather app⛅")

st.write("Enter the city name and click the button to fetch weather data")

city = st.text_input("Enter the city name: ").strip()

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"


if(st.button("Fetch Weather Data")):
    response = requests.get(API_URL)
    if(response.status_code == 200):
        data = response.json()


        #fetch wheather data
        temperature = data['main']['temp']
        humidity = data['main']['humidity']
        weather = data['weather'][0]['main']
        wind_speed = data['wind']['speed']
        name = data['name']
        country = data['sys']['country']

        st.subheader(f'Weather for {name},{country}')

        col1,col2 = st.columns(2)
        col3,col4 = st.columns(2)
        col1.metric('Temperature',f'🌡️{temperature}°C')
        col2.metric('Humidity',f'💦{humidity}%')
        wind_speed_kmh = wind_speed * 3.6
        col3.metric('Wind Speed', f'🍃{wind_speed_kmh:.1f} km/h')
        col4.metric('Weather',f'⛅{weather}')
    else:
        st.error('Invalid City Name')









