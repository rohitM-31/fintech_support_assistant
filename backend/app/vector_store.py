
from pathlib import Path

from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

from app.ingest import load_pdf
from app.chunking import split_documents

CHROMA_PATH = "vector_store/chroma_db"
COLLECTION_NAME = "fintech_documents"


def create_vector_store():
    print("Loading PDFs...")
    documents = load_pdf()

    print("\nCreating chunks...")
    chunks = split_documents(documents)

    print("\nLoading embedding model...")
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    print("\nCreating ChromaDB vector database...")

    Path(CHROMA_PATH).mkdir(parents=True, exist_ok=True)

    vector_db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PATH
    )

    print("\nVector database created successfully!")
    print("Total chunks stored:", len(chunks))

    return vector_db


if __name__ == "__main__":
    create_vector_store()
