# Freelancer Growth OS - Data Scaffold MVP

## Overview
This is the V1 Data Scaffold script for the Freelancer Growth OS project. 
It provides the core intelligence scraping (pulling marketplace profiles) without exposing any UI or API layers yet.

## Architecture
- **Language**: Python 3.1x
- **Dependency Manager**: Poetry (configured in `pyproject.toml`, but `venv` fallback is functional)
- **Database**: SQLite (Fallback from PostgreSQL/Docker) via `data.db`
- **Testing**: `pytest` using hardcoded HTML fixtures to prove deterministic mapping layout.

## Setup Instructions

### Using VENV (Fallback mode)
```bash
python -m venv venv
source venv/Scripts/activate  # Windows
# or
source venv/bin/activate      # Mac/Linux

pip install httpx beautifulsoup4 pytest pydantic
```

## Running the Database
To initialize the database locally:
```bash
python -c "import sqlite3; conn = sqlite3.connect('data.db'); conn.executescript(open('src/db/schema_sqlite.sql').read()); conn.commit(); conn.close()"
```

## Running Tests
To run the mapping tests against the HTML fixtures:
```bash
python -m pytest tests/ -v
```

## Executing the Scraper
To manually trigger the ETL parsing workflow:
```bash
python src/scraper/etl.py
```