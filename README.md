# Second Brain

A personal knowledge system that helps you store information and find it when you need it.

Second Brain is a project I'm building to bring documents and knowledge into one place. The idea is simple: upload your documents, let the system process them, and eventually ask questions about their contents instead of searching through files manually.

## What it does

The current focus is building the backend and the foundation for document-based AI search.

**Implemented**
- User registration and login.
- JWT-based authentication and protected API endpoints.
- Password hashing and user-specific access.
- PDF, DOCX and TXT document uploads.
- Text extraction from uploaded documents.
- Splitting extracted text into smaller chunks.
- Generating 768-dimensional embeddings using EmbeddingGemma.
- PostgreSQL database integration with SQLAlchemy and Alembic.
- pgvector setup for storing and searching embeddings.

**In progress**
- Saving document chunks and embeddings in PostgreSQL.
- Semantic search across uploaded documents.
- Building the RAG pipeline for question answering.

## Tech Stack

| Technology | Used for |
|---|---|
| Python 3.13 | Backend |
| FastAPI | REST API |
| PostgreSQL | Database |
| SQLAlchemy | Database operations |
| Alembic | Database migrations |
| pgvector | Vector storage and similarity search |
| Ollama | Running AI models locally |
| EmbeddingGemma | Text embeddings |
| Qwen3 4B | Planned answer generation |
| HTTPX | Communicating with Ollama |
| uv | Python package management |

## How it works

The planned document question-answering flow:

```text
        Upload Document
               |
               v
        Extract Text
               |
               v
        Split into Chunks
               |
               v
       Generate Embeddings
               |
               v
     Store in PostgreSQL
          + pgvector
               |
               v
       User Asks a Question
               |
               v
      Find Relevant Chunks
               |
               v
       Generate an Answer
          Using Qwen3
```

## Project Structure

```text
Second-Brain/
│
├── app/
│   ├── core/          # Authentication and security
│   ├── crud/          # Database operations
│   ├── models/        # Database models
│   ├── routers/       # API endpoints
│   ├── services/      # Extraction, chunking and embeddings
│   ├── schemas/       # Request and response schemas
│   └── main.py
│
├── alembic/           # Database migrations
├── uploads/           # Uploaded documents (local)
├── pyproject.toml
├── uv.lock
└── README.md
```

## Running Locally

**Requirements:** Python 3.13, PostgreSQL, Git, uv and Ollama.

1. Clone the repository:

```bash
git clone https://github.com/Kartik-clould/Second-Brain.git
cd Second-Brain
```

2. Create the virtual environment and install dependencies:

```bash
uv sync
```

3. Configure the required environment variables in `app/.env`, including your PostgreSQL connection URL and authentication secret.

4. Make sure PostgreSQL is running and the required database is configured. Install and enable the pgvector extension.

5. Run migrations:

```bash
uv run alembic upgrade head
```

6. Start the API:

```bash
uv run uvicorn app.main:app --reload
```

Open **http://127.0.0.1:8000/docs** to explore and test the API.

## Current Status

This project is under active development. The backend foundation, authentication, document extraction, chunking, embedding generation, and vector database setup are in place. The next major step is connecting these components into a complete document retrieval pipeline.

---

**Built as a BCA project by Kartik Pillaram.**

[GitHub Repository](https://github.com/Kartik-clould/Second-Brain)
