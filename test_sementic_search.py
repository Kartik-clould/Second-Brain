
import asyncio

from app.database import SessionLocal
from app.models.document import Document

from app.services.embedding_service import generate_embedding
from app.services.retrieval_service import search_similar_chunks


async def main():

    # Question we want to search for
    query = "What are the tasks and milestones in the Library Book Due-Date Tracker project?"

    # Convert the question into an embedding
    query_embedding = await generate_embedding(query)

    print("Query embedding dimensions:", len(query_embedding))

    db = SessionLocal()

    try:

        # Find our uploaded document
        document = (
            db.query(Document)
            .filter(Document.filename == "Practical 1 (SPM).pdf")
            .first()
        )

        if document is None:
            print("Document not found.")
            return

        # Search only within this document owner's data
        results = search_similar_chunks(
            db=db,
            query_embedding=query_embedding,
            user_id=document.user_id,
            top_k=5
        )

        print("\nSearch Results")
        print("Total results:", len(results))

        for result in results:

            print("\n------------------------------")
            print("Filename:", result["filename"])
            print("Chunk Index:", result["chunk_index"])
            print("Cosine Distance:", result["cosine_distance"])
            print("Chunk Text:", result["chunk_text"])

    finally:
        db.close()


asyncio.run(main())
