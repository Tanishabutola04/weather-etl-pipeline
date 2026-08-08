from src.logger import logger
import pandas as pd


def transform_weather(weather_data):
    """
    Transform raw weather JSON into a clean DataFrame.
    """

    current = weather_data["current"]

    weather_df = pd.DataFrame({
        "Time": [current["time"]],
        "Temperature": [current["temperature_2m"]],
        "Humidity": [current["relative_humidity_2m"]]
    })

    logger.info("Weather data transformed successfully.")

    return weather_df