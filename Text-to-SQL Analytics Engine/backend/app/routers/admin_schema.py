from fastapi import APIRouter
from ..models.dto import AdminSchemaGetResponse, AdminSchemaPutRequest
import yaml

PATH = './backend/app/db/data_dictionary.yml'
router = APIRouter(prefix='/admin/schema')

@router.get('', response_model=AdminSchemaGetResponse)
def get_schema():
    with open(PATH, 'r') as f:
        data = yaml.safe_load(f)
    return {'data_dictionary': data}

@router.put('', response_model=AdminSchemaGetResponse)
def put_schema(req: AdminSchemaPutRequest):
    with open(PATH, 'w') as f:
        yaml.safe_dump(req.data_dictionary, f)
    return {'data_dictionary': req.data_dictionary}
