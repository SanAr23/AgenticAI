from fastapi import APIRouter
from ..models.dto import GuardrailsConfig
from ..config import settings

router = APIRouter(prefix='/admin/guardrails')

@router.get('', response_model=GuardrailsConfig)
def get_guardrails():
    return GuardrailsConfig(
        limit=settings.guardrails.limit,
        allow_delete=settings.guardrails.allow_delete,
        allow_update=settings.guardrails.allow_update,
        allow_drop=settings.guardrails.allow_drop,
        allow_insert=settings.guardrails.allow_insert
    )

@router.put('', response_model=GuardrailsConfig)
def put_guardrails(cfg: GuardrailsConfig):
    settings.guardrails.limit = cfg.limit
    settings.guardrails.allow_delete = cfg.allow_delete
    settings.guardrails.allow_update = cfg.allow_update
    settings.guardrails.allow_drop = cfg.allow_drop
    settings.guardrails.allow_insert = cfg.allow_insert
    return cfg
