# 🚀 RAG Prototype

A simple Retrieval-Augmented Generation (RAG) system built using:

- LangChain
- ChromaDB
- Sentence Transformers
- Groq LLM
- uv (Python package manager)

---

## 📌 Features

- 📄 Load PDF documents
- ✂️ Split into chunks
- 🔎 Store embeddings in ChromaDB
- 🤖 Query using Groq LLM
- ⚡ Fast local vector search

---

## 🛠 Requirements

- Python 3.11+ (Recommended)
- uv package manager

Install uv:

```bash
pip install uv
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```bash
git clone <your-repo-url>
cd rag_prototype
```

### 2️⃣ Install dependencies

```bash
uv sync
```

This will:
- Create a virtual environment
- Install all dependencies

---

### 3️⃣ Add Environment Variables

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_api_key_here
```

---

### 4️⃣ Run the Application

```bash
uv run python main.py
```

You should see:

```
🚀 Starting RAG System...
```

---

## 📂 Project Structure

```
rag_prototype/
│
├── main.py
├── pyproject.toml
├── uv.lock
├── .env
├── data/
│   └── your_pdfs_here.pdf
└── src/
    ├── config.py
    ├── document_processor.py
    ├── embeddings.py
    ├── rag_pipeline.py
    ├── retriever.py
    └── vector_store.py
```

---

## 🔄 Re-index Documents

If you change PDFs and want to rebuild embeddings:

- Delete the vector store directory
- Run the app again

---

## 🧠 Tech Stack

- LangChain
- ChromaDB
- SentenceTransformers (all-MiniLM-L6-v2)
- Groq LLM
- Python 3.11+

---

## 📌 Notes

- First run may take time due to model download.
- Embeddings are cached locally.
- Designed for hackathon / prototype use.

---

## 👨‍💻 Author

Saswata Roy
