import chromadb
from chromadb.config import Settings
from ..config import settings
import os

def get_chroma(path: str = None):
    p = path or settings.vector_store
    os.makedirs(p, exist_ok=True)
    client = chromadb.PersistentClient(path=p, settings=Settings(anonymized_telemetry=False))
    return client

def ensure_collection(client, name: str):
    try:
        return client.get_collection(name)
    except Exception:
        return client.create_collection(name)
