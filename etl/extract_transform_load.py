import pandas as pd
import logging
from datetime import datetime
from sqlalchemy import create_engine
from .schema_manager import reconcile_schema
from .encryption_manager import get_fernet, encrypt_dataframe
from .error_handler import handle_error

"""
Connection to database
"""
def get_engine(db_cfg):
    db_type = db_cfg.get("type", "sqlite").lower()
    if db_type == "sqlite":
        return create_engine(f"sqlite:///{db_cfg['database']}")
    else:
        raise ValueError(f"Unsupported database type: {db_type}")

"""
Extracts data from a csv file. Schema is defined in proper csv file.
"""
def extract(csv_path):
    logging.info(f"Extracting data from {csv_path}...")
    try:
        df = pd.read_csv(csv_path)
        logging.info(f"Extracted {len(df)} rows.")
        return df
    except Exception as e:
        handle_error("Extraction", e)
        raise

"""
Transformations: encrypts proposed fields, configurable in yaml file
"""
def transform(df, config):
    logging.info("Transforming data...")
    df.columns = [c.strip().lower() for c in df.columns]

    enc_cfg = config.get("encryption", {})
    if enc_cfg.get("enabled", False):
        fernet = get_fernet(config)
        fields = enc_cfg.get("fields", [])
        df = encrypt_dataframe(df, fields, fernet)
    return df

"""
Load into database, append mode makes it incremental
"""
def load(df, config):
    db_cfg = config["database"]
    engine = get_engine(db_cfg)
    table = config["data"]["table_name"]
    schema_cfg = config["schema"]
    df = reconcile_schema(df, engine, table, auto_add=schema_cfg.get("auto_add_columns", True))
    conn = engine.connect()
    trans = conn.begin()
    try:
        df.to_sql(table, conn, if_exists="append", index=False)
        trans.commit()
        logging.info(f"Loaded {len(df)} rows into '{table}'.")
    except Exception as e:
        handle_error("Load", e, conn, trans)
        raise
    finally:
        conn.close()
        engine.dispose()
