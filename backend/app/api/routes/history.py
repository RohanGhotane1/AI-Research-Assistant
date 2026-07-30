from fastapi import APIRouter

from app.services.history_service import HistoryService

router = APIRouter()


@router.get("/history")
async def get_history():

    return HistoryService.get_all()
@router.delete("/history")
async def clear_history():

    HistoryService.clear()

    return {
        "message": "History cleared successfully."
    }
