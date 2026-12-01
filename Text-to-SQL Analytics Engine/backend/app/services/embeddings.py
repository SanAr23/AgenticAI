from __future__ import annotations

from typing import Optional, Protocol, List

from ..config import settings


class Embedder(Protocol):
    def encode(self, texts: List[str]):
        ...


class _HashingEmbedder:
    def __init__(self, n_features: int = 384):
        from sklearn.feature_extraction.text import HashingVectorizer

        self._n_features = n_features
        self._vec = HashingVectorizer(
            n_features=n_features,
            alternate_sign=False,
            norm=None,
            lowercase=True,
            stop_words=None,
        )

    def encode(self, texts: List[str]):
        import numpy as np

        mat = self._vec.transform(texts)
        arr = mat.toarray().astype("float32", copy=False)
        norms = np.linalg.norm(arr, axis=1, keepdims=True)
        norms[norms == 0] = 1.0
        return arr / norms


class _LazySentenceTransformer:
    def __init__(self, model_name: str):
        self._model_name = model_name
        self._inner = None
        self._fallback = None

    def _get_inner(self):
        if self._fallback is not None:
            return self._fallback
        if self._inner is not None:
            return self._inner

        try:
            from sentence_transformers import SentenceTransformer

            # Avoid network calls at startup; if the model isn't cached locally,
            # we'll fall back to a lightweight local embedder.
            self._inner = SentenceTransformer(self._model_name, local_files_only=True)
            return self._inner
        except Exception:
            self._fallback = _HashingEmbedder()
            return self._fallback

    def encode(self, texts: List[str]):
        return self._get_inner().encode(texts)


_embedder: Optional[Embedder] = None


def get_embedder() -> Embedder:
    global _embedder
    if _embedder is None:
        _embedder = _LazySentenceTransformer(settings.embeddings_model)
    return _embedder
