import os
from dotenv import load_dotenv
from sqlalchemy.engine import URL

# 1. Load the variables from the .env file into memory
load_dotenv()

# 2. Read the Database secrets from .env
DB_USER = os.getenv("DB_USER", "postgres")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "127.0.0.1")
DB_PORT = int(os.getenv("DB_PORT", 5433))  
DB_NAME = os.getenv("DB_NAME", "etl_db")

# 3. Build your database engine URL dynamically
DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=DB_PORT,
    database=DB_NAME
)

# 4. Read your CoinGecko API Key from .env
COINGECKO_API_KEY = os.getenv("COINGECKO_API_KEY")

# 5. Configuration variables for app/extractor.py
API_URL = "https://api.coingecko.com/api/v3/coins/markets"
API_PARAMS = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana,ripple,cardano", 
    "order": "market_cap_desc",
    "per_page": 10,
    "page": 1,
    "sparkline": "false",
    "price_change_percentage": "24h"
}

# =====================================================================
# ADDED: Missing configuration variable for app/scheduler.py
# =====================================================================
# This tells the APScheduler how often to trigger the extraction (in minutes).
# It will check your .env file first, or default to every 5 minutes.
SCHEDULE_INTERVAL_MINUTES = int(os.getenv("SCHEDULE_INTERVAL_MINUTES", 30))