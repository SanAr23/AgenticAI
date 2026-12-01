import os
from typing import List, Dict
from . import sql_generator as sqlgen
from ..services.vector_store import get_chroma, ensure_collection
from ..services.embeddings import get_embedder

COLL_NAME = 'examples'

class ExamplesStore:
    def __init__(self, path: str):
        self.client = get_chroma(path)
        self.coll = ensure_collection(self.client, COLL_NAME)
        self.embedder = get_embedder()

    def add(self, example: Dict):
        doc_id = example.get('id') or os.urandom(8).hex()
        text = example['question'] + "\n" + example['sql']
        emb = self.embedder.encode([text])[0].tolist()
        self.coll.add(documents=[text], embeddings=[emb], ids=[doc_id], metadatas=[example])
        return doc_id

    def delete(self, doc_id: str):
        self.coll.delete(ids=[doc_id])

    def list(self) -> List[Dict]:
        res = self.coll.get()
        out = []
        for i, doc in enumerate(res.get('documents', [])):
            md = res['metadatas'][i] if res.get('metadatas') else {}
            out.append({**md, 'text': doc, 'id': res['ids'][i]})
        return out

    def query(self, text: str, k: int = 3) -> List[Dict]:
        qemb = self.embedder.encode([text])[0].tolist()
        res = self.coll.query(query_embeddings=[qemb], n_results=k)
        examples = []
        for i, doc in enumerate(res.get('documents', [[]])[0]):
            examples.append({
                'id': res['ids'][0][i],
                'text': doc,
                'metadata': res['metadatas'][0][i]
            })
        return examples

    def rebuild(self):
        pass
