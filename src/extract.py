from config.config import BASE_URL, LATITUDE, LONGITUDE, CURRENT
from src.logger import logger
import json
import requests


def extract_weather():

    url = (
        f"{BASE_URL}"
        f"?latitude={LATITUDE}"
        f"&longitude={LONGITUDE}"
        f"&current={CURRENT}"
    )

    try:
        print(url)

        response = requests.get(url)

        if response.status_code != 200:
            raise Exception(
                f"API Request Failed! Status Code: {response.status_code}"
            )

        weather_data = response.json()

        with open("data/raw/weather.json", "w") as file:
            json.dump(weather_data, file, indent=4)

        logger.info("Raw weather data extracted successfully.")

        return weather_data

    except Exception as e:
        print("ERROR:", e)
        logger.error(f"Extraction Failed: {e}")
        return None