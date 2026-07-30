import chromadb

from app.services.embedding_service import EmbeddingService

from app.core.config import settings


class ChromaService:

    _client = chromadb.PersistentClient(
        path=settings.CHROMA_DB_PATH
    )

    _collection = _client.get_or_create_collection(
        name="documents"
    )

    @classmethod
    def store_document(
        cls,
        filename: str,
        chunks: list[str],
        embeddings: list[list[float]],
    ) -> None:

        ids = [
            f"{filename}_{i}"
            for i in range(len(chunks))
        ]

        metadatas = [
            {
                "filename": filename,
                "chunk": i,
            }
            for i in range(len(chunks))
        ]

        cls._collection.upsert(
            ids=ids,
            documents=chunks,
            embeddings=embeddings,
            metadatas=metadatas,
        )

    @classmethod
    def search(
        cls,
        query: str,
        top_k: int = 8,
    ) -> list[str]:

        embedding = EmbeddingService.generate_embeddings(
            [query]
        )[0]

        results = cls._collection.query(
            query_embeddings=[embedding],
            n_results=top_k,
        )

        return results["documents"][0]
