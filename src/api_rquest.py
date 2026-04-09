import requests
from dotenv import load_dotenv
import os
load_dotenv()

access_key = os.getenv('API_KEY')
api_url = f"https://api.weatherstack.com/current?access_key={access_key}&query=New York"

""" def fetch_api_key():
    try:
        response = requests.get(api_url)
        print(response.json())

    except requests.RequestException as e:
        print(f"Error fetching API key: {e}")
        raise
fetch_api_key()
 """

def mock_api_call():
    return {'request': {'type': 'City', 'query': 'New York, United States of America', 'language': 'en', 'unit': 'm'}, 'location': {'name': 'New York', 'country': 'United States of America', 'region': 'New York', 'lat': '40.714', 'lon': '-74.006', 'timezone_id': 'America/New_York', 'localtime': '2026-04-09 12:43', 'localtime_epoch': 1775738580, 'utc_offset': '-4.0'}, 'current': {'observation_time': '04:43 PM', 'temperature': 8, 'weather_code': 122, 'weather_icons': ['https://cdn.worldweatheronline.com/images/wsymbols01_png_64/wsymbol_0004_black_low_cloud.png'], 'weather_descriptions': ['Overcast '], 'astro': {'sunrise': '06:26 AM', 'sunset': '07:30 PM', 'moonrise': '02:14 AM', 'moonset': '11:00 AM', 'moon_phase': 'Waning Gibbous', 'moon_illumination': 61}, 'air_quality': {'co': '172.85', 'no2': '12.25', 'o3': '100', 'so2': '4.85', 'pm2_5': '10.45', 'pm10': '14.65', 'us-epa-index': '1', 'gb-defra-index': '1'}, 'wind_speed': 18, 'wind_degree': 163, 'wind_dir': 'SSE', 'pressure': 1037, 'precip': 0, 'humidity': 53, 'cloudcover': 0, 'feelslike': 5, 'uv_index': 5, 'visibility': 16, 'is_day': 'yes'}}  
 