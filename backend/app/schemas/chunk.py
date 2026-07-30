from pydantic import BaseModel


class ChunkResponse(BaseModel):
    filename: str
    chunks: list[str]
    total_chunks: int
