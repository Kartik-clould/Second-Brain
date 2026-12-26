
import asyncio

from app.services.document_chunker import chunk_text
from app.services.embedding_service import generate_embeddings


async def main():

    sample_text = """
    Artificial Intelligence is changing the world.
    Machine Learning is a part of Artificial Intelligence.
    Deep Learning uses neural networks to learn patterns.
    Natural Language Processing helps computers understand human language.
    Data Science involves collecting and analyzing data.
    Python is widely used for machine learning applications.
    """

    # Step 1: Generate chunks
    chunks = chunk_text(
        sample_text,
        chunk_size=10,
        overlap=3
    )

    print("Total chunks:", len(chunks))

    # Step 2: Generate all embeddings together
    embeddings = await generate_embeddings(chunks)

    # Step 3: Verify results
    print("Total embeddings:", len(embeddings))

    print("Vector dimensions:", len(embeddings[0]))

    print("\nEmbedding details:")

    for i, embedding in enumerate(embeddings, start=1):
        print(f"Chunk {i}: {len(embedding)} dimensions")

    print("\nFirst 5 values of first embedding:")
    print(embeddings[0][:5])


asyncio.run(main())
