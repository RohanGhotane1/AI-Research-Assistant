from fastapi import APIRouter

from app.api.routes.health import router as health_router

from app.api.routes.debug import router as debug_router

from app.api.routes.system import router as system_router

from app.api.routes.upload import router as upload_router

from app.api.routes.document import router as document_router

from app.api.routes.chunk import router as chunk_router

from app.api.routes.embedding import router as embedding_router

from app.api.routes.index import router as index_router

from app.api.routes.search import router as search_router

from app.api.routes.chat import router as chat_router

from app.api.routes.history import router as history_router

api_router = APIRouter()

api_router.include_router(
    health_router,
    tags=["Health"],
)

api_router.include_router(
    debug_router,
    tags=["Debug"],
)

api_router.include_router(
    system_router,
    tags=["System"],
)

api_router.include_router(
    upload_router,
    tags=["Documents"],
)

api_router.include_router(
    document_router,
    tags=["Documents"],
)
api_router.include_router(
    chunk_router,
    tags=["Documents"],
)
api_router.include_router(
    embedding_router,
    tags=["Documents"],
)
api_router.include_router(
    index_router,
    tags=["Documents"],
)
api_router.include_router(
    search_router,
    tags=["Search"],
)
api_router.include_router(
    chat_router,
    tags=["Chat"],
)
api_router.include_router(
    history_router,
    tags=["History"],
)
