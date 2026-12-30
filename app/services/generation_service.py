import httpx

OLLAMA_URL = "http://localhost:11434/api/chat"
GENERATION_MODEL = "qwen3.5:4b"


async def generate_answer(
    question: str,
    context: str
) -> str:

    if not question or not question.strip():
        raise ValueError("Question cannot be empty.")

    if not context or not context.strip():
        raise ValueError("Context cannot be empty.")

    messages = [
        {
            "role": "system",
            "content": (
                "You are a helpful document assistant. "
                "Answer the user's question using only the "
                "provided document context. "
                "If the answer cannot be found in the context, "
                "clearly say that the information is not available "
                "in the uploaded documents. "
                "Do not invent or assume information."
            )
        },
        {
            "role": "user",
            "content": (
                f"Document Context:\n{context}\n\n"
                f"Question:\n{question}"
            )
        }
    ]

    payload = {
        "model": GENERATION_MODEL,
        "messages": messages,
        "stream": False,
        "think": False
    }

    async with httpx.AsyncClient(timeout=120.0) as client:

        response = await client.post(
            OLLAMA_URL,
            json=payload
        )

        response.raise_for_status()

        result = response.json()

    answer = result["message"]["content"]

    return answer.strip()