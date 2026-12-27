
import asyncio
import numpy as np

from app.services.embedding_service import generate_embeddings


async def main():

    # Sample sentences
    sentences = [
        "The cat is sleeping on the sofa.",
        "A kitten is resting on the couch.",
        "The stock market closed higher today.",
        "I enjoy playing cricket with my friends."
    ]

    # Generate embeddings using EmbeddingGemma
    embeddings = await generate_embeddings(sentences)

    # Convert embeddings into NumPy arrays
    embeddings = np.array(embeddings)

    # Check the number of embeddings
    print("Number of embeddings:", len(embeddings))

    # Check vector dimensions
    print("Embedding dimensions:", embeddings.shape[1])

    # Function to calculate cosine similarity
    def cosine_similarity(vector_a, vector_b):

        dot_product = np.dot(vector_a, vector_b)

        magnitude_a = np.linalg.norm(vector_a)
        magnitude_b = np.linalg.norm(vector_b)

        similarity = dot_product / (magnitude_a * magnitude_b)

        return similarity

    # Compare similar sentences
    similarity_ab = cosine_similarity(
        embeddings[0],
        embeddings[1]
    )

    # Compare unrelated sentences
    similarity_ac = cosine_similarity(
        embeddings[0],
        embeddings[2]
    )

    similarity_ad = cosine_similarity(
        embeddings[0],
        embeddings[3]
    )

    print("\nCosine Similarity Results")

    print("Cat vs Kitten:", similarity_ab)
    print("Cat vs Stock Market:", similarity_ac)
    print("Cat vs Cricket:", similarity_ad)


asyncio.run(main())
