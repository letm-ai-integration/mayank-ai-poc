from langchain_core.tools import tool
import requests

@tool
def get_weather(city: str) -> str:
    """Get current weather information for a city. Input should be city name like 'Delhi' or 'Mumbai'."""
    try:
        url = f"https://wttr.in/{city}?format=j1"
        response = requests.get(url, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            current = data['current_condition'][0]
            
            temp_c = current['temp_C']
            temp_f = current['temp_F']
            humidity = current['humidity']
            weather_desc = current['weatherDesc'][0]['value']
            feels_like_c = current['FeelsLikeC']
            
            return f"Weather in {city}: {weather_desc}, Temperature: {temp_c}°C ({temp_f}°F), Feels like: {feels_like_c}°C, Humidity: {humidity}%"
        else:
            return f"Could not fetch weather data for {city}. Please check city name."
            
    except Exception as e:
        return f"Error fetching weather: {str(e)}"
