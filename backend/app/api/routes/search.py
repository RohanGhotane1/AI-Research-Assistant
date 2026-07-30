from fastapi import APIRouter, Query

from app.schemas.search import SearchResponse
from app.services.chroma_service import ChromaService

router = APIRouter()


@router.get(
    "/search",
    response_model=SearchResponse,
)
async def search(
    query: str = Query(...),
):

    results = ChromaService.search(query)

    return SearchResponse(
        query=query,
        results=results,
    )
