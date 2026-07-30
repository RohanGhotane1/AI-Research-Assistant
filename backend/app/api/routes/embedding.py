from fastapi import APIRouter

from app.schemas.embedding import EmbeddingResponse
from app.services.document_service import DocumentService
from app.services.embedding_service import EmbeddingService

router = APIRouter()


@router.get(
    "/documents/{filename}/embeddings",
    response_model=EmbeddingResponse,
)
async def generate_embeddings(filename: str):

    chunks = DocumentService.chunk_document(filename)

    embeddings = EmbeddingService.generate_embeddings(chunks)

    return EmbeddingResponse(
        filename=filename,
        total_chunks=len(chunks),
        embedding_dimension=len(embeddings[0]),
    )
