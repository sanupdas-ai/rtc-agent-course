--
-- PostgreSQL database dump
--

\restrict Ir81bG27qbg7mHi4hRgDpnstLAwJiEr8PedNkqhxKYiCEASgTIfyOsDDxbZSlbW

-- Dumped from database version 16.16 (Debian 16.16-1.pgdg13+1)
-- Dumped by pg_dump version 16.16 (Debian 16.16-1.pgdg13+1)

SET statement_timeout = 0;
SET lock_timeout = 0;
SET idle_in_transaction_session_timeout = 0;
SET client_encoding = 'UTF8';
SET standard_conforming_strings = on;
SELECT pg_catalog.set_config('search_path', '', false);
SET check_function_bodies = false;
SET xmloption = content;
SET client_min_messages = warning;
SET row_security = off;

--
-- Name: vector; Type: EXTENSION; Schema: -; Owner: -
--

CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA public;


--
-- Name: EXTENSION vector; Type: COMMENT; Schema: -; Owner: 
--

COMMENT ON EXTENSION vector IS 'vector data type and ivfflat and hnsw access methods';


SET default_tablespace = '';

SET default_table_access_method = heap;

--
-- Name: context_metadata; Type: TABLE; Schema: public; Owner: app
--

CREATE TABLE public.context_metadata (
    id uuid NOT NULL,
    tenant_id text NOT NULL,
    source_uri text NOT NULL,
    sensitivity text NOT NULL,
    freshness_ts timestamp with time zone NOT NULL,
    provenance jsonb NOT NULL,
    created_at timestamp with time zone DEFAULT now()
);


ALTER TABLE public.context_metadata OWNER TO app;

--
-- Name: context_metadata context_metadata_pkey; Type: CONSTRAINT; Schema: public; Owner: app
--

ALTER TABLE ONLY public.context_metadata
    ADD CONSTRAINT context_metadata_pkey PRIMARY KEY (id);


--
-- PostgreSQL database dump complete
--

\unrestrict Ir81bG27qbg7mHi4hRgDpnstLAwJiEr8PedNkqhxKYiCEASgTIfyOsDDxbZSlbW

