from database      import create_table
from app.scheduler import start_scheduler
from app.api       import app


if __name__ == '__main__':
    print('[STARTUP] Initialising ETL Pipeline application...')

    # Step 1: Create the database table if it does not exist
    create_table()

    # Step 2: Start the scheduler (also runs the pipeline once immediately)
    scheduler = start_scheduler()

    # Step 3: Start the Flask web server
    print('[STARTUP] Flask API starting on http://localhost:5000')
    print('[STARTUP] Press Ctrl+C to stop.')

    try:
        app.run(debug=False, use_reloader=False, port=5000)
    except (KeyboardInterrupt, SystemExit):
        scheduler.shutdown()
        print('[SHUTDOWN] Application stopped cleanly.')
