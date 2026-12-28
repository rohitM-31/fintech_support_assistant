
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

from app.retriever import retrieve_documents

load_dotenv()


def answer_question(question):
    api_key = os.getenv("GOOGLE_API_KEY")

    if not api_key:
        raise ValueError("GOOGLE_API_KEY is missing in .env")

    if not question or not question.strip():
        raise ValueError("Question cannot be empty")

    # Step 1: Retrieve relevant documents
    results = retrieve_documents(question, k=4)

    if not results:
        return {
            "answer": "I could not find relevant information in the provided documents.",
            "sources": []
        }

    # Step 2: Prepare context and unique sources
    context_parts = []
    sources = []

    for document, score in results:
        content = document.page_content.strip()

        if content:
            context_parts.append(content)

        source = document.metadata.get("source", "Unknown")
        page = document.metadata.get("page")

        source_item = {
            "source": os.path.basename(str(source)),
            "page": int(page) + 1 if page is not None else None
        }

        if source_item not in sources:
            sources.append(source_item)

    context = "\n\n".join(context_parts)

    if not context.strip():
        return {
            "answer": "I could not find relevant information in the provided documents.",
            "sources": []
        }

    # Step 3: Grounded prompt
    prompt = f"""
You are FinBase's customer support assistant.

Answer the question using ONLY the information in the context.

Rules:
- Never invent financial information.
- Do not use outside knowledge.
- If information is unavailable, clearly say so.
- Explain the answer in simple language.
- Preserve financial values and percentages accurately.
- Cite the source section when possible.

DOCUMENT CONTEXT:
{context}

CUSTOMER QUESTION:
{question}

ANSWER:
"""

    # Step 4: Generate answer using Gemini
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        google_api_key=api_key
    )

    response = llm.invoke(prompt)
    answer = response.content

    # Step 5: Handle Gemini response
    if isinstance(answer, list):
        answer = "\n".join(
            str(item.get("text", "")) if isinstance(item, dict)
            else str(item)
            for item in answer
        )

    # Step 6: Return answer and sources
    return {
        "answer": str(answer),
        "sources": sources
    }


if __name__ == "__main__":
    question = input("Ask a financial question: ")

    try:
        result = answer_question(question)

        print("\nANSWER:")
        print(result["answer"])

        print("\nSOURCES:")
        for source in result["sources"]:
            print(source)

    except Exception as error:
        print("Error:", str(error))
