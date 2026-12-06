# import requests

# city = input("Enter city name: ")

# try:
#     url = f"https://wttr.in/{city}?format=j1"
#     data = requests.get(url, timeout=10).json()

#     current = data["current_condition"][0]

#     print(f"\n🌍 City: {city}")
#     print(f"🌡️ Temperature: {current['temp_C']}°C")
#     print(f"☁️ Weather: {current['weatherDesc'][0]['value']}")
#     print(f"💧 Humidity: {current['humidity']}%")

# except Exception as e:
#     print("Error fetching weather data:", e)


# ============================================================================================================================================================      

import requests

city = input("Enter city name: ")

url = f"https://wttr.in/{city}?format=j1"

data = requests.get(url).json()

temp = data["current_condition"][0]["temp_C"]
weather = data["current_condition"][0]["weatherDesc"][0]["value"]
humidity = data["current_condition"][0]["humidity"]

print("\n🌍 City:", city)
print("🌡️ Temperature:", temp, "°C")
print("☁️ Weather:", weather)
print("💧 Humidity:", humidity, "%")