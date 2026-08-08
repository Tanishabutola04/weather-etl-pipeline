import sqlite3


connection = sqlite3.connect("database/weather.db")

cursor = connection.cursor()


# Add location_id column to weather table
try:
    cursor.execute("""
    ALTER TABLE weather
    ADD COLUMN location_id INTEGER
    """)
except sqlite3.OperationalError:
    # Column already exists
    pass


# Assign all weather records to Pune
cursor.execute("""
UPDATE weather
SET location_id = 1
WHERE location_id IS NULL
""")


connection.commit()


# JOIN weather with locations
cursor.execute("""
SELECT
    weather.time,
    weather.temperature,
    weather.humidity,
    locations.city,
    locations.state
FROM weather
JOIN locations
    ON weather.location_id = locations.location_id
""")


rows = cursor.fetchall()


print("\nWeather + Location Data:\n")

for row in rows:
    print(row)


connection.close()