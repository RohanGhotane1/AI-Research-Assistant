from fastapi import APIRouter

from app.services.system_service import SystemService

router = APIRouter()


@router.get("/system/info")
async def system_info():
    return SystemService.get_system_info()
