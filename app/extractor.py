import requests
from config import API_URL, API_PARAMS


def fetch_coin_data():
    """
    Fetches the top 10 cryptocurrencies by market cap from CoinGecko.
    Returns raw JSON data as a Python list, or None if the request fails.
    """
    try:
        print('[EXTRACTOR] Fetching data from CoinGecko API...')

        response = requests.get(API_URL, params=API_PARAMS, timeout=10)

        # Raise an error if the HTTP status is not 200 OK
        response.raise_for_status()

        data = response.json()
        print(f'[EXTRACTOR] Successfully fetched {len(data)} coins.')
        return data

    except requests.exceptions.Timeout:
        print('[EXTRACTOR] ERROR: Request timed out. API may be slow.')
        return None

    except requests.exceptions.ConnectionError:
        print('[EXTRACTOR] ERROR: No internet connection.')
        return None

    except requests.exceptions.HTTPError as e:
        print(f'[EXTRACTOR] ERROR: HTTP error occurred: {e}')
        return None
