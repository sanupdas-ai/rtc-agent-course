from apps.consumer.consume_context import build_metadata_record
 
def test_build_metadata_record_from_context_created_event():
    event = {
        "specversion": "1.0",
        "type": "context.created",
        "source": "lab://manual",
        "id": "11111111-1111-4111-8111-111111111111",
        "time": "2026-01-01T00:00:00Z",
        "datacontenttype": "application/json",
        "data": {
            "tenant_id": "demo",
            "source_uri": "file://handbook.md",
            "sensitivity": "internal",
            "freshness_ts": "2026-01-01T00:00:00Z",
        },
    }
 
    record = build_metadata_record(event)
 
    assert record["tenant_id"] == "demo"
    assert record["source_uri"] == "file://handbook.md"
    assert record["sensitivity"] == "internal"
    assert record["freshness_ts"] == "2026-01-01T00:00:00Z"
    assert record["event_id"] == "11111111-1111-4111-8111-111111111111"
    assert "context.created" in record["provenance"]
