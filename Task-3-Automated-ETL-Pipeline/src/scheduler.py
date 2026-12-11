
import schedule
import time
import logging

from src.pipeline import run_pipeline


def start_scheduler():
    """Run the ETL pipeline automatically on a schedule."""

    print("\n===================================")
    print("          ETL SCHEDULER")
    print("===================================")

    # Daily execution at 09:00 AM
    schedule.every().day.at("09:00").do(run_pipeline)

    print("Scheduler started successfully!")
    print("Execution frequency: Daily")
    print("Scheduled time: 09:00 AM")
    print("Press Ctrl+C to stop the scheduler.")

    logging.info("ETL scheduler started.")

    try:
        while True:
            schedule.run_pending()
            time.sleep(30)

    except KeyboardInterrupt:
        print("\nScheduler stopped by user.")
        logging.info("ETL scheduler stopped.")


if __name__ == "__main__":
    start_scheduler()
