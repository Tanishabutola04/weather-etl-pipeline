from src.verify import verify_database
from src.database import create_database, insert_weather
from src.extract import extract_weather
from src.transform import transform_weather
from src.load import load_weather


def main():
    create_database()
    weather_data = extract_weather()

    if weather_data is None:
        print("❌ Extraction Failed. Pipeline Stopped.")
        return

    weather_df = transform_weather(weather_data)

    load_weather(weather_df)
    insert_weather(weather_df)

    print("\n🎉 ETL Pipeline Completed Successfully!")
records = verify_database()

print(f"📊 Total Records in Database: {records}")

if __name__ == "__main__":
    main()