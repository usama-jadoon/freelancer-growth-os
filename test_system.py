import httpx
import json

def test_system():
    print("=======================================================")
    print("   FREELANCER GROWTH OS -- SYSTEM VERIFICATION SUITE   ")
    print("=======================================================\n")
    
    base_url = "http://127.0.0.1:8000"
    
    # 1. Test GET /api/stats
    print("[TEST 1/3] Testing GET /api/stats ...")
    r1 = httpx.get(f"{base_url}/api/stats")
    assert r1.status_code == 200, f"Expected 200, got {r1.status_code}"
    stats = r1.json()
    print(f"  [PASS] Total Profiles = {stats['total_profiles']}, Avg Rate = ${stats['avg_hourly_rate']}/hr, Status = {stats['system_status']}\n")
    
    # 2. Test GET /api/profiles
    print("[TEST 2/3] Testing GET /api/profiles ...")
    r2 = httpx.get(f"{base_url}/api/profiles")
    assert r2.status_code == 200, f"Expected 200, got {r2.status_code}"
    profiles = r2.json()
    print(f"  [PASS] Retrieved {len(profiles)} records from database successfully!\n")
    
    # 3. Test POST /api/scan (Live Scan & Insertion)
    print("[TEST 3/3] Testing POST /api/scan (Live Extraction & DB Save) ...")
    payload = {
        "source": "fiverr",
        "profile_id": "test_qa_user_999",
        "profile_url": "https://fiverr.com/test_qa_user_999",
        "html_content": """
        <div class="user-name">Automated Test Engineer</div>
        <div class="user-title">Senior QA & System Auditor</div>
        <div class="hourly-rate">$140.00/hr</div>
        <div class="skills-list">
            <span class="skill-tag">System Verification</span>
            <span class="skill-tag">FastAPI Testing</span>
        </div>
        """
    }
    r3 = httpx.post(f"{base_url}/api/scan", json=payload)
    assert r3.status_code == 200, f"Expected 200, got {r3.status_code}: {r3.text}"
    scan_res = r3.json()
    assert scan_res["success"] is True, "Scan success flag missing"
    print(f"  [PASS] Live Extraction Succeeded! Saved DB Record ID = {scan_res['id']}")
    print(f"         Parsed Name = '{scan_res['data']['name']}' (${scan_res['data']['hourly_rate']}/hr)\n")
    
    print("=======================================================")
    print("   ALL SYSTEM END-TO-END VERIFICATION TESTS PASSED 100%! ")
    print("=======================================================\n")

if __name__ == "__main__":
    test_system()
