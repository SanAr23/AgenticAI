import yaml
from typing import Dict, List

DATA_DICT_PATH = './backend/app/db/data_dictionary.yml'

def link(nl: str) -> Dict:
    with open(DATA_DICT_PATH, 'r') as f:
        dd = yaml.safe_load(f)
    synonyms = dd.get('synonyms', {})
    tables = set()
    columns = set()
    ambiguities = []
    lower = nl.lower()
    for term, mapping in synonyms.items():
        if term in lower:
            t = mapping.get('table')
            c = mapping.get('column')
            if isinstance(t, list) or isinstance(c, list):
                ambiguities.append({term: mapping})
            if t and not isinstance(t, list):
                tables.add(t)
            if c and not isinstance(c, list):
                columns.add(c)
    return {'tables': sorted(tables), 'columns': sorted(columns), 'ambiguities': ambiguities}
