from __future__ import annotations

import os
from typing import Any, Dict, List, Optional

from app.services.llm_adapters.base import LLMBaseAdapter, LLMMessage, LLMResult
from app.services.llm_adapters.openai_adapter import OpenAIAdapter
from app.services.llm_adapters.anthropic_adapter import AnthropicAdapter
from app.core.config import settings


class LLMServices:
    """High-level LLM service that delegates to a registered adapter."""
    
    def __init__(self, adapter: Optional[LLMBaseAdapter] = None) -> None:
        if adapter is not None:
            self._adapter = adapter
        else:
            self._adapter = self._build_adapter_from_config()
    
    def _build_adapter_from_config(self) -> LLMBaseAdapter:
        provider = settings.llm_provider or "openai"
        api_key = settings.llm_api_key or os.getenv(f"{provider.upper()}_API_KEY") or ""
        
        if provider == "openai":
            base_url = settings.llm_base_url
            model = settings.llm_model
            return OpenAIAdapter(api_key=api_key, base_url=base_url, model=model)
        elif provider == "anthropic":
            return AnthropicAdapter(api_key=api_key, model=settings.llm_model or "claude-3-haiku-20240307")
        else:
            raise ValueError(f"Unsupported LLM provider: {provider}")
    
    def complete(self, messages: List[LLMMessage], **kwargs: Any) -> LLMResult:
        return self._adapter.complete(messages, **kwargs)
    
    def embed(self, text: str, **kwargs: Any) -> List[float]:
        return self._adapter.embed(text, **kwargs)
    
    @property
    def provider(self) -> str:
        return self._adapter.provider_name
    
    @property
    def model(self) -> str:
        return self._adapter.model


# Global instance for dependency injection
llm_service = LLMServices()
