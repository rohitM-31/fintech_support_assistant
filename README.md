# FinBase – AI-Powered Financial Customer Support Assistant

## Project Overview

FinBase is an AI-powered customer support assistant that uses Retrieval-Augmented Generation (RAG) to answer customer questions about Fixed Deposits and Wealth Management products.

The application processes financial policy documents, converts their content into vector embeddings, retrieves relevant information based on customer queries, and generates accurate, context-aware answers using Google's Gemini LLM.

The assistant provides source document names and page numbers to improve transparency and answer traceability.

## Key Features

- **PDF Document Ingestion:** Extracts text from financial policy PDF documents.
- **Text Cleaning:** Cleans extracted text before processing.
- **Text Chunking:** Splits documents into smaller overlapping chunks.
- **Semantic Search:** Uses vector embeddings to retrieve relevant document content.
- **Vector Database:** Stores document embeddings using ChromaDB.
- **AI-Powered Answers:** Uses Gemini to generate responses based only on retrieved context.
- **Source References:** Displays source PDF filenames and page numbers.
- **REST API:** Provides a FastAPI endpoint for answering questions.
- **Chat Interface:** React-based interface for interacting with the assistant.

## Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python |
| Frontend | React.js, JavaScript, CSS |
| Backend | FastAPI |
| LLM | Google Gemini |
| LLM Framework | LangChain |
| Embedding Model | Sentence Transformers – all-MiniLM-L6-v2 |
| Vector Database | ChromaDB |
| PDF Processing | PyPDF |
| API Testing | Swagger UI |

## Project Structure

```text
Hiring_Assessments/
│
├── backend/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── ingest.py
│   │   ├── chunking.py
│   │   ├── vector_store.py
│   │   ├── retriever.py
│   │   ├── qa.py
│   │   └── main.py
│   │
│   ├── data/
│   │   └── financial_documents/
│   │       └── sample_1.pdf
│   │
│   ├── vector_store/
│   │   └── chroma_db/
│   │
│   ├── .env
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   ├── package.json
│   └── index.html
│
├── README.md
└── .gitignore
```

## How It Works

The application follows a Retrieval-Augmented Generation pipeline.

1. **Document Ingestion:** Loads financial policy PDFs using PyPDFLoader.
2. **Text Cleaning:** Removes unnecessary spaces and formatting inconsistencies.
3. **Text Chunking:** Splits the extracted text into manageable chunks using RecursiveCharacterTextSplitter.
4. **Embedding Generation:** Converts text chunks into numerical vectors using Sentence Transformers.
5. **Vector Storage:** Stores embeddings and document metadata in ChromaDB.
6. **Retrieval:** Searches for the most relevant chunks using semantic similarity.
7. **Answer Generation:** Passes retrieved content and the customer's question to Gemini.
8. **Source Attribution:** Returns the generated answer with source document names and page numbers.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd Hiring_Assessments
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

### 3. Configure Environment Variables

Create a `.env` file inside the backend directory:

```env
GOOGLE_API_KEY=your_google_gemini_api_key
```

Replace the placeholder with your actual Gemini API key.

**Important:** Never commit your actual API key to GitHub.

### 4. Add Financial Documents

Place your financial PDF documents inside:

```text
backend/data/financial_documents/
```

### 5. Ingest Documents

From the backend directory, run:

```bash
python -m app.ingest
```

### 6. Create Text Chunks

```bash
python -m app.chunking
```

### 7. Generate Embeddings and Store in ChromaDB

```bash
python -m app.vector_store
```

### 8. Start the Backend Server

```bash
python -m uvicorn app.main:app --reload --port 8000
```

Backend URL:

http://localhost:8000

Swagger API documentation:

http://localhost:8000/docs

## Frontend Setup

Open a separate terminal:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Frontend URL:

http://localhost:5173

## API Documentation

### Ask a Question

**Endpoint:**

```http
POST /ask
```

**Request Body:**

```json
{
  "question": "What is the maximum instant redemption limit for liquid funds?"
}
```

**Sample Response:**

```json
{
  "answer": "The liquid fund instant redemption limit is up to ₹50,000 per day.",
  "sources": [
    {
      "source": "sample_1.pdf",
      "page": 4
    },
    {
      "source": "sample_1.pdf",
      "page": 5
    }
  ]
}
```

### Health Check

```http
GET /health
```

## Example Questions

- What is the minimum deposit amount for Fixed Deposits?
- What is the maximum Fixed Deposit booking amount?
- What is the additional interest rate for senior citizens?
- What is the penalty for premature FD withdrawal?
- What is the TDS threshold for senior citizens?
- What is the minimum SIP investment amount?
- What is the maximum instant redemption limit for liquid funds?
- How can customers redeem digital gold?

## Security Considerations

- API keys are stored in environment variables.
- Financial answers are generated using retrieved document context.
- The assistant is instructed not to invent financial information.
- Source references are returned alongside generated answers.

## Future Improvements

- Support for multiple financial document formats.
- Improved retrieval using hybrid search and reranking.
- Conversation history and contextual follow-up questions.
- Automated evaluation of retrieval accuracy and answer groundedness.
- Deployment to a cloud platform.
- More comprehensive document citation and section-level references.

## Author

Developed as an AI/ML Engineering assignment.

**Project:** FinBase – AI-Powered Financial Customer Support Assistant