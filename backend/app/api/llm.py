from fastapi import APIRouter, Depends, HTTPException
from typing import List, Dict, Optional

from app.services.llm_adapters.base import LLMMessage, LLMResult
from app.services.llm_service import llm_service

router = APIRouter(prefix="/api/llm", tags=["llm"])


@router.post("/complete", response_model=LLMResult)
def complete(messages: List[LLMMessage]) -> LLMResult:
    try:
        return llm_service.complete(messages)
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/provider")
def get_provider() -> Dict[str, str]:
    return {"provider": llm_service.provider, "model": llm_service.model}
