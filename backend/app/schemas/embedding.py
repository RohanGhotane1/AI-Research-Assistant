from pydantic import BaseModel


class EmbeddingResponse(BaseModel):
    filename: str
    total_chunks: int
    embedding_dimension: int
