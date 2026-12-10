CREATE EXTENSION IF NOT EXISTS vector;
 
CREATE TABLE IF NOT EXISTS context_metadata (
    id UUID PRIMARY KEY,
    tenant_id TEXT NOT NULL,
    source_uri TEXT NOT NULL,
    sensitivity TEXT NOT NULL,
    freshness_ts TIMESTAMPTZ NOT NULL,
    provenance JSONB NOT NULL,
    created_at TIMESTAMPTZ DEFAULT now()
);
