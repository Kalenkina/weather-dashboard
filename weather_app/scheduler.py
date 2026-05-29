from apscheduler.schedulers.background import BackgroundScheduler
from django.core.management import call_command
import logging

logger = logging.getLogger(__name__)

scheduler = BackgroundScheduler()

def fetch_job():
    try:
        logger.info("Running scheduled fetch_data...")
        call_command("fetch_data")
    except Exception as e:
        logger.error(f"Scheduler error: {e}")


def start():
    if scheduler.running:
        return

    scheduler.add_job(
        fetch_job,
        'interval',
        minutes=10,
        id='fetch_weather_job',
        replace_existing=True
    )

    scheduler.start()
    logger.info("Scheduler started")