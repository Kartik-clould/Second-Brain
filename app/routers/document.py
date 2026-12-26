
import uuid
from pathlib import Path
from io import BytesIO
import zipfile

from docx import document
from fastapi import APIRouter, Depends, UploadFile, File, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.core.dependencies import get_current_user
from app.models.user import User
from app.models.document import Document

from app.services.document_extractor import (
    extract_text_from_pdf,
    extract_text_from_docx,
    extract_text_from_txt
)
from app.services.document_chunker import chunk_text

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

        # Save document information in the database
        document = Document(
            user_id=current_user.id,
            filename=original_filename,
            storage_path=str(file_path),
            file_type=ALLOWED_EXTENSIONS[extension],
            file_size=len(content),
            status="processed"
        )

        db.add(document)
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
        "chunks": chunks
    }
