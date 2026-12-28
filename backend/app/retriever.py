
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings

CHROMA_PATH = "vector_store/chroma_db"
COLLECTION_NAME = "fintech_documents"


def get_vector_store():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vector_db = Chroma(
        collection_name=COLLECTION_NAME,
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

    return vector_db


def retrieve_documents(question, k=4):
    vector_db = get_vector_store()

    results = vector_db.similarity_search_with_score(
        question,
        k=k
    )

    print(f"\nQuestion: {question}")
    print("\nRetrieved documents:")

    for index, (document, score) in enumerate(results):
        print(f"\n--- Result {index + 1} ---")
        print("Content:", document.page_content[:500])
        print("Source:", document.metadata.get("source"))
        print("Page:", document.metadata.get("page"))
        print("Distance:", score)

    return results


if __name__ == "__main__":
    question = input("Ask a financial question: ")
    retrieve_documents(question)
