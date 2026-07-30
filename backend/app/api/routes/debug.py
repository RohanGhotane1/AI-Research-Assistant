from fastapi import APIRouter

router = APIRouter()


@router.get("/debug/error")
async def debug_error():
    raise Exception("Testing Global Exception")
