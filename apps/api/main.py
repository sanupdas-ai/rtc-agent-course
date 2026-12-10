from datetime import datetime
from typing import Annotated
 
import psycopg
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel
 
from apps.api.db import connect
 
class HealthResponse(BaseModel):
    status: str
    database: str
 
class ContextMetadata(BaseModel):
    id: str
    tenant_id: str
    source_uri: str
    sensitivity: str
    freshness_ts: datetime
 
app = FastAPI(
    title="Real-Time Context API",
    version="0.8.0",
    description="Minimal API boundary for querying real-time context metadata.",
)
 
@app.get("/health", response_model=HealthResponse)
def health():
    try:
        with connect() as conn:
            conn.execute("SELECT 1").fetchone()
        return HealthResponse(status="ok", database="reachable")
    except Exception as exc:
        raise HTTPException(
            status_code=503,
            detail=f"database not reachable: {type(exc).__name__}",
        ) from exc
 
@app.get("/context", response_model=list[ContextMetadata])
def get_context(
    tenant_id: Annotated[
        str,
        Query(
            min_length=1,
            description="Tenant identifier used to isolate context metadata, for example: demo",
        ),
    ],
):
    try:
        with connect() as conn:
            rows = conn.execute(
                """
                SELECT id, tenant_id, source_uri, sensitivity, freshness_ts
                FROM context_metadata
                WHERE tenant_id = %s
                ORDER BY freshness_ts DESC
                LIMIT 10
                """,
                (tenant_id,),
            ).fetchall()
    except psycopg.Error as exc:
        raise HTTPException(
            status_code=500,
            detail=f"database query failed: {exc.__class__.__name__}",
        ) from exc
 
    return [
        ContextMetadata(
            id=str(row[0]),
            tenant_id=row[1],
            source_uri=row[2],
            sensitivity=row[3],
            freshness_ts=row[4],
        )
        for row in rows
    ]
