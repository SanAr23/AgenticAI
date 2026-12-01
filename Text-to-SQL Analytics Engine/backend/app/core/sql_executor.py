from .sql_validator import ValidationError
from ..db.connection import get_conn
import time


def execute(sql: str):
    start = time.time()
    with get_conn() as conn:
        cur = conn.execute(sql)
        rows = [dict(r) for r in cur.fetchall()]
    latency_ms = (time.time() - start) * 1000.0
    return rows, latency_ms
