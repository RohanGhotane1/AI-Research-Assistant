from ollama import Client

from app.core.config import settings
from app.prompts.prompts import PLANNER_PROMPT


class PlannerAgent:

    _client = Client(host=settings.OLLAMA_BASE_URL)

    @classmethod
    def plan(cls, question: str) -> str:

        prompt = PLANNER_PROMPT.format(
            question=question,
        )

        response = cls._client.generate(
            model=settings.MODEL_NAME,
            prompt=prompt,
        )

        return response["response"].strip()
