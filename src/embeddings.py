from typing import List
from sentence_transformers import SentenceTransformer


class EmbeddingManager:
    def __init__(self,
                 model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
        self.model = SentenceTransformer(model_name)

    def embed_documents(self, texts: List[str]):
        return self.model.encode(texts)

    def embed_query(self, query: str):
        return self.model.encode([query])[0]
