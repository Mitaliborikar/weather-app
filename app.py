import requests
import streamlit as st
from dotenv import load_dotenv
import os

load_dotenv()

API_KEY = os.getenv("WEATHER_API_KEY")


st.set_page_config(
page_title="My Weather App",
page_icon="⛅"
)

st.title("⛅Weather App")
st.write("Enter a city name and click BUTTON to get the current weather information.")

# st.text_input("Enter city name")

city = st.text_input("Enter city name")

API_URL = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

if st.button("fetch Weather data"):
    response = requests.get(API_URL)

    if response.status_code == 200:
        st.success("Weather data fetched successfully!")
        data = response.json()

        name = data["name"]
        country = data["sys"]["country"]

        # print(data)

        st.subheader(f"Weather data for {name}, {country}")
        # fetch data in variables

        #EITHER USE VARIABLES OR DIRECTLY USE DATA IN st.metric() FUNCTION

        col1,col2,col3,col4,col5 = st.columns(5)
        #instead od st. we use col1. col2. col3. col4. to display data in 5 columns

        col1.metric("🔥Temperature",f"{data["main"]["temp"]}°C")                       # working
        col2.metric("💧Humidity",f"{data["main"]["humidity"]}%")                        # working
        col3.metric("🌬️🍃Wind Speed",f"{data["wind"]["speed"]} m/s")                    # working
        col4.metric("🤔🌡️Feels Like",f"{data["main"]["feels_like"]}°C")      
        col5.metric("🌤️Weather Condition",f"{data["weather"][0]["main"]}")               # working
        # col4.metric("Weather Description",f"{data["weather"][0]["description"]}")       # working
    else:
        st.error("City not found. Please enter a valid city name.")

        #OR USE VARIABLES TO STORE DATA AND THEN USE VARIABLES IN st.metric() FUNCTION



        # temperature = data["main"]["temp"]
        # humidity = data["main"]["humidity"]
        # wind_speed = data["wind"]["speed"]
        # feels_like = data["main"]["feels_like"]
        # weather_condition = data["weather"][0]["main"]

        # st.metric("Temperature",f"🌤️{temperature}°C")
        # st.metric("Humidity",f"💧{humidity}%")
        # st.metric("Wind Speed",f"🌬️🍃{wind_speed} m/s") 