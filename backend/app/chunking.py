
import re
from langchain_text_splitters import RecursiveCharacterTextSplitter
from app.ingest import load_pdf


def clean_documents(documents):
    for document in documents:
        text = document.page_content

        # Remove unnecessary spaces
        text = re.sub(r"[ \t]+", " ", text)

        # Remove excessive blank lines
        text = re.sub(r"\n{3,}", "\n\n", text)

        document.page_content = text.strip()

    return documents


def split_documents(documents):
    documents = clean_documents(documents)

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=150,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)

    print(f"\nTotal pages: {len(documents)}")
    print(f"Total chunks: {len(chunks)}")

    for index, chunk in enumerate(chunks[:3]):
        print(f"\n--- Chunk {index + 1} ---")
        print(chunk.page_content[:500])
        print("Metadata:", chunk.metadata)

    return chunks


if __name__ == "__main__":
    documents = load_pdf()
    chunks = split_documents(documents)
