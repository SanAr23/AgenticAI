from fastapi import APIRouter
from ..models.dto import Example, ExamplesListResponse
from ..core.examples_retriever import ExamplesStore
from ..config import settings

router = APIRouter(prefix='/admin/examples')
store = ExamplesStore(settings.vector_store)

@router.get('', response_model=ExamplesListResponse)
def list_examples():
    return {'examples': [Example(**{k: v for k, v in e.get('metadata', {}).items() if k in ('id','question','sql','notes')}) for e in store.list()]}

@router.post('', response_model=Example)
def add_example(ex: Example):
    eid = store.add(ex.dict())
    ex.id = eid
    return ex

@router.delete('/{example_id}')
def delete_example(example_id: str):
    store.delete(example_id)
    return {'status': 'ok'}
