import os
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader


class DocumentProcessor:
    def __init__(self,
                 chunk_size: int = 400,
                 chunk_overlap: int = 50):

        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap
        )

    def load_pdfs_from_folder(self, folder_path: str):

        pdf_files = [
            os.path.join(folder_path, file)
            for file in os.listdir(folder_path)
            if file.endswith(".pdf")
        ]

        if not pdf_files:
            raise ValueError("No PDF files found in folder.")

        all_docs = []

        for path in pdf_files:
            loader = PyPDFLoader(path)
            docs = loader.load()
            all_docs.extend(docs)

        return all_docs

    def split_documents(self, documents):
        return self.splitter.split_documents(documents)
