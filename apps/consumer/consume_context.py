import asyncio
import json
import os
import uuid
from typing import Any
 
import nats
import psycopg
from nats.aio.msg import Msg
from nats.errors import TimeoutError as NATSTimeoutError
 
NATS_URL = os.getenv("NATS_URL", "nats://localhost:4222")
POSTGRES_DSN = os.getenv(
    "POSTGRES_DSN",
    "postgresql://app:app@localhost:5432/contextdb",
)
STREAM_NAME = os.getenv("CONTEXT_STREAM", "CONTEXT")
SUBJECT = os.getenv("CONTEXT_SUBJECT", "context.created")
DURABLE_NAME = os.getenv("CONTEXT_DURABLE", "context-metadata-writer")
 
REQUIRED_EVENT_FIELDS = [
    "specversion",
    "type",
    "source",
    "id",
    "time",
    "datacontenttype",
    "data",
]
 
REQUIRED_DATA_FIELDS = [
    "tenant_id",
    "source_uri",
    "sensitivity",
    "freshness_ts",
]
 
def require_fields(payload: dict[str, Any], fields: list[str], label: str) -> None:
    missing = [field for field in fields if field not in payload]
    if missing:
        raise ValueError(f"{label} is missing required fields: {', '.join(missing)}")
 
def build_metadata_record(event: dict[str, Any]) -> dict[str, Any]:
    require_fields(event, REQUIRED_EVENT_FIELDS, "event")
 
    if event["type"] != "context.created":
        raise ValueError(f"unsupported event type: {event['type']}")
 
    data = event["data"]
 
    if not isinstance(data, dict):
        raise ValueError("event.data must be a JSON object")
 
    require_fields(data, REQUIRED_DATA_FIELDS, "event.data")
 
    return {
        "id": str(uuid.uuid4()),
        "tenant_id": data["tenant_id"],
        "source_uri": data["source_uri"],
        "sensitivity": data["sensitivity"],
        "freshness_ts": data["freshness_ts"],
        "provenance": json.dumps(event),
        "event_id": event["id"],
    }
 
def store_event(event: dict[str, Any]) -> dict[str, Any]:
    record = build_metadata_record(event)
 
    with psycopg.connect(POSTGRES_DSN) as conn:
        conn.execute(
            """
            INSERT INTO context_metadata
            (id, tenant_id, source_uri, sensitivity, freshness_ts, provenance)
            VALUES (%s, %s, %s, %s, %s, %s)
            ON CONFLICT (id) DO NOTHING
            """,
            (
                record["id"],
                record["tenant_id"],
                record["source_uri"],
                record["sensitivity"],
                record["freshness_ts"],
                record["provenance"],
            ),
        )
        conn.commit()
 
    return record
 
async def handle_message(msg: Msg) -> None:
    try:
        event = json.loads(msg.data.decode("utf-8"))
        record = await asyncio.to_thread(store_event, event)
 
        await msg.ack()
 
        print(
            f"stored event_id={record['event_id']} "
            f"row_id={record['id']} "
            f"tenant_id={record['tenant_id']} "
            f"source_uri={record['source_uri']}",
            flush=True,
        )
 
    except Exception as exc:
        await msg.nak()
        print(
            f"consumer_error subject={msg.subject} "
            f"error_type={type(exc).__name__} "
            f"error={exc}",
            flush=True,
        )
 
async def main() -> None:
    nc = await nats.connect(NATS_URL)
    js = nc.jetstream()
 
    subscription = await js.pull_subscribe(
        SUBJECT,
        durable=DURABLE_NAME,
        stream=STREAM_NAME,
    )
 
    print(
        f"listening nats={NATS_URL} "
        f"stream={STREAM_NAME} "
        f"subject={SUBJECT} "
        f"durable={DURABLE_NAME}",
        flush=True,
    )
 
    try:
        while True:
            try:
                messages = await subscription.fetch(batch=10, timeout=1)
            except NATSTimeoutError:
                await asyncio.sleep(0.2)
                continue
 
            for message in messages:
                await handle_message(message)
 
    except KeyboardInterrupt:
        print("stopping consumer", flush=True)
 
    finally:
        await nc.drain()
 
if __name__ == "__main__":
    asyncio.run(main())
