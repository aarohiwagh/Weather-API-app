import requests

API_KEY = "8a0588beb5e3f72a94b52230c6c14f58"

city = input("Enter city name: ")

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"

response = requests.get(url)

if response.status_code == 200:
    data = response.json()
    print("\n✔ Weather Data Fetched Successfully!\n")
    print("City:", data["name"])
    print("Temperature:", data["main"]["temp"], "°C")
    print("Feels Like:", data["main"]["feels_like"], "°C")
    print("Weather:", data["weather"][0]["description"])
else:
    print("\n❌ Error:", response.status_code)
    print("Message:", response.text)
