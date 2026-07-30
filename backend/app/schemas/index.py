from pydantic import BaseModel


class IndexResponse(BaseModel):
    filename: str
    indexed_chunks: int
    collection: str
