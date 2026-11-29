import os
from abc import ABC, abstractmethod

from groq import AsyncGroq


class LLMClient(ABC):
    @abstractmethod
    async def chat(self, messages: list[dict]) -> str:
        ...


class GroqClient(LLMClient):
    def __init__(self, model: str = 'openai/gpt-oss-120b'):
        self.client = AsyncGroq(api_key=os.getenv('GROQ_API_KEY'))
        self.model = model

    async def chat(self, messages: list[dict]) -> str:
        response = await self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.3,
        )
        return response.choices[0].message.content
        