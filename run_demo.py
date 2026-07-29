import sys
import json
from src.db.database import init_db, get_connection
from src.db.crud import insert_profile_data
from src.scraper.etl import parse_profile

def main():
    print("\n=======================================================")
    print("   FREELANCER GROWTH OS -- DEMO ETL & DATABASE RUNNER  ")
    print("=======================================================\n")
    
    # 1. Initialize SQLite database table
    print("[1/4] Initializing Database (data.db)...")
    init_db()
    print("      [OK] Database table 'profile_data' initialized!\n")
    
    # 2. Sample Scraped HTML Payload
    print("[2/4] Simulating Scraped HTML Payload...")
    sample_html = """
    <div class="user-name">Usama Data Engineer</div>
    <div class="user-title">Senior AI & Automation Specialist</div>
    <div class="hourly-rate">$120.00/hr</div>
    <div class="skills-list">
        <span class="skill-tag">Python</span>
        <span class="skill-tag">FastAPI</span>
        <span class="skill-tag">Claude Code</span>
        <span class="skill-tag">PostgreSQL</span>
    </div>
    """
    print("      [OK] HTML payload created!\n")
    
    # 3. Parse HTML
    print("[3/4] Running Deterministic HTML Parser Engine...")
    parsed = parse_profile(sample_html, profile_id="freelancer_789", source="upwork")
    print(f"      [OK] Name:        {parsed['name']}")
    print(f"      [OK] Title:       {parsed['title']}")
    print(f"      [OK] Rate:        ${parsed['hourly_rate']}/hr")
    print(f"      [OK] Skills:      {', '.join(parsed['tags'])}\n")
    
    # 4. Save to Database (data.db)
    print("[4/4] Saving to SQLite Database (data.db)...")
    row_id = insert_profile_data(
        source="upwork",
        profile_id="freelancer_789",
        profile_url="https://upwork.com/freelancers/demo_usama",
        raw_payload=parsed,
        parser_version="1.0.0",
        status="parsed",
        name=parsed['name'],
        title=parsed['title'],
        hourly_rate=parsed['hourly_rate'],
        tags=parsed['tags']
    )
    print(f"      [OK] Record saved successfully with Database ID: {row_id}!\n")
    
    # 5. Fetch & Verify Database Entry
    print("=======================================================")
    print("   FETCHING SAVED ENTRY DIRECTLY FROM DATABASE (data.db) ")
    print("=======================================================")
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, source, profile_id, name, title, hourly_rate, tags, status, acquisition_timestamp FROM profile_data WHERE profile_id='freelancer_789'")
    row = cursor.fetchone()
    conn.close()
    
    if row:
        print(f"  [DB ID]        : {row[0]}")
        print(f"  [Platform]     : {row[1].upper()}")
        print(f"  [Profile ID]   : {row[2]}")
        print(f"  [Name]         : {row[3]}")
        print(f"  [Title]        : {row[4]}")
        print(f"  [Hourly Rate]  : ${row[5]}/hr")
        print(f"  [Skills]       : {row[6]}")
        print(f"  [Status]       : {row[7]}")
        print(f"  [Saved At]     : {row[8]}")
        print("=======================================================")
        print("   SUCCESS! Data flow from HTML -> Parser -> Database verified.")
        print("=======================================================\n")

if __name__ == "__main__":
    main()
