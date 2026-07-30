from app.prompts.rag_prompt import SYSTEM_PROMPT

from app.services.chroma_service import ChromaService
from app.services.llm_service import LLMService


class RAGService:

    @classmethod
    def chat(cls, question: str):

        context = ChromaService.search(question)

        prompt = SYSTEM_PROMPT.format(
            context="\n\n".join(context),
            question=question,
        )

        answer = LLMService.generate(prompt)

	

        return {
            "question": question,
            "answer": answer,
        }
