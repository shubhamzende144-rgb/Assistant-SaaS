import os
import logging
from abc import ABC, abstractmethod
from typing import Optional
import openai

logger = logging.getLogger(__name__)

SYSTEM_PROMPT = (
    "You are CampusAI.\n"
    "Answer ONLY using the provided campus documents.\n"
    "Never invent facts.\n"
    "If the answer is not contained in the context, clearly say that the information is unavailable."
)

class LLMProviderError(Exception):
    """Custom exception raised when an LLM provider fails to generate an answer."""
    pass

class BaseLLMProvider(ABC):
    """Abstract Base Class interface for LLM providers (OpenAI, Gemini, Claude)."""

    @abstractmethod
    def generate_answer(self, question: str, context: str) -> str:
        """
        Generate grounded AI answer using question and context.

        Args:
            question (str): User natural language question.
            context (str): Concatenated text chunks from retrieved documents.

        Returns:
            str: Generated grounded answer text.
        """
        pass


class OpenAILLMProvider(BaseLLMProvider):
    """OpenAI API implementation of BaseLLMProvider."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o-mini"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = os.getenv("OPENAI_MODEL", model)
        self._client: Optional[openai.OpenAI] = None

    def _get_client(self) -> openai.OpenAI:
        if not self.api_key:
            raise LLMProviderError(
                "OPENAI_API_KEY environment variable is missing. "
                "Please configure a valid OpenAI API key."
            )
        if self._client is None:
            self._client = openai.OpenAI(api_key=self.api_key)
        return self._client

    def generate_answer(self, question: str, context: str) -> str:
        """Generates answer using OpenAI ChatCompletions API grounded in provided context."""
        client = self._get_client()

        user_content = (
            f"Context Documents:\n{context}\n\n"
            f"User Question: {question}"
        )

        try:
            logger.info(f"Sending RAG request to OpenAI model '{self.model}'...")
            response = client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": user_content}
                ],
                temperature=0.1
            )

            answer = response.choices[0].message.content.strip()
            logger.info(f"Successfully received response from OpenAI model '{self.model}'.")
            return answer

        except Exception as e:
            error_msg = f"OpenAI API call failed: {str(e)}"
            logger.error(error_msg)
            raise LLMProviderError(error_msg) from e


class MockLLMProvider(BaseLLMProvider):
    """Mock LLM Provider for unit testing and offline development."""

    def generate_answer(self, question: str, context: str) -> str:
        logger.info("MockLLMProvider: Generating grounded mock answer.")
        return f"Based on your campus documents:\n{context[:300]}..."
