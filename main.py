import logging
from datetime import datetime
from etl.config_manager import load_config, setup_logging
from etl.extract_transform_load import extract, transform, load

def run_etl(config_path="config.yaml"):
    config = load_config(config_path)
    setup_logging(config["logging"]["file"])
    logging.info("=== MODULAR ETL STARTED ===")
    start_time = datetime.now()
    status = "SUCCESS"
    try:
        df = extract(config["data"]["csv_path"])
        df = transform(df, config)
        load(df, config)
    except Exception as e:
        status = "FAILED"
        logging.exception(f"ETL process failed: {e}")
    finally:
        duration = (datetime.now() - start_time).total_seconds()
        logging.info(f"=== ETL {status} | Duration: {duration:.2f}s ===")

if __name__ == "__main__":
    run_etl()
