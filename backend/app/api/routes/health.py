from fastapi import APIRouter

from app.schemas.health import HealthResponse

router = APIRouter()


@router.get(
    "/",
    response_model=HealthResponse,
    summary="Health Check",
)
async def health() -> HealthResponse:
    return HealthResponse(status="running")
