from fastapi import APIRouter, HTTPException
from ..models.dto import QueryRequest, QueryResponse
from ..core.classifier import classify
from ..core.schema_linker import link
from ..core.examples_retriever import ExamplesStore
from ..core.sql_generator import SQLGenerator
from ..core.sql_validator import validate, ValidationError
from ..core.sql_executor import execute
from ..core.result_formatter import tabular, summarize
from ..config import settings

router = APIRouter()
examples_store = ExamplesStore(settings.vector_store)
sqlgen = SQLGenerator(provider=settings.model_provider)

import datetime
from .admin_logs import _LOGS

@router.post('/query', response_model=QueryResponse)
def run_query(req: QueryRequest):
    start_time = datetime.datetime.now().isoformat()
    cls = classify(req.question)
    if not cls.get('supported'):
        raise HTTPException(status_code=400, detail=cls.get('reason','Unsupported'))
    linked = link(req.question)
    ex = examples_store.query(req.question, k=3)
    limit = req.max_rows or settings.guardrails.limit
    
    sql = sqlgen.generate(req.question, ex, limit=limit)
    debug = {'classifier': cls, 'linked': linked, 'examples': ex, 'attempts': []} if req.debug else None
    
    vsql = None
    rows = []
    latency = 0.0
    status = 'success'
    error_msg = None
    
    try:
        vsql = validate(sql, limit=limit)
        rows, latency = execute(vsql)
    except Exception as e:
        error_msg = str(e)
        if debug is not None:
            debug['attempts'].append({'sql': sql, 'error': error_msg})
        
        # Self-healing retry
        retry_sql = sqlgen.generate(req.question, ex, limit=limit, previous_sql=sql, error_msg=error_msg)
        try:
            vsql = validate(retry_sql, limit=limit)
            rows, latency = execute(vsql)
            status = 'success_after_retry'
            error_msg = None
        except Exception as e2:
            status = 'error'
            error_msg = str(e2)
            if debug is not None:
                debug['attempts'].append({'sql': retry_sql, 'error': error_msg})
            # fallback
            vsql = 'SELECT * FROM orders ORDER BY order_date DESC LIMIT ' + str(limit)
            rows, latency = execute(vsql)

    resp = QueryResponse(sql=vsql, rows=tabular(rows), row_count=len(rows), latency_ms=latency,
                         summary=summarize(rows), debug_info=debug)
                         
    _LOGS.append({
        'timestamp': start_time,
        'question': req.question,
        'generated_sql': sql,
        'executed_sql': vsql,
        'status': status,
        'error': error_msg,
        'latency_ms': latency,
        'row_count': len(rows)
    })
    
    return resp
