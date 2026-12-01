import sqlglot
from sqlglot import exp
from typing import Tuple
import yaml

DATA_DICT = './backend/app/db/data_dictionary.yml'

class ValidationError(Exception):
    pass

ALLOWED_TABLES = {'customers','products','orders','order_items','payments','shipments'}

from ..config import settings

def validate(sql: str, limit: int = 1000) -> str:
    try:
        parsed = sqlglot.parse_one(sql, read='sqlite')
    except Exception as e:
        raise ValidationError(f'Parse error: {e}')
    
    # Guardrails
    if isinstance(parsed, exp.Delete) and not settings.guardrails.allow_delete:
        raise ValidationError('DELETE queries are not allowed')
    if isinstance(parsed, exp.Update) and not settings.guardrails.allow_update:
        raise ValidationError('UPDATE queries are not allowed')
    if isinstance(parsed, exp.Drop) and not settings.guardrails.allow_drop:
        raise ValidationError('DROP queries are not allowed')
    if isinstance(parsed, exp.Insert) and not settings.guardrails.allow_insert:
        raise ValidationError('INSERT queries are not allowed')

    # Reject if not a SELECT or are not allowed
    if not isinstance(parsed, (exp.Select, exp.Delete, exp.Update, exp.Drop, exp.Insert)):
        raise ValidationError('Only SELECT queries are allowed by default')
    # Check referenced tables
    tables = {t.name for t in parsed.find_all(exp.Table)}
    if not tables.issubset(ALLOWED_TABLES):
        bad = tables - ALLOWED_TABLES
        raise ValidationError(f'Unknown or disallowed tables: {", ".join(sorted(bad))}')
    # Append LIMIT if missing
    if not parsed.args.get('limit'):
        parsed = parsed.limit(limit)
    # Apply guardrail
    if parsed.args.get('limit'):
        try:
            lim_expr = parsed.args['limit'].expression
            if lim_expr and hasattr(lim_expr, 'this'):
                lim_val = int(lim_expr.this)
                if lim_val > limit:
                    parsed = parsed.limit(limit)
            else:
                parsed = parsed.limit(limit)
        except Exception:
            parsed = parsed.limit(limit)
    return parsed.sql(dialect='sqlite')
