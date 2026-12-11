
import argparse

from src.pipeline import run_pipeline
from src.scheduler import start_scheduler


def main():
    parser = argparse.ArgumentParser(
        description="Automated ETL Pipeline"
    )

    parser.add_argument(
        "--mode",
        choices=["run", "schedule"],
        default="run",
        help="Choose one-time execution or scheduled execution."
    )

    args = parser.parse_args()

    if args.mode == "run":
        print("\nStarting ETL pipeline...")
        run_pipeline()

    elif args.mode == "schedule":
        print("\nStarting ETL scheduler...")
        start_scheduler()


if __name__ == "__main__":
    main()
