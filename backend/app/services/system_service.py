from app.core.config import settings


class SystemService:

    @staticmethod
    def get_system_info():

        return {
            "app": settings.APP_NAME,
            "version": settings.VERSION,
            "model": settings.MODEL_NAME,
            "embedding": settings.EMBEDDING_MODEL,
        }
