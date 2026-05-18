import pandas as pd


def transform_coin_data(raw_data):
    """
    Cleans and validates raw API data using Pandas.
    Returns a cleaned DataFrame ready for database insertion,
    or None if the input data is invalid.
    """
    if not raw_data:
        print('[TRANSFORMER] ERROR: No data received to transform.')
        return None

    print('[TRANSFORMER] Starting data transformation...')

    # Step 1: Convert the raw list of dicts into a Pandas DataFrame
    df = pd.DataFrame(raw_data)

    # Step 2: Select only the columns we need from the API response
    columns_needed = [
        'id',
        'name',
        'symbol',
        'current_price',
        'market_cap',
        'total_volume',
        'price_change_percentage_24h'
    ]
    df = df[columns_needed]

    # Step 3: Rename columns to match our database table schema
    df = df.rename(columns={
        'id':                         'coin_id',
        'name':                       'coin_name',
        'price_change_percentage_24h':'price_change_24h'
    })

    # Step 4: Drop any rows where the price is missing (critical field)
    before_count = len(df)
    df = df.dropna(subset=['current_price'])
    after_count = len(df)
    if before_count != after_count:
        print(f'[TRANSFORMER] Dropped {before_count - after_count} rows with missing price.')

    # Step 5: Fill remaining missing values with 0
    df = df.fillna(0)

    # Step 6: Ensure correct data types
    df['current_price']   = pd.to_numeric(df['current_price'],    errors='coerce')
    df['market_cap']      = pd.to_numeric(df['market_cap'],       errors='coerce').astype('Int64')
    df['total_volume']    = pd.to_numeric(df['total_volume'],     errors='coerce').astype('Int64')
    df['price_change_24h']= pd.to_numeric(df['price_change_24h'],errors='coerce')
    df['symbol']          = df['symbol'].str.upper().str.strip()

    print(f'[TRANSFORMER] Transformation complete. {len(df)} valid records ready.')
    return df
