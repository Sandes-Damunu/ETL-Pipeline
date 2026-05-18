# database.py

from sqlalchemy import create_engine, text
from config import DATABASE_URL

# Create the database engine (the connection manager)
engine = create_engine(DATABASE_URL)


def create_table():
    """
    Creates the coin_prices table in PostgreSQL if it does not exist.
    This runs once when the app starts.
    """
    create_table_sql = text('''
        CREATE TABLE IF NOT EXISTS coin_prices (
            id              SERIAL PRIMARY KEY,
            coin_id         VARCHAR(100)   NOT NULL,
            coin_name       VARCHAR(100)   NOT NULL,
            symbol          VARCHAR(20)    NOT NULL,
            current_price   NUMERIC(20, 8) NOT NULL,
            market_cap      BIGINT,
            total_volume    BIGINT,
            price_change_24h NUMERIC(10, 4),
            fetched_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')

    with engine.connect() as connection:
        connection.execute(create_table_sql)
        connection.commit()
        print('[DB] Table coin_prices is ready.')
