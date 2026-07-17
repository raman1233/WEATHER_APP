import requests
import streamlit as st
from dotenv import load_dotenv
import os
load_dotenv()
API_KEY=os.getenv("WEATHER_API_KEY")
st.set_page_config(page_title="WEATHER APP",page_icon="⛅")
st.title("WEATHER APP 🌥️")
st.write("ENTER THE CITY NAME & CLICK ON THE BUTTON TO GET THE WEATHER DATA:")
city=st.text_input("Enter City Name")
API_URL=f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
if st.button("Fetch Weather Data"):
    response=requests.get(API_URL)
    if (response.status_code==200):
        st.success("Data Fetched Successfully")

            
        data=response.json()
        #fetch tha data in variables
        Temperature =data["main"]["temp"]
        Humidity =data["main"]["humidity"]
        Wind_Speed=data["wind"]["speed"]
        Weather=data["weather"][0]["main"]
        
        col1,col2=st.columns(2)
        col3,col4=st.columns(2)
        
        col1.metric(label="🌡️Temperature (°C)", value=Temperature)
        col2.metric(label="💧Humidity (%)", value=Humidity)
        col3.metric(label="💨Wind Speed (m/s)", value=Wind_Speed)
        col4.metric(label="☔️Weather Condition", value= Weather)
    
    else:
        st.error("Invalid City Name")

    
    