from src.logger import logger
def load_weather(weather_df):
    """
    Load transformed data into a CSV file.
    """

    weather_df.to_csv("data/processed/weather.csv", index=False)

    logger.info("Weather data loaded successfully.")