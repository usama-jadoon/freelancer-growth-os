import pytest
import os
from src.scraper.etl import parse_profile, ExtractionError

def load_fixture(filename):
    path = os.path.join(os.path.dirname(__file__), 'fixtures', filename)
    with open(path, 'r', encoding='utf-8') as f:
        return f.read()

def test_parse_valid_profile():
    html_content = load_fixture('sample_profile.html')
    data = parse_profile(html_content, profile_id="user_123", source="mock")

    assert data["name"] == "Jane Doe"
    assert data["title"] == "Senior Python Data Engineer"
    assert data["hourly_rate"] == 65.00
    assert "Python" in data["tags"]
    assert len(data["tags"]) == 4

def test_parse_missing_element_throws_error():
    html_content = load_fixture('missing_element_profile.html')

    # According to our plan: "Hard crash on parsing errors so we don't silently populate an empty database."
    with pytest.raises(ExtractionError) as exc_info:
        parse_profile(html_content, profile_id="user_456", source="mock")

    assert "hourly-rate" in str(exc_info.value)
