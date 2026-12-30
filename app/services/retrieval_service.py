
import uuid

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.document import Document
from app.models.document_chunk import DocumentChunk


def search_similar_chunks(
    db: Session,
    query_embedding: list[float],
    user_id: uuid.UUID,
    top_k: int = 5
):

    if len(query_embedding) != 768:
        raise ValueError("Query embedding must contain 768 dimensions.")

    if top_k <= 0:
        raise ValueError("top_k must be greater than zero.")

    # Calculate cosine distance
    distance = DocumentChunk.embedding.cosine_distance(
        query_embedding
    ).label("cosine_distance")

    # Find the closest matching chunks belonging to this user
    statement = (
        select(
            DocumentChunk,
            Document.filename,
            distance
        )
        .join(
            Document,
            DocumentChunk.document_id == Document.id
        )
        .where(Document.user_id == user_id)
        .order_by(distance)
        .limit(top_k)
    )

    results = db.execute(statement).all()

    # Prepare the search results
    matching_chunks = []

    for chunk, filename, cosine_distance in results:

        matching_chunks.append({
            "chunk_id": str(chunk.id),
            "document_id": str(chunk.document_id),
            "filename": filename,
            "chunk_index": chunk.chunk_index,
            "chunk_text": chunk.chunk_text,
            "cosine_distance": float(cosine_distance)
        })

    return matching_chunks
