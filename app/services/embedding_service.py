

import httpx


OLLAMA_URL = "http://localhost:11434/api/embed"

EMBEDDING_MODEL = "embeddinggemma"


async def generate_embedding(text: str) -> list[float]:

    if not text or not text.strip():
        raise ValueError("Text cannot be empty.")

    payload = {
        "model": EMBEDDING_MODEL,
        "input": text
    }

    async with httpx.AsyncClient(timeout=60.0) as client:

        response = await client.post(
            OLLAMA_URL,
            json=payload
        )

        response.raise_for_status()

        result = response.json()

    embedding = result["embeddings"][0]

    return embedding



async def generate_embeddings(texts: list[str]) -> list[list[float]]:

    if not texts:
        raise ValueError("Text list cannot be empty.")

    if any(not text.strip() for text in texts):
        raise ValueError("Texts cannot contain empty values.")

    payload = {
        "model": EMBEDDING_MODEL,
        "input": texts
    }

    async with httpx.AsyncClient(timeout=120.0) as client:

        response = await client.post(
            OLLAMA_URL,
            json=payload
        )

        response.raise_for_status()

        result = response.json()

    embeddings = result["embeddings"]

    if len(embeddings) != len(texts):
        raise ValueError("Number of embeddings does not match input texts.")

    return embeddings
