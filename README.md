# Weather ETL Pipeline

An end-to-end Data Engineering project that extracts real-time weather data from the Open-Meteo API, transforms the data using Python, and loads it into a SQLite database for SQL-based analysis.

## Project Overview

This project demonstrates a complete ETL (Extract, Transform, Load) pipeline:

API → Extract → Transform → Load → SQL Analysis

The pipeline retrieves weather data for Pune, processes the API response, stores raw and processed data, and loads the final dataset into a SQLite database.

## Key Features

- Extracts real-time weather data using a REST API
- Stores raw API response as JSON
- Transforms weather data using Python
- Saves processed data as CSV
- Loads data into a SQLite database
- Performs SQL queries for data analysis
- Implements logging and modular Python code
- Uses Git and GitHub for version control

## Tech Stack

- **Programming Language:** Python
- **API:** Open-Meteo REST API
- **HTTP Client:** Requests
- **Data Processing:** Python
- **Database:** SQLite
- **Query Language:** SQL
- **Data Formats:** JSON, CSV
- **Logging:** Python Logging
- **Version Control:** Git & GitHub

## ETL Architecture

```text
                Open-Meteo REST API
                         │
                         ▼
                  ┌─────────────┐
                  │   EXTRACT   │
                  │   Python    │
                  │  Requests  │
                  └──────┬──────┘
                         │
                         ▼
                  Raw JSON Data
                  data/raw/
                         │
                         ▼
                  ┌─────────────┐
                  │  TRANSFORM  │
                  │   Python    │
                  │ Data Clean  │
                  └──────┬──────┘
                         │
                         ▼
                Processed CSV Data
                data/processed/
                         │
                         ▼
                  ┌─────────────┐
                  │    LOAD     │
                  │   SQLite    │
                  └──────┬──────┘
                         │
                         ▼
                    weather.db
                         │
                         ▼
                  SQL Analysis

## Project Structure

```text
01_weather_etl/
│
├── config/
│   └── config.py
│
├── data/
│   ├── raw/
│   │   └── weather.json
│   └── processed/
│       └── weather.csv
│
├── database/
│   └── weather.db
│
├── logs/
│
├── src/
│   ├── __init__.py
│   ├── database.py
│   ├── extract.py
│   ├── load.py
│   ├── logger.py
│   ├── transform.py
│   └── verify.py
│
├── tests/
│
├── .gitignore
├── main.py
├── sql_queries.py
├── check_data.py
├── requirements.txt
└── README.md