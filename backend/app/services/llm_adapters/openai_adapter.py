from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

import openai  # type: ignore[import]

from app.services.llm_adapters.base import (
    LLMBaseAdapter,
    LLMMessage,
    LLMResult,
    LLMAdapterError,
)


class OpenAIAdapter(LLMBaseAdapter):
    """OpenAI-compatible adapter (supports OpenAI API and any endpoint
    compatible with the OpenAI API format)."""

    @property
    def provider_name(self) -> str:
        return "openai"

    def __init__(self, api_key: str, base_url: Optional[str] = None, model: str = "gpt-4o-mini") -> None:
        self._api_key = api_key
        self._base_url = base_url
        self._model = model
        if base_url:
            openai.base_url = base_url
        openai.api_key = api_key

    @property
    def model(self) -> str:
        return self._model

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> OpenAIAdapter:
        api_key = config.get("api_key") or os.getenv("OPENAI_API_KEY") or ""
        base_url = config.get("base_url")
        model = config.get("model", "gpt-4o-mini")
        return cls(api_key=api_key, base_url=base_url, model=model)

    def complete(self, messages: List[LLMMessage], **kwargs: Any) -> LLMResult:
        try:
            openai_messages = [{"role": m.role, "content": m.content} for m in messages if m.content is not None]
            response = openai.ChatCompletion.create(
                model=self._model,
                messages=openai_messages,
                **kwargs,
            )
            choice = response.choices[0]
            message = choice.message
            content = message.content if hasattr(message, "content") else str(message)
            usage = dict(response.usage) if hasattr(response, "usage") and response.usage else None
            return LLMResult(content=content, usage=usage, model=response.model)
        except openai.OpenAIError as e:
            raise LLMAdapterError(f"OpenAI API error: {e}") from e
        except Exception as e:
            raise LLMAdapterError(f"Unexpected error during completion: {e}") from e

    def embed(self, text: str, **kwargs: Any) -> List[float]:
        try:
            response = openai.Embedding.create(model=self._model, input=text, **kwargs)
            return response.data[0].embedding
        except openai.OpenAIError as e:
            raise LLMAdapterError(f"OpenAI Embedding API error: {e}") from e
        except Exception as e:
            raise LLMAdapterError(f"Unexpected error during embedding: {e}") from e
