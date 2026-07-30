from fastapi import APIRouter
from fastapi import File
from fastapi import HTTPException
from fastapi import UploadFile

from app.schemas.upload import UploadResponse
from app.services.document_service import DocumentService
from app.services.embedding_service import EmbeddingService
from app.services.chroma_service import ChromaService

router = APIRouter()


@router.post(
    "/upload",
    response_model=UploadResponse,
)
async def upload_pdf(
    file: UploadFile = File(...)
):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="No file selected.",
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed.",
        )

    filename = await DocumentService.save_document(file)

    # Extract & chunk
    chunks = DocumentService.chunk_document(filename)

    # Generate embeddings
    embeddings = EmbeddingService.generate_embeddings(chunks)

    # Store in Chroma
    ChromaService.store_document(
        filename,
        chunks,
        embeddings,
    )

    return UploadResponse(
        success=True,
        filename=filename,
        message="PDF uploaded and indexed successfully.",
    )
