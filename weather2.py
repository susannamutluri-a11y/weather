import requests
import time

API_KEY = "f2d6dd245582a4265de86020c3f07e0c"
WRITE_KEY = "YOUR_THINGSPEAK_WRITE_KEY"

while True:
    CITY = input("Enter city name (or type 'exit' to stop): ")

    if CITY.lower() == "exit":
        print("Stopping program...")
        break

    url = f"http://api.openweathermap.org/data/2.5/weather?q={CITY}&appid={API_KEY}&units=metric"

    try:
        data = requests.get(url).json()

        if data.get("cod") != 200:
            print("Invalid city name! Try again.\n")
            continue

        temp = data["main"]["temp"]
        humidity = data["main"]["humidity"]
        pressure = data["main"]["pressure"]

        # Update to Thingspeak
        ts_update = (
            f"https://api.thingspeak.com/update?api_key={WRITE_KEY}"
            f"&field1={temp}&field2={humidity}&field3={pressure}"
        )
        requests.get(ts_update)

        print(f"Uploaded -> Temp: {temp}, Humidity: {humidity}, Pressure: {pressure}\n")

    except Exception as e:
        print("Error fetching weather:", e)

    time.sleep(600)   # Wait 10 minutes
