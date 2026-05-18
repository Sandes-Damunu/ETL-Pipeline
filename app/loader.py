from database import engine


def load_to_database(df):
    """
    Inserts a cleaned Pandas DataFrame into the coin_prices table.
    Each pipeline run adds new rows — building a historical record over time.
    """
    if df is None or df.empty:
        print('[LOADER] ERROR: No data to load. Skipping.')
        return

    try:
        # pandas to_sql inserts the DataFrame directly into the table
        # if_exists='append' adds new rows without deleting old ones
        # index=False means we do not store the DataFrame's row numbers
        rows_inserted = df.to_sql(
            name='coin_prices',
            con=engine,
            if_exists='append',
            index=False
        )

        print(f'[LOADER] Successfully inserted {rows_inserted} rows into coin_prices.')

    except Exception as e:
        print(f'[LOADER] ERROR: Failed to insert data: {e}')
