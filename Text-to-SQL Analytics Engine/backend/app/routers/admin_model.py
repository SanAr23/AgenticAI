from fastapi import APIRouter
from ..models.dto import ModelConfig
from ..config import settings

router = APIRouter(prefix='/admin/config')

@router.get('', response_model=ModelConfig)
def get_model():
    return ModelConfig(model_provider=settings.model_provider, dialect=settings.dialect)

@router.put('', response_model=ModelConfig)
def put_model(cfg: ModelConfig):
    settings.model_provider = cfg.model_provider
    settings.dialect = cfg.dialect
    return cfg
