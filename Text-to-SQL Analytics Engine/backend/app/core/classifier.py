import re
from typing import Dict, List

SUPPORTED_VERBS = ['show','list','find','get','count','top','average','sum','which','who','what','how','any','are','is']
TABLE_KEYWORDS = {
    'customers': ['customer','customers','user','users','buyer','buyers'],
    'products': ['product','products','item','items','sku'],
    'orders': ['order','orders','purchase','purchases','sale','sales'],
    'order_items': ['order item','order items','line item','lines'],
    'payments': ['payment','payments','transaction','transactions'],
    'shipments': ['shipment','shipments','delivery','deliveries']
}

COLUMN_KEYWORDS = {
    'total_amount': ['total','amount','order total','revenue'],
    'quantity': ['qty','quantity','count'],
    'unit_price': ['price','unit price','cost'],
}

def classify(nl: str) -> Dict:
    q = nl.lower()
    verb = q.split()[0] if q else ''
    if verb not in SUPPORTED_VERBS:
        return {'supported': False, 'reason': f"Unsupported operation '{verb}'"}
    tables = set()
    for tbl, kws in TABLE_KEYWORDS.items():
        if any(kw in q for kw in kws):
            tables.add(tbl)
    columns = set()
    for col, kws in COLUMN_KEYWORDS.items():
        if any(kw in q for kw in kws):
            columns.add(col)
    return {'supported': True, 'query_type': verb, 'tables_mentioned': sorted(tables), 'columns_mentioned': sorted(columns)}
