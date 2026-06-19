import os
import requests
from dotenv import load_dotenv

load_dotenv()

TOMTOM_API_KEY = os.getenv("TOMTOM_API_KEY")


def get_coordinates(location):

    url = (
        f"https://api.tomtom.com/search/2/geocode/"
        f"{location}.json?key={TOMTOM_API_KEY}"
    )

    response = requests.get(url)
    data = response.json()

    if not data.get("results"):
        raise Exception(f"Location not found: {location}")

    position = data["results"][0]["position"]

    return position["lat"], position["lon"]


def get_traffic_data(start, end):

    start_lat, start_lon = get_coordinates(start)
    end_lat, end_lon = get_coordinates(end)

    route_url = (
        f"https://api.tomtom.com/routing/1/calculateRoute/"
        f"{start_lat},{start_lon}:"
        f"{end_lat},{end_lon}/json"
        f"?traffic=true"
        f"&computeTravelTimeFor=all"
        f"&routeType=fastest"
        f"&maxAlternatives=2"
        f"&key={TOMTOM_API_KEY}"
    )

    response = requests.get(route_url)

    data = response.json()

    return data, (
        start_lat,
        start_lon,
        end_lat,
        end_lon
    )