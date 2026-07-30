from fastapi import APIRouter

from app.schemas.chunk import ChunkResponse
from app.services.document_service import DocumentService

router = APIRouter()


@router.get(
    "/documents/{filename}/chunks",
    response_model=ChunkResponse,
)
async def chunk_document(filename: str):

    chunks = DocumentService.chunk_document(filename)

    return ChunkResponse(
        filename=filename,
        chunks=chunks,
        total_chunks=len(chunks),
    )
