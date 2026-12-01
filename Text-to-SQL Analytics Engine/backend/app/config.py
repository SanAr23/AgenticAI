from pydantic import BaseModel
from pydantic_settings import BaseSettings
from typing import Optional

class Guardrails(BaseModel):
    limit: int = 1000
    allow_delete: bool = False
    allow_update: bool = False
    allow_drop: bool = False
    allow_insert: bool = False

class Settings(BaseSettings):
    model_provider: str = 'local'
    dialect: str = 'sqlite'
    embeddings_model: str = 'sentence-transformers/all-MiniLM-L6-v2'
    vector_store: str = './backend/app/examples_index'
    db_path: str = './backend/app/data/ecommerce.db'
    read_only: bool = False
    google_api_key: Optional[str] = None
    limit: int = 1000
    guardrails: Guardrails = Guardrails()

    class Config:
        env_prefix = ''
        env_file = '.env'

settings = Settings()
