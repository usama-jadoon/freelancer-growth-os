import re
from bs4 import BeautifulSoup

class ExtractionError(Exception):
    """Exception raised when required profile data is missing."""
    pass

def parse_profile(html_content: str, profile_id: str, source: str) -> dict:
    """
    Parse a freelancer profile HTML and extract key fields deterministically.
    Throws ExtractionError if required fields are missing.
    """
    soup = BeautifulSoup(html_content, 'html.parser')
    
    # Extract Name
    name_el = soup.find(class_='user-name')
    if not name_el:
        raise ExtractionError(f"Required element 'user-name' not found in {source} profile {profile_id}")
    name = name_el.get_text(strip=True)
    
    # Extract Title
    title_el = soup.find(class_='user-title')
    if not title_el:
        raise ExtractionError(f"Required element 'user-title' not found in {source} profile {profile_id}")
    title = title_el.get_text(strip=True)
    
    # Extract Hourly Rate
    rate_el = soup.find(class_='hourly-rate')
    if not rate_el:
        raise ExtractionError(f"Required element 'hourly-rate' not found in {source} profile {profile_id}")
    
    # Clean and parse hourly rate (e.g., "$85.00/hr" -> 85.0)
    rate_text = rate_el.get_text(strip=True)
    rate_match = re.search(r'(\d+(?:\.\d+)?)', rate_text)
    if not rate_match:
        raise ExtractionError(f"Could not parse valid numerical 'hourly-rate' from text: '{rate_text}' in {source} profile {profile_id}")
    hourly_rate = float(rate_match.group(1))
    
    # Extract Tags
    skills_list = soup.find(class_='skills-list')
    if not skills_list:
        raise ExtractionError(f"Required element 'skills-list' not found in {source} profile {profile_id}")
        
    tags = []
    for tag_el in skills_list.find_all(class_='skill-tag'):
        tags.append(tag_el.get_text(strip=True))
        
    if not tags:
        raise ExtractionError(f"Found 'skills-list' but no 'skill-tag' elements in {source} profile {profile_id}")

    return {
        "name": name,
        "title": title,
        "hourly_rate": hourly_rate,
        "tags": tags,
    }

import httpx

def fetch_profile(url: str) -> str:
    """
    Fetch the HTML profile data from the given URL.
    """
    with httpx.Client(timeout=10.0) as client:
        # User-Agent to avoid immediate blocking
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
        }
        response = client.get(url, headers=headers)
        response.raise_for_status()
        return response.text

def run_etl(url: str, profile_id: str, source: str) -> dict:
    """
    Full ETL pipeline: Extract (fetch), Transform (parse), Load (db insert - WIP).
    """
    try:
        html_content = fetch_profile(url)
        parsed_data = parse_profile(html_content, profile_id, source)
        return parsed_data
    except Exception as e:
        print(f"ETL failed for {profile_id}: {e}")
        raise
