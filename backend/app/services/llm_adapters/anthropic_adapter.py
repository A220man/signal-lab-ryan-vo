from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

import anthropic  # type: ignore[import]

from app.services.llm_adapters.base import (
    LLMBaseAdapter,
    LLMMessage,
    LLMResult,
    LLMAdapterError,
)


class AnthropicAdapter(LLMBaseAdapter):
    """Anthropic adapter (supports Anthropic Messages API)."""

    @property
    def provider_name(self) -> str:
        return "anthropic"

    def __init__(self, api_key: str, model: str = "claude-3-haiku-20240307") -> None:
        self._api_key = api_key
        self._model = model
        self._client = anthropic.Anthropic(api_key=api_key)

    @property
    def model(self) -> str:
        return self._model

    @classmethod
    def from_config(cls, config: Dict[str, Any]) -> AnthropicAdapter:
        api_key = config.get("api_key") or os.getenv("ANTHROPIC_API_KEY") or ""
        model = config.get("model", "claude-3-haiku-20240307")
        return cls(api_key=api_key, model=model)

    def _normalize_messages(self, messages: List[LLMMessage]) -> List[Dict[str, Any]]:
        """Convert normalized LLMMessage format to Anthropic API format."""
        normalized: List[Dict[str, Any]] = []
        for m in messages:
            role_map = {
                "system": "system",
                "user": "user",
                "assistant": "assistant",
                "function": "user",
            }
            normalized.append(
                {"role": role_map.get(m.role, "user"), "content": m.content or ""}
            )
        return normalized

    def complete(self, messages: List[LLMMessage], **kwargs: Any) -> LLMResult:
        try:
            anthropic_messages = self._normalize_messages(messages)
            response = self._client.messages.create(
                model=self._model,
                messages=anthropic_messages,
                max_tokens=kwargs.get("max_tokens", 1000),
                temperature=kwargs.get("temperature", 0.0),
            )
            # Extract text from the response
            content = ""
            usage: Optional[Dict[str, Any]] = None
            for block in response.content:
                if block.type == "text":
                    content += block.text
            if hasattr(response, "usage") and response.usage:
                usage = {
                    "input_tokens": response.usage.input_tokens,
                    "output_tokens": response.usage.output_tokens,
                }
            return LLMResult(
                content=content or "",
                usage=usage,
                model=response.model,
            )
        except anthropic.AnthropicError as e:
            raise LLMAdapterError(f"Anthropic API error: {e}") from e
        except Exception as e:
            raise LLMAdapterError(f"Unexpected error during completion: {e}") from e

    def embed(self, text: str, **kwargs: Any) -> List[float]:
        """Anthropic does not provide embeddings via the standard API;
        return empty list and raise a informative error."""
        raise LLMAdapterError(
            "Anthropic embeddings are not supported via the standard API. "
            "Use OpenAI or another provider for embedding operations."
        )
