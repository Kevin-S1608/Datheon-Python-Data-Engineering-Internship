
import logging
from pathlib import Path

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data
from src.report import generate_report


def setup_logging():
    """Configure pipeline logging."""

    project_dir = Path(__file__).resolve().parent.parent
    log_dir = project_dir / "logs"
    log_dir.mkdir(exist_ok=True)

    logging.basicConfig(
        filename=log_dir / "pipeline.log",
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        force=True
    )


def run_pipeline():
    """Execute the complete automated ETL pipeline."""

    setup_logging()

    print("\n===================================")
    print("     AUTOMATED ETL PIPELINE")
    print("===================================")

    logging.info("ETL pipeline started.")

    try:
        # STAGE 1: EXTRACT
        print("\n[1/4] EXTRACTING DATA...")
        extracted_data = extract_data()

        logging.info("Extracted %s records.", len(extracted_data))

        # STAGE 2: TRANSFORM
        print("\n[2/4] TRANSFORMING DATA...")
        transformed_data = transform_data(extracted_data)

        logging.info("Transformed %s records.", len(transformed_data))

        # STAGE 3: LOAD
        print("\n[3/4] LOADING DATA...")
        total_records = load_data(transformed_data)

        logging.info("Database contains %s records.", total_records)

        # STAGE 4: REPORT
        print("\n[4/4] GENERATING SALES REPORT...")
        report_path = generate_report()

        if report_path is None:
            raise RuntimeError("Sales report generation failed.")

        logging.info("Sales report generated: %s", report_path)

        print("\n===================================")
        print("     ETL PIPELINE COMPLETED!")
        print("===================================")

        logging.info("ETL pipeline completed successfully.")

        return True

    except Exception:
        logging.exception("ETL pipeline failed.")
        print("\nETL PIPELINE FAILED!")
        print("Check logs/pipeline.log for details.")
        raise


if __name__ == "__main__":
    run_pipeline()
