from src.logger import logger
import sqlite3


def create_database():

    connection = sqlite3.connect("database/weather.db")

    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS weather(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            time TEXT,
            temperature REAL,
            humidity INTEGER
        )
    """)

    connection.commit()
    connection.close()

    logger.info("Database created successfully.")


def insert_weather(weather_df):

    try:
        connection = sqlite3.connect("database/weather.db")

        weather_df.to_sql(
            "weather",
            connection,
            if_exists="append",
            index=False
        )

        connection.close()

        logger.info("Weather data inserted into database.")

    except Exception as e:
        logger.error(f"Database Insert Failed: {e}")