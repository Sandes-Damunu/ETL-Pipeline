# Python ETL Pipeline

A backend data engineering project that automatically ingests live cryptocurrency
data from the CoinGecko API, processes it using Pandas, stores it in PostgreSQL,
and serves analytical results via a Flask REST API.

## Tech Stack
- Python, Pandas, Flask, PostgreSQL, SQLAlchemy, APScheduler

## Features
- Scheduled ETL pipeline running every 30 minutes automatically
- Data validation and cleaning with Pandas
- Relational database schema with historical data tracking
- REST API with 4 endpoints: latest, history, summary, health check

## API Endpoints
| Endpoint                  | Description                        |
|---------------------------|------------------------------------|
| GET /                     | Health check                       |
| GET /api/data/latest      | Most recent price per coin         |
| GET /api/data/history     | Historical records (filter by days)|
| GET /api/data/summary     | Avg/Max/Min stats per coin         |

## Setup
```
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
