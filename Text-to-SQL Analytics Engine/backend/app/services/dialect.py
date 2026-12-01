import sqlglot

def normalize(sql: str) -> str:
    try:
        return sqlglot.transpile(sql, read='sqlite', write='sqlite')[0]
    except Exception:
        return sql
