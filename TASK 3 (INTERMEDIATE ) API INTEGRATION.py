import requests
from datetime import datetime


# Get lat/lon from city name
def find_coordinates(city, country=""):
    url = "https://nominatim.openstreetmap.org/search"
    
    q = city
    if country:
        q += "," + country
    
    params = {
        "q": q,
        "format": "json",
        "limit": 1
    }
    
    headers = {
        "User-Agent": "MyWeatherScript/0.1 (student project)"
    }
    
    try:
        r = requests.get(url, params=params, headers=headers, timeout=10)
        r.raise_for_status()
        
        results = r.json()
        if not results:
            print("No location found for:", city)
            return None, None, city
            
        place = results[0]
        lat = float(place["lat"])
        lon = float(place["lon"])
        name = place.get("display_name", city)
        
        return lat, lon, name
        
    except Exception as err:
        print("Could not get coordinates:", err)
        return None, None, city


# Ask open-meteo for current weather
def get_weather_now(lat, lon):
    if lat is None or lon is None:
        return None
        
    url = "https://api.open-meteo.com/v1/forecast"
    
    params = {
        "latitude": lat,
        "longitude": lon,
        "current": "temperature_2m,apparent_temperature,relative_humidity_2m,precipitation,weather_code,cloud_cover,wind_speed_10m,is_day",
        "timezone": "auto"
    }
    
    try:
        resp = requests.get(url, params=params, timeout=12)
        resp.raise_for_status()
        
        data = resp.json()
        
        if "current" not in data:
            print("Weather data format changed or missing 'current'")
            return None
            
        now = data["current"]
        
        # Very simple weather code → text
        code_meaning = {
            0: "Clear sky",
            1: "Mainly clear",
            2: "Partly cloudy",
            3: "Overcast",
            45: "Fog",
            51: "Light drizzle",
            61: "Light rain",
            71: "Light snow",
            80: "Showers",
            95: "Thunderstorm",
            # could add more later
        }
        
        description = code_meaning.get(now["weather_code"], "Unknown weather")
        
        return {
            "temp": now["temperature_2m"],
            "feels_like": now["apparent_temperature"],
            "humidity": now["relative_humidity_2m"],
            "rain": now["precipitation"],
            "clouds": now["cloud_cover"],
            "wind": now["wind_speed_10m"],
            "description": description,
            "time": now["time"],
            "is_day": now["is_day"] == 1
        }
        
    except Exception as e:
        print("Weather fetch failed:", str(e))
        return None


def print_weather(data, place_name):
    if data is None:
        print("\nSorry, couldn't get the weather right now.\n")
        return
        
    print("\n" + "-" * 50)
    print("Weather in", place_name.split(",")[0].strip())
    print("-" * 50)
    
    print("Condition:       ", data["description"])
    print("Temperature:     ", f"{data['temp']:.1f} °C")
    print("Feels like:      ", f"{data['feels_like']:.1f} °C")
    print("Humidity:        ", data["humidity"], "%")
    print("Wind:            ", f"{data['wind']:.1f} km/h")
    print("Clouds:          ", data["clouds"], "%")
    print("Rain today so far:", data["rain"], "mm")
    
    print("Observed at:     ", data["time"])
    print("Checked at:      ", datetime.now().strftime("%Y-%m-%d %H:%M"))
    print("-" * 50 + "\n")


# ----------------------------------------------------

print("Simple weather checker")
print("----------------------")

city_input = input("City (default Kanpur): ").strip()
if not city_input:
    city_input = "Kanpur"

country_input = input("Country code (leave empty = IN): ").strip().upper()
if not country_input:
    country_input = "IN"

print(f"\nSearching for {city_input}...", end=" ")
lat, lon, real_place = find_coordinates(city_input, country_input)

if lat is None:
    print("not found")
else:
    print("found")
    print(f"Getting weather for {real_place}...", end=" ")
    
    weather = get_weather_now(lat, lon)
    
    if weather:
        print("ok")
        print_weather(weather, real_place)
    else:
        print("failed")
