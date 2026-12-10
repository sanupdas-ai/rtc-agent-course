# Lab 5 Context Metadata Design
 
The context_metadata table is the first governed catalog table for the real-time context plane.
 
## Purpose
 
It records metadata about context before agents retrieve or act on that context.
 
## Fields
 
- id: stable unique metadata record identifier
- tenant_id: tenant or workspace boundary
- source_uri: source location or reference
- sensitivity: data handling label
- freshness_ts: timestamp describing when the context was last known fresh
- provenance: JSONB evidence about origin, lineage, or ingestion
- created_at: database insertion timestamp
 
## Design Reasoning
 
This table intentionally stores metadata before full document content. The system first learns how to track source, access boundary, freshness, and evidence. Later labs will publish metadata events, consume events, expose APIs, attach content, add embeddings, and enforce policy.
 
## Operational Rule
 
No future agent should directly trust raw context without checking metadata first.
