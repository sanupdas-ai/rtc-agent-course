from pydantic import ValidationError
import pytest
 
from apps.agent import context_client
from apps.agent.context_client import ContextRecord
 
def test_context_record_contract_accepts_expected_shape():
    record = ContextRecord.model_validate(
        {
            "id": "11111111-1111-4111-8111-111111111111",
            "source_uri": "file://handbook.md",
            "sensitivity": "internal",
            "freshness_ts": "2026-01-01T00:00:00+00:00",
        }
    )
 
    assert record.source_uri == "file://handbook.md"
    assert record.sensitivity == "internal"
 
def test_context_record_contract_rejects_missing_required_fields():
    with pytest.raises(ValidationError):
        ContextRecord.model_validate(
            {
                "id": "11111111-1111-4111-8111-111111111111"
            }
        )
 
def test_agent_answer_uses_context_client_boundary(monkeypatch):
    def fake_fetch_context(tenant_id: str, api_url: str = "http://localhost:8000"):
        return [
            ContextRecord.model_validate(
                {
                    "id": "11111111-1111-4111-8111-111111111111",
                    "source_uri": "file://handbook.md",
                    "sensitivity": "internal",
                    "freshness_ts": "2026-01-01T00:00:00+00:00",
                }
            )
        ]
 
    monkeypatch.setattr(context_client, "fetch_context", fake_fetch_context)
 
    result = context_client.answer_question(
        question="What handbook context is available?",
        tenant_id="demo",
    )
 
    assert result["tenant_id"] == "demo"
    assert result["context_used"][0]["source_uri"] == "file://handbook.md"
    assert "governed context metadata" in result["answer"]
