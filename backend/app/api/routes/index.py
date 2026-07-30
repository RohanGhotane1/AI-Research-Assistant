from fastapi import APIRouter

from app.schemas.index import IndexResponse
from app.services.chroma_service import ChromaService
from app.services.document_service import DocumentService
from app.services.embedding_service import EmbeddingService

router = APIRouter()


@router.post(
    "/documents/{filename}/index",
    response_model=IndexResponse,
)
async def index_document(filename: str):

    chunks = DocumentService.chunk_document(filename)

    embeddings = EmbeddingService.generate_embeddings(chunks)

    ChromaService.store_document(
        filename,
        chunks,
        embeddings,
    )

    return IndexResponse(
        filename=filename,
        indexed_chunks=len(chunks),
        collection="documents",
    )
