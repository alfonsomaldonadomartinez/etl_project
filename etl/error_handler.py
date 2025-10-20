import logging
from sqlalchemy.exc import SQLAlchemyError, IntegrityError, OperationalError

"""
Handle error if exits
   context: which part makes an error 
   e: exception
   conn: db connection id applies
   trans: transaction if applies
"""
def handle_error(context, e, conn=None, trans=None):
    if isinstance(e, IntegrityError):
        logging.error(f"[IntegrityError] {context}: {e.orig}")
    elif isinstance(e, OperationalError):
        logging.error(f"[OperationalError] {context}: {e}")
    elif isinstance(e, SQLAlchemyError):
        logging.error(f"[SQLAlchemyError] {context}: {e}")
    else:
        logging.exception(f"[Unhandled Exception] {context}: {e}")

    if trans:
        trans.rollback()
        logging.warning("Transaction rolled back.")
    if conn:
        conn.close()
