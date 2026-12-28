
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader

PDF_FOLDER = Path("data/financial_documents")

def load_pdf():
    pdf_files = list(PDF_FOLDER.glob("*.pdf"))

    if not pdf_files:
        raise FileNotFoundError(
            f"No PDF files found in: {PDF_FOLDER.resolve()}"
        )

    all_documents = []

    for pdf_file in pdf_files:
        print(f"\nLoading: {pdf_file.name}")

        loader = PyPDFLoader(str(pdf_file))
        documents = loader.load()

        all_documents.extend(documents)

        print(f"Pages loaded: {len(documents)}")

    print(f"\nTotal PDF files: {len(pdf_files)}")
    print(f"Total pages loaded: {len(all_documents)}")

    for index, document in enumerate(all_documents[:3]):
        print(f"\n--- Document Page {index + 1} ---")
        print(document.page_content[:500])
        print("Metadata:", document.metadata)

    return all_documents


if __name__ == "__main__":
    load_pdf()
