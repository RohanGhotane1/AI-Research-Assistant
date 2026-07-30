from pathlib import Path

import fitz
from fastapi import UploadFile

from app.core.config import settings
from langchain_text_splitters import RecursiveCharacterTextSplitter

class DocumentService:

    @staticmethod
    async def save_document(file: UploadFile) -> str:

        upload_dir = Path(settings.UPLOAD_DIRECTORY)

        upload_dir.mkdir(parents=True, exist_ok=True)

        file_path = upload_dir / file.filename

        with open(file_path, "wb") as f:
            f.write(await file.read())

        return file.filename

    @staticmethod
    def extract_text(filename: str) -> str:

        file_path = Path(settings.UPLOAD_DIRECTORY) / filename

        document = fitz.open(file_path)

        text = ""

        for page in document:
            text += page.get_text()

        document.close()

        return text

    @staticmethod
    def chunk_document(filename: str) -> list[str]:

        text = DocumentService.extract_text(filename)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200,
        )

        chunks = splitter.split_text(text)

        print(chunks[0])

        return chunks
    @staticmethod
    def list_documents() -> list[str]:

        upload_dir = Path(settings.UPLOAD_DIRECTORY)

        if not upload_dir.exists():
            return []

        return sorted(
            [   
                file.name
                for file in upload_dir.iterdir()
                if file.is_file()
            ]
        )
