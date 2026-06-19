import requests

def get_weather_data(city):

    try:

        response = requests.get(
            f"https://wttr.in/{city}?format=j1",
            timeout=10
        )

        data = response.json()

        current = data["current_condition"][0]

        return {
            "temp": current["temp_C"],
            "humidity": current["humidity"],
            "description": current["weatherDesc"][0]["value"]
        }

    except:

        return {
            "temp": "N/A",
            "humidity": "N/A",
            "description": "Unknown"
        }