#import ollama

#from app.core.config import settings


#class LLMService:

#    @classmethod
#    def generate(cls, prompt: str) -> str:
#
#        client = ollama.Client(host=settings.OLLAMA_BASE_URL)
#
#        response = client.chat(
#            model=settings.MODEL_NAME,
#            messages=[
#                {
#                    "role": "user",
#                    "content": prompt,
#                }
#            ],
#        )
#
#        return response["message"]["content"]
from ollama import Client

from app.core.config import settings


class LLMService:

    client = Client(host=settings.OLLAMA_BASE_URL)

    @classmethod
    def generate(cls, prompt: str):

        response = cls.client.generate(
            model=settings.MODEL_NAME,
            prompt=prompt,
        )

        return response["response"]
