import logging
from sqlalchemy import inspect, text
from sqlalchemy.exc import SQLAlchemyError

"""
Detect schema mistakes and also make possible foward/backward compatibility 
"""
def reconcile_schema(df, engine, table_name, auto_add=True):
    inspector = inspect(engine)
    db_cols = []

    if inspector.has_table(table_name):
        db_cols = [col["name"].lower() for col in inspector.get_columns( )]
    else:
        logging.warning(f"Table '{table_name}' not found. Will be created.")
        return df

    csv_cols = [c.lower() for c in df.columns]
    new_cols = [c for c in csv_cols if c not in db_cols]
    missing_cols = [c for c in db_cols if c not in csv_cols]

    # Columns added in schema
    if new_cols and auto_add:
        for col in new_cols:
            try:
                with engine.begin() as conn:
                    conn.execute(text(f'ALTER TABLE {table_name} ADD COLUMN "{col}" TEXT'))
                logging.info(f"Added new column '{col}' to '{table_name}'.")
            except SQLAlchemyError as e:
                logging.error(f"Failed to add column '{col}': {e}")
    elif new_cols:
        logging.warning(f"New columns detected but not added: {new_cols}")

    # Fill missing with nulls
    for col in missing_cols:
        df[col] = None

    final_cols = sorted(set(csv_cols + db_cols))
    return df[final_cols]
