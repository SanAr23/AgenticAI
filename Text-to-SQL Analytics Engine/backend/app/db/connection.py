import os
import sqlite3
from contextlib import contextmanager
from typing import Iterator

DB_PATH = os.getenv('DB_PATH', './backend/app/data/ecommerce.db')
READ_ONLY = os.getenv('READ_ONLY', 'false').lower() in ('1','true','yes')

@contextmanager
def get_conn():
    uri = DB_PATH
    if READ_ONLY:
        uri = f"file:{DB_PATH}?mode=ro"
        conn = sqlite3.connect(uri, uri=True)
    else:
        conn = sqlite3.connect(uri)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()
