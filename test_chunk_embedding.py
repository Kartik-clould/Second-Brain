
import asyncio

from app.services.document_chunker import chunk_text
from app.services.embedding_service import generate_embeddings


async def main():

    # Sample document text
    text = """
    Python is a popular programming language.
    It is widely used in artificial intelligence and machine learning.

    Machine learning allows computers to learn from data.
    It is used in recommendation systems and prediction models.

    Artificial intelligence is changing the technology industry.
    Python provides many libraries for AI development.
    """

    # Step 1: Divide the document into chunks
    chunks = chunk_text(
        text,
        chunk_size=15,
        overlap=3
    )

    print("Total chunks:", len(chunks))

    # Step 2: Generate embeddings for all chunks
    embeddings = await generate_embeddings(chunks)

    print("Total embeddings:", len(embeddings))

    # Step 3: Associate each chunk with its embedding
    chunk_data = []

    for index, chunk in enumerate(chunks):

        chunk_info = {
            "chunk_index": index,
            "chunk_text": chunk,
            "embedding": embeddings[index]
        }

        chunk_data.append(chunk_info)

    # Step 4: Validate the results
    print("\nValidation Results")

    print(
        "Chunks and embeddings match:",
        len(chunks) == len(embeddings)
    )

    print(
        "All embeddings have 768 dimensions:",
        all(len(item["embedding"]) == 768 for item in chunk_data)
    )

    # Step 5: Display the results
    for item in chunk_data:

        print("\nChunk Index:", item["chunk_index"])
        print("Chunk Text:", item["chunk_text"])
        print("Embedding Dimensions:", len(item["embedding"]))


asyncio.run(main())
