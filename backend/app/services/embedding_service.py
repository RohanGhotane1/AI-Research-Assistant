from sentence_transformers import SentenceTransformer

from app.core.config import settings


class EmbeddingService:

    _model = None

    @classmethod
    def get_model(cls) -> SentenceTransformer:
        if cls._model is None:
            cls._model = SentenceTransformer(
                settings.EMBEDDING_MODEL
            )
        return cls._model

    @classmethod
    def generate_embeddings(
        cls,
        chunks: list[str],
    ) -> list[list[float]]:

        model = cls.get_model()

        embeddings = model.encode(
            chunks,
            convert_to_numpy=True,
        )

        return embeddings.tolist()
