import pytest
import os
import json
from src.db.crud import insert_profile_data
from src.db.database import init_db

@pytest.fixture(autouse=True)
def setup_db():
    init_db()

def test_insert_and_upsert_profile():
    # Insert new
    row_id = insert_profile_data(
        source="fiverr",
        profile_id="user_abc",
        profile_url="https://fiverr.com/user_abc",
        raw_payload={"mock": "data", "test": True},
        parser_version="1.0.0",
        name="Jane Test",
        title="QA Engineer",
        hourly_rate=45.50,
        tags=["QA", "Testing"]
    )
    assert row_id is not None
    
    # Upsert existing
    upsert_id = insert_profile_data(
        source="fiverr",
        profile_id="user_abc",
        profile_url="https://fiverr.com/user_abc_new",
        raw_payload={"mock": "new_data"},
        parser_version="1.0.1",
        name="Jane Test Update",
        hourly_rate=50.00
    )
    # the ID might be the same or different based on engine returning ID vs rowid, but execution must succeed
    assert upsert_id is not None
