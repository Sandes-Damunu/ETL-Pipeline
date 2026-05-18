from flask  import Flask, jsonify, request
from sqlalchemy import text
from database import engine

app = Flask(__name__)


@app.route('/')
def home():
    """Health check endpoint — confirms the API is running."""
    return jsonify({
        'status': 'running',
        'message': 'ETL Pipeline API is live.',
        'endpoints': [
            '/api/data/latest',
            '/api/data/history',
            '/api/data/summary'
        ]
    })


@app.route('/api/data/latest')
def get_latest():
    """
    Returns the most recent price record for each coin.
    Uses a subquery to get the latest fetched_at per coin.
    """
    query = text('''
        SELECT DISTINCT ON (coin_id)
            coin_id, coin_name, symbol,
            current_price, market_cap,
            total_volume, price_change_24h, fetched_at
        FROM coin_prices
        ORDER BY coin_id, fetched_at DESC
    ''')

    with engine.connect() as conn:
        result = conn.execute(query)
        rows = [dict(row._mapping) for row in result]

    return jsonify({'count': len(rows), 'data': rows})


@app.route('/api/data/history')
def get_history():
    """
    Returns all historical records.
    Optional query param: ?days=7 to filter by last N days.
    Example: /api/data/history?days=3
    """
    days = request.args.get('days', default=7, type=int)

    query = text('''
        SELECT coin_id, coin_name, symbol,
               current_price, market_cap, fetched_at
        FROM coin_prices
        WHERE fetched_at >= NOW() - INTERVAL :days
        ORDER BY fetched_at DESC
    ''')

    with engine.connect() as conn:
        result = conn.execute(query, {'days': f'{days} days'})
        rows = [dict(row._mapping) for row in result]

    return jsonify({'days_requested': days, 'count': len(rows), 'data': rows})


@app.route('/api/data/summary')
def get_summary():
    """
    Returns summary statistics for each coin across all records:
    average price, highest price, lowest price, and total fetch count.
    """
    query = text('''
        SELECT
            coin_id,
            coin_name,
            symbol,
            ROUND(AVG(current_price)::numeric, 4) AS avg_price,
            MAX(current_price)                    AS max_price,
            MIN(current_price)                    AS min_price,
            COUNT(*)                              AS total_records
        FROM coin_prices
        GROUP BY coin_id, coin_name, symbol
        ORDER BY avg_price DESC
    ''')

    with engine.connect() as conn:
        result = conn.execute(query)
        rows = [dict(row._mapping) for row in result]

    return jsonify({'data': rows})
