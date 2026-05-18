from apscheduler.schedulers.background import BackgroundScheduler
from app.extractor   import fetch_coin_data
from app.transformer import transform_coin_data
from app.loader      import load_to_database
from config          import SCHEDULE_INTERVAL_MINUTES


def run_etl_pipeline():
    """
    Runs the full ETL pipeline in sequence:
    Extract -> Transform -> Load
    """
    print('\n[PIPELINE] ===== Starting ETL Run =====')

    # Step 1: Extract
    raw_data = fetch_coin_data()

    # Step 2: Transform
    clean_df = transform_coin_data(raw_data)

    # Step 3: Load
    load_to_database(clean_df)

    print('[PIPELINE] ===== ETL Run Complete =====')


def start_scheduler():
    """
    Creates and starts the background scheduler.
    Runs run_etl_pipeline() immediately once on startup,
    then repeats every SCHEDULE_INTERVAL_MINUTES minutes.
    """
    scheduler = BackgroundScheduler()

    # Schedule the pipeline to run at a fixed interval
    scheduler.add_job(
        func=run_etl_pipeline,
        trigger='interval',
        minutes=SCHEDULE_INTERVAL_MINUTES,
        id='etl_pipeline_job'
    )

    scheduler.start()
    print(f'[SCHEDULER] Pipeline scheduled every {SCHEDULE_INTERVAL_MINUTES} minutes.')

    # Run once immediately on startup so there is data right away
    run_etl_pipeline()

    return scheduler
