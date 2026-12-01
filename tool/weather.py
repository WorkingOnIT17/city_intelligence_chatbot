from langchain.tools import tool
import os 
import requests 

@tool 
def get_weather(city:str) -> str: 
    """Get latest weather for a city/place."""
    url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv('OPENWEATHER_API_KEY')}&units=metric"
    response = requests.get(url)
    data = response.json()

    if response.status_code != 200: 
        return "Something went wrong"
    temp = data["main"]["temp"]
    desc = data["weather"][0]["description"]
    return f"The weather in {city} is {temp} degrees Celsius with {desc}"