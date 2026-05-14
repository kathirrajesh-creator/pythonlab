import requests

headers = {
    "User-Agent": "Mozilla/5.0"
}

_url = "https://geocoding-api.open-meteo.com/v1/search?name=Singapore"
_response = requests.get(_url, headers=headers).json()


latitude = _response["results"][0]["latitude"]
longitude = _response["results"][0]["longitude"]

print(f"Latitude: {latitude}, Longitude: {longitude}")


weather_url = (
    f"https://api.open-meteo.com/v1/forecast?"
    f"latitude={latitude}&longitude={longitude}&current_weather=true"
)

weather_response = requests.get(weather_url, headers=headers).json()


current_weather = weather_response.get("current_weather", {})

print("Current Weather in Singapore:\n")
print(f"Temperature: {current_weather.get('temperature')}°C")
print(f"Windspeed: {current_weather.get('windspeed')} km/h")
print(f"Wind Direction: {current_weather.get('winddirection')}°")
print(f"Weather Code: {current_weather.get('weathercode')}")
print(f"Time: {current_weather.get('time')}")





