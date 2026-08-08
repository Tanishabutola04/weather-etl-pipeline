import sqlite3


def verify_database():

    connection = sqlite3.connect("database/weather.db")

    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM weather")

    count = cursor.fetchone()[0]

    connection.close()

    return count