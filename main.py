from src.config import PDF_DIR, VECTOR_DIR
from src.embeddings import EmbeddingManager
from src.vector_store import VectorStore
from src.document_processor import DocumentProcessor
from src.retriever import RAGRetriever
from src.rag_pipeline import RAGPipeline


def main():

    print("🚀 Starting RAG System...\n")

    embed_manager = EmbeddingManager()
    vector_store = VectorStore(
        collection_name="acme_rag",
        persist_directory=VECTOR_DIR
    )

    # Prevent duplicate indexing
    if vector_store.count() == 0:

        print("📄 Indexing PDFs...\n")

        processor = DocumentProcessor()

        raw_docs = processor.load_pdfs_from_folder(PDF_DIR)
        split_docs = processor.split_documents(raw_docs)

        texts = [doc.page_content for doc in split_docs]
        metadatas = [doc.metadata for doc in split_docs]

        embeddings = embed_manager.embed_documents(texts)
        vector_store.add_documents(texts, metadatas, embeddings)

        print(f"✅ Indexed {len(texts)} chunks\n")

    else:
        print("⚡ Collection already indexed. Skipping embedding.\n")

    print(f"📊 Total chunks in DB: {vector_store.count()}\n")

    retriever = RAGRetriever(vector_store, embed_manager)
    rag = RAGPipeline(retriever)

    while True:
        query = input("Ask something (or type 'exit'): ")

        if query.lower() == "exit":
            break

        answer = rag.generate(query)
        print("\n🤖 Answer:\n", answer, "\n")


if __name__ == "__main__":
    main()
