import sqlite3

connection = sqlite3.connect("database/weather.db")

cursor = connection.cursor()

cursor.execute("""
SELECT
    time,
    temperature,
    humidity
FROM weather
ORDER BY id DESC
LIMIT 5
""")

rows = cursor.fetchall()

print("\nWeather Data in Database:\n")

for row in rows:
    print(row)

connection.close()