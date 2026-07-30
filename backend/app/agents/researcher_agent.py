from ollama import Client
import re
from app.core.config import settings
from app.prompts.prompts import RESEARCHER_PROMPT


class ResearcherAgent:

    _client = Client(host=settings.OLLAMA_BASE_URL)

    @classmethod
    def answer(
        cls,
        question: str,
        context: str,
    ) -> str:

        prompt = RESEARCHER_PROMPT.format(
            context=context,
            question=question,
        )

        response = cls._client.generate(
            model=settings.MODEL_NAME,
            prompt=prompt,
        )

        answer = response["response"].strip()

    # Extract content inside <answer>...</answer>
        match = re.search(
            r"<answer>(.*?)</answer>",
            answer,
            re.DOTALL | re.IGNORECASE,
        )

        if match:
            return match.group(1).strip()

    # Remove stray XML tags if the model outputs them
        answer = re.sub(
            r"</?answer>",
            "",
            answer,
            flags=re.IGNORECASE,
        )

        return answer.strip()
