-- SQLite fallback schema
-- Table to store the raw scraped profile data
CREATE TABLE IF NOT EXISTS profile_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    source VARCHAR(50) NOT NULL, -- e.g., 'upwork', 'fiverr'
    profile_id VARCHAR(255) NOT NULL, -- The target platform's unique ID for the user
    profile_url TEXT NOT NULL,
    raw_payload TEXT NOT NULL, -- The complete unstructured JSON/HTML dump (JSON string in SQLite)

    -- Normalized extraction fields (MVP requirements)
    name VARCHAR(255),
    title VARCHAR(500),
    hourly_rate DECIMAL(10, 2),
    tags TEXT, -- Store as comma separated or JSON array string

    -- Metadata constraints
    acquisition_timestamp DATETIME DEFAULT CURRENT_TIMESTAMP,
    parser_version VARCHAR(50) NOT NULL,
    freshness_score INT, -- Heuristic 1-100 on how recent this data is or confidence
    status VARCHAR(50) NOT NULL DEFAULT 'raw', -- 'raw', 'parsed', 'failed'
    failure_reason TEXT,

    -- Provide a unique constraint so we can upsert
    UNIQUE(source, profile_id)
);
