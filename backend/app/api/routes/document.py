from fastapi import APIRouter
from fastapi import HTTPException

from app.schemas.document import DocumentResponse
from app.services.document_service import DocumentService

router = APIRouter()


@router.get(
    "/documents/{filename}",
    response_model=DocumentResponse,
)
async def read_document(filename: str):

    try:
        text = DocumentService.extract_text(filename)

    except FileNotFoundError:
        raise HTTPException(
            status_code=404,
            detail="Document not found.",
        )

    return DocumentResponse(
        filename=filename,
        text=text,
    )
@router.get("/documents")
async def get_documents():

    return {
        "documents": DocumentService.list_documents()
    }
