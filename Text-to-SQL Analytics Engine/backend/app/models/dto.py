from pydantic import BaseModel, Field
from typing import List, Optional, Dict, Any

class QueryRequest(BaseModel):
    question: str
    max_rows: Optional[int] = None
    debug: bool = False

class QueryResponse(BaseModel):
    sql: str
    rows: List[Dict[str, Any]]
    row_count: int
    latency_ms: float
    summary: Optional[str] = None
    debug_info: Optional[Dict[str, Any]] = None

class AdminSchemaGetResponse(BaseModel):
    data_dictionary: Dict[str, Any]

class AdminSchemaPutRequest(BaseModel):
    data_dictionary: Dict[str, Any]

class Example(BaseModel):
    id: Optional[str] = None
    question: str
    sql: str
    notes: Optional[str] = None

class ExamplesListResponse(BaseModel):
    examples: List[Example]

class GuardrailsConfig(BaseModel):
    limit: int = 1000
    allow_delete: bool = False
    allow_update: bool = False
    allow_drop: bool = False
    allow_insert: bool = False

class ModelConfig(BaseModel):
    model_provider: str
    dialect: str
