import requests

def get_weather(city, api_key):
    base_url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": api_key,
        "units": "metric"  # For Celsius
    }

    response = requests.get(base_url, params=params)

    if response.status_code == 200:
        data = response.json()
        weather = {
            "City": data["name"],
            "Temperature": data["main"]["temp"],
            "Description": data["weather"][0]["description"],
            "Humidity": data["main"]["humidity"],
            "Wind Speed": data["wind"]["speed"]
        }
        return weather
    else:
        return {"Error": "City not found or API issue"}

# Replace with your actual API key
API_KEY = "your_api_key_here"

if __name__ == "__main__":
    city = input("Enter city name: ")
    weather_data = get_weather(city, API_KEY)

    if "Error" in weather_data:
        print("Error:", weather_data["Error"])
    else:
        print(f"\nWeather in {weather_data['City']}:")
        print(f"Temperature: {weather_data['Temperature']}°C")
        print(f"Condition: {weather_data['Description'].capitalize()}")
        print(f"Humidity: {weather_data['Humidity']}%")
        print(f"Wind Speed: {weather_data['Wind Speed']} m/s")
