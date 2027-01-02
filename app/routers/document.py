
import uuid
from pathlib import Path
from io import BytesIO
import zipfile

from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.document import Document
from app.models.document_chunk import DocumentChunk

from app.services.document_extractor import (
    extract_text_from_pdf,
    extract_text_from_docx,
    extract_text_from_txt
)
from app.services.document_chunker import chunk_text

from app.services.embedding_service import (
    generate_embeddings,
    generate_embedding
)

from app.services.retrieval_service import search_similar_chunks

from app.schemas.document import DocumentSearchRequest

from app.services.generation_service import generate_answer

from app.schemas.document import (
    DocumentSearchRequest,
    DocumentResponse
)



router = APIRouter(prefix="/documents", tags=["Documents"])


UPLOAD_DIR = Path(__file__).resolve().parents[2] / "uploads"
UPLOAD_DIR.mkdir(parents=True, exist_ok=True)

MAX_FILE_SIZE = 10 * 1024 * 1024

ALLOWED_EXTENSIONS = {
    ".pdf": "application/pdf",
    ".docx": "application/vnd.openxmlformats-officedocument.wordprocessingml.document",
    ".txt": "text/plain"
}


@router.post("/upload")
async def upload_document(
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is required"
        )

    original_filename = file.filename.replace("\\", "/").split("/")[-1]
    extension = Path(original_filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Only PDF, DOCX and TXT files are allowed"
        )

    content = bytearray()

    while True:
        chunk = await file.read(1024 * 1024)

        if not chunk:
            break

        content.extend(chunk)

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=413,
                detail="File size cannot exceed 10 MB"
            )

    if not content:
        raise HTTPException(
            status_code=400,
            detail="Empty files are not allowed"
        )

    if extension == ".pdf":
        if not content.startswith(b"%PDF-"):
            raise HTTPException(
                status_code=400,
                detail="Invalid PDF file"
            )

    elif extension == ".docx":
        try:
            with zipfile.ZipFile(BytesIO(content)) as docx:
                if (
                    "[Content_Types].xml" not in docx.namelist()
                    or "word/document.xml" not in docx.namelist()
                ):
                    raise ValueError("Invalid DOCX structure")

        except (zipfile.BadZipFile, ValueError):
            raise HTTPException(
                status_code=400,
                detail="Invalid DOCX file"
            )

    elif extension == ".txt":
        try:
            content.decode("utf-8")
        except UnicodeDecodeError:
            raise HTTPException(
                status_code=400,
                detail="TXT file must use UTF-8 encoding"
            )

    unique_filename = f"{uuid.uuid4()}{extension}"
    file_path = UPLOAD_DIR / unique_filename

    try:
        file_path.write_bytes(content)

        # Extract text from the uploaded document
        if extension == ".pdf":
            extracted_text = extract_text_from_pdf(str(file_path))

        elif extension == ".docx":
            extracted_text = extract_text_from_docx(str(file_path))

        elif extension == ".txt":
            extracted_text = extract_text_from_txt(str(file_path))

        # Check whether readable text was extracted
        if not extracted_text.strip():
            raise HTTPException(
                status_code=422,
                detail="No readable text found in the document"
            )

        # Divide extracted text into chunks
        chunks = chunk_text(extracted_text)

        # Generate embeddings for all chunks
        embeddings = await generate_embeddings(chunks)

        # Create document database record
        document = Document(
            user_id=current_user.id,
            filename=original_filename,
            storage_path=str(file_path),
            file_type=ALLOWED_EXTENSIONS[extension],
            file_size=len(content),
            status="processed"
        )

        db.add(document)
        db.flush()

        # Create database records for every chunk
        for index, (chunk, embedding) in enumerate(
            zip(chunks, embeddings)
        ):

            document_chunk = DocumentChunk(
                document_id=document.id,
                chunk_index=index,
                chunk_text=chunk,
                embedding=embedding
            )

            db.add(document_chunk)

        # Save document and all its chunks together
        db.commit()
        db.refresh(document)

    except HTTPException:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise

    except Exception:
        db.rollback()
        file_path.unlink(missing_ok=True)
        raise

    finally:
        await file.close()

    return {
        "message": "Document uploaded and processed successfully",
        "document_id": str(document.id),
        "filename": document.filename,
        "file_size": document.file_size,
        "status": document.status,
        "chunk_count": len(chunks),
        "embeddings_generated": len(embeddings)
    }



@router.get("/", response_model=list[DocumentResponse])
def get_documents(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Fetch documents belonging to the logged-in user
    documents = (
        db.query(Document)
        .filter(Document.user_id == current_user.id)
        .order_by(Document.created_at.desc())
        .all()
    )

    return documents




@router.post("/search")
async def search_documents(
    request: DocumentSearchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Convert the user's question into an embedding
    query_embedding = await generate_embedding(request.query)

    # Search for similar chunks belonging to the logged-in user
    results = search_similar_chunks(
        db=db,
        query_embedding=query_embedding,
        user_id=current_user.id,
        top_k=request.top_k
    )

    return {
        "message": "Semantic search completed successfully",
        "query": request.query,
        "total_results": len(results),
        "results": results
    }


@router.post("/ask")
async def ask_documents(
    request: DocumentSearchRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Convert the user's question into an embedding
    query_embedding = await generate_embedding(request.query)

    # Retrieve relevant chunks from the user's documents
    results = search_similar_chunks(
        db=db,
        query_embedding=query_embedding,
        user_id=current_user.id,
        top_k=request.top_k,
        max_distance=0.60
    )

    # Handle the case where no matching chunks are found
    if not results:
        return {
            "message": "No relevant document content found",
            "query": request.query,
            "answer": "I couldn't find relevant information in your uploaded documents.",
            "sources": []
        }

    # Combine retrieved chunks into a single context
    context = "\n\n".join(
        f"Source: {result['filename']}\n"
        f"Chunk: {result['chunk_index']}\n"
        f"Content: {result['chunk_text']}"
        for result in results
    )

    # Generate an answer using Qwen
    answer = await generate_answer(
        question=request.query,
        context=context
    )

    # Prepare source information
    sources = [
        {
            "filename": result["filename"],
            "chunk_index": result["chunk_index"],
            "cosine_distance": result["cosine_distance"],
            "content" : result["chunk_text"]
        }
        for result in results
    ]

    return {
        "message": "Answer generated successfully",
        "query": request.query,
        "answer": answer,
        "sources": sources
    }



@router.delete("/{document_id}")
def delete_document(
    document_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Find the document belonging to the logged-in user
    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.user_id == current_user.id
        )
        .first()
    )

    # Check whether the document exists
    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    # Get the physical file path before deleting the database record
    file_path = Path(document.storage_path)

    # Delete the document and its associated chunks from the database
    db.delete(document)
    db.commit()

    # Delete the physical file
    try:
        file_path.unlink(missing_ok=True)
        file_deleted = True

    except OSError:
        file_deleted = False

    return {
        "message": "Document deleted successfully"
        if file_deleted
        else "Document database records deleted, but physical file cleanup failed",
        "document_id": str(document_id),
        "file_deleted": file_deleted
    }



@router.get("/{document_id}", response_model=DocumentResponse)
def get_document(
    document_id: uuid.UUID,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    document = (
        db.query(Document)
        .filter(
            Document.id == document_id,
            Document.user_id == current_user.id
        )
        .first()
    )

    if not document:
        raise HTTPException(
            status_code=404,
            detail="Document not found"
        )

    return document


