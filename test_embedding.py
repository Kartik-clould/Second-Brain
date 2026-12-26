
import asyncio

from app.services.embedding_service import generate_embedding


async def main():

    text = "Machine learning is a branch of artificial intelligence."

    embedding = await generate_embedding(text)

    print("Embedding generated successfully!")

    print("Vector dimensions:", len(embedding))

    print("First 10 values:", embedding[:10])


asyncio.run(main())
