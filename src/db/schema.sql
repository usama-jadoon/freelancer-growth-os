-- Enable pgvector extension
CREATE EXTENSION IF NOT EXISTS vector;

-- Table to store the raw scraped profile data
CREATE TABLE IF NOT EXISTS profile_data (
    id SERIAL PRIMARY KEY,
    source VARCHAR(50) NOT NULL, -- e.g., 'upwork', 'fiverr'
    profile_id VARCHAR(255) NOT NULL, -- The target platform's unique ID for the user
    profile_url TEXT NOT NULL,
    raw_payload JSONB NOT NULL, -- The complete unstructured JSON/HTML dump

    -- Normalized extraction fields (MVP requirements)
    name VARCHAR(255),
    title VARCHAR(500),
    hourly_rate DECIMAL(10, 2),
    tags TEXT[],

    -- Metadata constraints
    acquisition_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    parser_version VARCHAR(50) NOT NULL,
    freshness_score INT, -- Heuristic 1-100 on how recent this data is or confidence
    status VARCHAR(50) NOT NULL DEFAULT 'raw', -- 'raw', 'parsed', 'failed'
    failure_reason TEXT,

    -- Provide a unique constraint so we can upsert
    CONSTRAINT uq_source_profile_id UNIQUE (source, profile_id)
);

-- Index on the JSONB payload to search keys natively if needed later
CREATE INDEX IF NOT EXISTS idx_profile_data_raw ON profile_data USING GIN (raw_payload);
