import uuid
from typing import List, Dict, Any
import chromadb


class VectorStore:
    def __init__(self,
                 collection_name: str,
                 persist_directory: str):

        self.client = chromadb.PersistentClient(path=persist_directory)
        self.collection = self.client.get_or_create_collection(
            name=collection_name
        )

    def add_documents(self,
                      documents: List[str],
                      metadatas: List[Dict[str, Any]],
                      embeddings):

        ids = [str(uuid.uuid4()) for _ in documents]

        self.collection.add(
            ids=ids,
            documents=documents,
            metadatas=metadatas,
            embeddings=[e.tolist() for e in embeddings]
        )

    def query(self, query_embedding, top_k: int = 5):
        return self.collection.query(
            query_embeddings=[query_embedding.tolist()],
            n_results=top_k
        )

    def count(self):
        return self.collection.count()
