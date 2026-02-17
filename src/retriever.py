class RAGRetriever:
    def __init__(self, vector_store, embedding_manager):
        self.vector_store = vector_store
        self.embedding_manager = embedding_manager

    def retrieve(self, query: str, top_k: int = 5):

        query_embedding = self.embedding_manager.embed_query(query)
        results = self.vector_store.query(query_embedding, top_k)

        retrieved_docs = []

        if results["documents"]:
            for doc, meta in zip(
                results["documents"][0],
                results["metadatas"][0]
            ):
                retrieved_docs.append({
                    "content": doc,
                    "metadata": meta
                })

        return retrieved_docs
