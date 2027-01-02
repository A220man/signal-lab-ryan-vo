from __future__ import annotations
from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
from pydantic import BaseModel


class LLMMessage(BaseModel):
    """Normalized message format across all adapters."""
    role: str  # "system", "user", "assistant", "function"
    content: Optional[str] = None


class LLMResult(BaseModel):
    """Result from an LLM call."""
    content: str
    usage: Optional[Dict[str, Any]] = None
    model: Optional[str] = None


class LLMAdapterError(RuntimeError):
    """Raised when an adapter operation fails."""


class LLMBaseAdapter(ABC):
    """Unified interface for all LLM provider adapters."""

    @property
    @abstractmethod
    def provider_name(self) -> str:
        """Return the provider identifier (e.g. "openai", "anthropic")."""

    @abstractmethod
    def complete(self, messages: List[LLMMessage], **kwargs: Any) -> LLMResult:
        """Send messages to the LLM and return the response."""

    @abstractmethod
    def from_config(cls, config: Dict[str, Any]) -> LLMBaseAdapter:
        """Instantiate the adapter from a configuration dict."""

    def embed(self, text: str, **kwargs: Any) -> List[float]:
        """Return embeddings for the given text.

        Default implementation raises LLMAdapterError since not all providers
        support embeddings. Override in concrete adapters that support this.
        """
        raise LLMAdapterError(
            "Embeddings are not supported by this adapter. "
            "Use a provider that supports embeddings or implement this method."
        )
