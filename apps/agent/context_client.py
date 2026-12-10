from __future__ import annotations
 
from typing import Any
 
import httpx
from pydantic import BaseModel, ConfigDict, Field
 
class ContextRecord(BaseModel):
    model_config = ConfigDict(extra="allow")
 
    id: str
    source_uri: str
    sensitivity: str
    freshness_ts: str
    freshness_warning: bool = False
 
class AgentAnswer(BaseModel):
    question: str
    tenant_id: str
    context_used: list[ContextRecord] = Field(default_factory=list)
    answer: str
 
def fetch_context(
    tenant_id: str,
    api_url: str = "http://localhost:8000",
    timeout_seconds: float = 5.0,
) -> list[ContextRecord]:
    timeout = httpx.Timeout(timeout_seconds, connect=2.0)
 
    try:
        with httpx.Client(base_url=api_url, timeout=timeout) as client:
            response = client.get("/context", params={"tenant_id": tenant_id})
            response.raise_for_status()
            payload: Any = response.json()
 
    except httpx.TimeoutException as exc:
        raise RuntimeError(
            f"Context API timed out after {timeout_seconds} seconds. "
            "Confirm the API is running and the database is responsive."
        ) from exc
 
    except httpx.HTTPStatusError as exc:
        raise RuntimeError(
            f"Context API returned HTTP {exc.response.status_code}: {exc.response.text}"
        ) from exc
 
    except httpx.RequestError as exc:
        raise RuntimeError(
            f"Could not reach Context API at {api_url}. "
            "Start the API with: uvicorn apps.api.main:app --reload"
        ) from exc
 
    if not isinstance(payload, list):
        raise RuntimeError(
            f"Context API contract violation: expected a JSON list, got {type(payload).__name__}"
        )
 
    return [ContextRecord.model_validate(item) for item in payload]
 
def answer_question(
    question: str,
    tenant_id: str,
    api_url: str = "http://localhost:8000",
) -> dict[str, Any]:
    context = fetch_context(tenant_id=tenant_id, api_url=api_url)
 
    if context:
        answer = (
            "I found governed context metadata through the Context API. "
            "The next production step is to retrieve approved content using these metadata records."
        )
    else:
        answer = (
            "I did not find context metadata for this tenant. "
            "The system is reachable, but the tenant currently has no available records."
        )
 
    result = AgentAnswer(
        question=question,
        tenant_id=tenant_id,
        context_used=context,
        answer=answer,
    )
 
    return result.model_dump(mode="json")
