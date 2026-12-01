from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers.query import router as query_router
from .routers.admin_schema import router as admin_schema_router
from .routers.admin_examples import router as admin_examples_router
from .routers.admin_logs import router as admin_logs_router
from .routers.admin_guardrails import router as admin_guardrails_router
from .routers.admin_model import router as admin_model_router

app = FastAPI(title='Text-to-SQL Analytics Engine')

app.add_middleware(
    CORSMiddleware,
    allow_origins=['*'],
    allow_credentials=True,
    allow_methods=['*'],
    allow_headers=['*'],
)

@app.get('/health')
def health():
    return {'status': 'ok'}

app.include_router(query_router)
app.include_router(admin_schema_router)
app.include_router(admin_examples_router)
app.include_router(admin_logs_router)
app.include_router(admin_guardrails_router)
app.include_router(admin_model_router)
