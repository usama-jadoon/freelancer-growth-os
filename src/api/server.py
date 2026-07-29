import json
import sqlite3
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Optional, List

from src.db.database import get_connection, init_db
from src.db.crud import insert_profile_data
from src.scraper.etl import parse_profile

app = FastAPI(title="Freelancer Growth OS - Web Dashboard", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Ensure DB is initialized on startup
@app.on_event("startup")
def startup_event():
    init_db()

class ScanRequest(BaseModel):
    source: str
    profile_id: str
    profile_url: str
    html_content: str

@app.get("/api/stats")
def get_stats():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute("SELECT COUNT(*) FROM profile_data")
    total_profiles = cursor.fetchone()[0]
    
    cursor.execute("SELECT AVG(hourly_rate) FROM profile_data WHERE hourly_rate > 0")
    avg_rate = cursor.fetchone()[0] or 0.0
    
    cursor.execute("SELECT COUNT(DISTINCT source) FROM profile_data")
    total_sources = cursor.fetchone()[0]
    
    conn.close()
    return {
        "total_profiles": total_profiles,
        "avg_hourly_rate": round(avg_rate, 2),
        "total_sources": total_sources,
        "system_status": "Operational (SQLite Native Engine)"
    }

@app.get("/api/profiles")
def get_profiles():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, source, profile_id, profile_url, name, title, hourly_rate, tags, status, acquisition_timestamp FROM profile_data ORDER BY id DESC")
    rows = cursor.fetchall()
    conn.close()
    
    result = []
    for r in rows:
        tags_raw = r["tags"]
        parsed_tags = []
        if tags_raw:
            try:
                parsed_tags = json.loads(tags_raw) if tags_raw.startswith("[") else [t.strip() for t in tags_raw.split(",")]
            except:
                parsed_tags = [tags_raw]
                
        result.append({
            "id": r["id"],
            "source": r["source"],
            "profile_id": r["profile_id"],
            "profile_url": r["profile_url"],
            "name": r["name"] or "Unknown",
            "title": r["title"] or "N/A",
            "hourly_rate": r["hourly_rate"] or 0.0,
            "tags": parsed_tags,
            "status": r["status"],
            "scraped_at": r["acquisition_timestamp"]
        })
    return result

@app.post("/api/scan")
def run_scan(payload: ScanRequest):
    try:
        parsed = parse_profile(payload.html_content, payload.profile_id, payload.source)
        row_id = insert_profile_data(
            source=payload.source,
            profile_id=payload.profile_id,
            profile_url=payload.profile_url,
            raw_payload=parsed,
            parser_version="1.0.0",
            status="parsed",
            name=parsed['name'],
            title=parsed['title'],
            hourly_rate=parsed['hourly_rate'],
            tags=parsed['tags']
        )
        return {"success": True, "id": row_id, "data": parsed}
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.get("/", response_class=HTMLResponse)
def serve_dashboard():
    html_content = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Freelancer Growth OS — Marketplace Intelligence Dashboard</title>
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&family=Outfit:wght@500;600;700;800&display=swap" rel="stylesheet">
    <style>
        :root {
            --bg-dark: #07090e;
            --bg-card: rgba(18, 24, 38, 0.75);
            --bg-card-hover: rgba(28, 36, 56, 0.85);
            --border-glass: rgba(255, 255, 255, 0.08);
            --accent-cyan: #00f2fe;
            --accent-blue: #4facfe;
            --accent-purple: #7f00ff;
            --accent-green: #10b981;
            --text-primary: #f8fafc;
            --text-secondary: #94a3b8;
            --text-muted: #64748b;
        }

        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
            font-family: 'Inter', sans-serif;
        }

        body {
            background-color: var(--bg-dark);
            background-image: 
                radial-gradient(at 0% 0%, rgba(79, 172, 254, 0.12) 0px, transparent 50%),
                radial-gradient(at 100% 100%, rgba(127, 0, 255, 0.12) 0px, transparent 50%);
            background-attachment: fixed;
            color: var(--text-primary);
            min-height: 100vh;
            padding: 2rem;
        }

        .container {
            max-width: 1280px;
            margin: 0 auto;
        }

        /* Header */
        header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding-bottom: 1.5rem;
            border-bottom: 1px solid var(--border-glass);
        }

        .brand {
            display: flex;
            align-items: center;
            gap: 1rem;
        }

        .brand-icon {
            width: 48px;
            height: 48px;
            background: linear-gradient(135deg, var(--accent-cyan), var(--accent-purple));
            border-radius: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 24px;
            box-shadow: 0 0 20px rgba(0, 242, 254, 0.3);
        }

        .brand-text h1 {
            font-family: 'Outfit', sans-serif;
            font-size: 1.6rem;
            font-weight: 700;
            background: linear-gradient(to right, #fff, #94a3b8);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
        }

        .brand-text p {
            color: var(--text-secondary);
            font-size: 0.85rem;
        }

        .btn {
            background: linear-gradient(135deg, var(--accent-blue), var(--accent-purple));
            color: #fff;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 10px;
            font-weight: 600;
            font-size: 0.9rem;
            cursor: pointer;
            transition: all 0.3s ease;
            display: inline-flex;
            align-items: center;
            gap: 0.5rem;
            box-shadow: 0 4px 15px rgba(79, 172, 254, 0.25);
        }

        .btn:hover {
            transform: translateY(-2px);
            box-shadow: 0 6px 20px rgba(79, 172, 254, 0.4);
        }

        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }

        .stat-card {
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border-glass);
            border-radius: 16px;
            padding: 1.5rem;
            transition: all 0.3s ease;
        }

        .stat-card:hover {
            border-color: rgba(79, 172, 254, 0.3);
            transform: translateY(-3px);
        }

        .stat-title {
            color: var(--text-secondary);
            font-size: 0.85rem;
            font-weight: 500;
            margin-bottom: 0.5rem;
        }

        .stat-value {
            font-family: 'Outfit', sans-serif;
            font-size: 2rem;
            font-weight: 700;
            color: #fff;
        }

        .stat-badge {
            display: inline-block;
            margin-top: 0.5rem;
            padding: 0.25rem 0.6rem;
            background: rgba(16, 185, 129, 0.15);
            color: var(--accent-green);
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 600;
        }

        /* Section Header */
        .section-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.25rem;
        }

        .section-header h2 {
            font-family: 'Outfit', sans-serif;
            font-size: 1.25rem;
            font-weight: 600;
        }

        /* Search & Filter Bar */
        .controls-bar {
            display: flex;
            gap: 1rem;
            margin-bottom: 1.5rem;
        }

        .search-input {
            flex: 1;
            background: var(--bg-card);
            border: 1px solid var(--border-glass);
            border-radius: 10px;
            padding: 0.75rem 1rem;
            color: #fff;
            font-size: 0.9rem;
            outline: none;
            transition: border-color 0.2s ease;
        }

        .search-input:focus {
            border-color: var(--accent-blue);
        }

        /* Table */
        .table-container {
            background: var(--bg-card);
            backdrop-filter: blur(12px);
            border: 1px solid var(--border-glass);
            border-radius: 16px;
            overflow: hidden;
        }

        table {
            width: 100%;
            border-collapse: collapse;
            text-align: left;
        }

        th {
            background: rgba(255, 255, 255, 0.03);
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            font-size: 0.8rem;
            font-weight: 600;
            text-transform: uppercase;
            letter-spacing: 0.05em;
            border-bottom: 1px solid var(--border-glass);
        }

        td {
            padding: 1.1rem 1.25rem;
            border-bottom: 1px solid var(--border-glass);
            font-size: 0.9rem;
            color: var(--text-primary);
        }

        tr:last-child td {
            border-bottom: none;
        }

        tr:hover td {
            background: rgba(255, 255, 255, 0.02);
        }

        .user-cell {
            display: flex;
            flex-direction: column;
        }

        .user-name {
            font-weight: 600;
            color: #fff;
        }

        .user-title {
            font-size: 0.8rem;
            color: var(--text-secondary);
        }

        .platform-tag {
            display: inline-block;
            padding: 0.25rem 0.6rem;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 700;
            text-transform: uppercase;
        }

        .platform-upwork {
            background: rgba(20, 168, 0, 0.15);
            color: #14a800;
            border: 1px solid rgba(20, 168, 0, 0.3);
        }

        .platform-fiverr {
            background: rgba(29, 191, 115, 0.15);
            color: #1dbf73;
            border: 1px solid rgba(29, 191, 115, 0.3);
        }

        .tag-pill {
            display: inline-block;
            background: rgba(79, 172, 254, 0.1);
            color: var(--accent-blue);
            padding: 0.2rem 0.5rem;
            border-radius: 4px;
            font-size: 0.75rem;
            margin-right: 0.3rem;
            margin-bottom: 0.2rem;
        }

        .rate-text {
            font-family: 'Outfit', sans-serif;
            font-weight: 700;
            color: var(--accent-cyan);
            font-size: 1rem;
        }

        /* Modal */
        .modal-overlay {
            display: none;
            position: fixed;
            top: 0; left: 0; right: 0; bottom: 0;
            background: rgba(0, 0, 0, 0.75);
            backdrop-filter: blur(8px);
            z-index: 100;
            align-items: center;
            justify-content: center;
        }

        .modal {
            background: #0f172a;
            border: 1px solid var(--border-glass);
            border-radius: 20px;
            width: 100%;
            max-width: 550px;
            padding: 2rem;
            box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5);
        }

        .modal-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }

        .modal-header h3 {
            font-family: 'Outfit', sans-serif;
            font-size: 1.3rem;
        }

        .close-btn {
            background: none;
            border: none;
            color: var(--text-secondary);
            font-size: 1.5rem;
            cursor: pointer;
        }

        .form-group {
            margin-bottom: 1.25rem;
        }

        .form-group label {
            display: block;
            margin-bottom: 0.4rem;
            font-size: 0.85rem;
            color: var(--text-secondary);
        }

        .form-control {
            width: 100%;
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid var(--border-glass);
            border-radius: 8px;
            padding: 0.75rem;
            color: #fff;
            outline: none;
        }

        textarea.form-control {
            height: 120px;
            font-family: monospace;
            font-size: 0.8rem;
        }
    </style>
</head>
<body>
    <div class="container">
        <!-- Header -->
        <header>
            <div class="brand">
                <div class="brand-icon">⚡</div>
                <div class="brand-text">
                    <h1>Freelancer Growth OS</h1>
                    <p>Marketplace Intelligence & Data Scaffold Dashboard</p>
                </div>
            </div>
            <button class="btn" onclick="openModal()">+ Run Live ETL Scan</button>
        </header>

        <!-- Stats Grid -->
        <div class="stats-grid">
            <div class="stat-card">
                <div class="stat-title">Total Profiles Scraped</div>
                <div class="stat-value" id="stat-total">0</div>
                <div class="stat-badge">Active Engine</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Average Hourly Rate</div>
                <div class="stat-value" id="stat-rate">$0.00</div>
                <div class="stat-badge">Market Benchmark</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Platforms Integrated</div>
                <div class="stat-value" id="stat-sources">0</div>
                <div class="stat-badge">Upwork / Fiverr</div>
            </div>
            <div class="stat-card">
                <div class="stat-title">Database Core</div>
                <div class="stat-value" style="font-size: 1.3rem;">SQLite Native</div>
                <div class="stat-badge" style="background: rgba(79, 172, 254, 0.15); color: var(--accent-blue);">Zero-Docker Stack</div>
            </div>
        </div>

        <!-- Section Header & Table -->
        <div class="section-header">
            <h2>Ingested Freelancer Profiles</h2>
            <p style="color: var(--text-secondary); font-size: 0.85rem;">Live records from data.db</p>
        </div>

        <div class="controls-bar">
            <input type="text" class="search-input" id="search-input" placeholder="Search profiles by name, title, or skills..." oninput="filterTable()">
        </div>

        <div class="table-container">
            <table>
                <thead>
                    <tr>
                        <th>Platform</th>
                        <th>Freelancer Details</th>
                        <th>Hourly Rate</th>
                        <th>Extracted Skills & Tags</th>
                        <th>Status</th>
                        <th>Acquisition Time</th>
                    </tr>
                </thead>
                <tbody id="profiles-tbody">
                    <tr><td colspan="6" style="text-align:center; color: var(--text-secondary);">Loading dataset...</td></tr>
                </tbody>
            </table>
        </div>
    </div>

    <!-- Live Scan Modal -->
    <div class="modal-overlay" id="scan-modal">
        <div class="modal">
            <div class="modal-header">
                <h3>Run Live ETL Extraction Scan</h3>
                <button class="close-btn" onclick="closeModal()">&times;</button>
            </div>
            <form id="scan-form" onsubmit="submitScan(event)">
                <div class="form-group">
                    <label>Target Platform</label>
                    <select class="form-control" id="scan-source">
                        <option value="upwork">Upwork</option>
                        <option value="fiverr">Fiverr</option>
                    </select>
                </div>
                <div class="form-group">
                    <label>Profile ID</label>
                    <input type="text" class="form-control" id="scan-id" value="user_demo_99" required>
                </div>
                <div class="form-group">
                    <label>Profile URL</label>
                    <input type="text" class="form-control" id="scan-url" value="https://upwork.com/freelancers/~demo99" required>
                </div>
                <div class="form-group">
                    <label>HTML Scraped Payload</label>
                    <textarea class="form-control" id="scan-html" required><div class="user-name">Alex Rivera</div>
<div class="user-title">Senior Fullstack Next.js Developer</div>
<div class="hourly-rate">$95.00/hr</div>
<div class="skills-list">
    <span class="skill-tag">Next.js</span>
    <span class="skill-tag">React</span>
    <span class="skill-tag">TailwindCSS</span>
    <span class="skill-tag">TypeScript</span>
</div></textarea>
                </div>
                <button type="submit" class="btn" style="width: 100%; justify-content: center;">Run Extraction & Save</button>
            </form>
        </div>
    </div>

    <script>
        let allProfiles = [];

        async function loadData() {
            try {
                const statsRes = await fetch('/api/stats');
                const stats = await statsRes.json();
                document.getElementById('stat-total').innerText = stats.total_profiles;
                document.getElementById('stat-rate').innerText = `$${stats.avg_hourly_rate}`;
                document.getElementById('stat-sources').innerText = stats.total_sources;

                const profRes = await fetch('/api/profiles');
                allProfiles = await profRes.json();
                renderProfiles(allProfiles);
            } catch(e) {
                console.error(e);
            }
        }

        function renderProfiles(data) {
            const tbody = document.getElementById('profiles-tbody');
            if (!data || data.length === 0) {
                tbody.innerHTML = `<tr><td colspan="6" style="text-align:center; color: var(--text-secondary);">No profiles found in database. Run a scan!</td></tr>`;
                return;
            }

            tbody.innerHTML = data.map(p => {
                const platformClass = p.source.toLowerCase() === 'upwork' ? 'platform-upwork' : 'platform-fiverr';
                const tagsHtml = p.tags.map(t => `<span class="tag-pill">${t}</span>`).join('');
                
                return `
                    <tr>
                        <td><span class="platform-tag ${platformClass}">${p.source}</span></td>
                        <td>
                            <div class="user-cell">
                                <span class="user-name">${p.name}</span>
                                <span class="user-title">${p.title}</span>
                            </div>
                        </td>
                        <td><span class="rate-text">$${p.hourly_rate}/hr</span></td>
                        <td>${tagsHtml || '<span style="color:var(--text-muted)">None</span>'}</td>
                        <td><span style="color:var(--accent-green); font-weight:600;">✓ ${p.status}</span></td>
                        <td style="color:var(--text-secondary); font-size:0.8rem;">${p.scraped_at || 'Just now'}</td>
                    </tr>
                `;
            }).join('');
        }

        function filterTable() {
            const query = document.getElementById('search-input').value.toLowerCase();
            const filtered = allProfiles.filter(p => 
                p.name.toLowerCase().includes(query) ||
                p.title.toLowerCase().includes(query) ||
                p.tags.some(t => t.toLowerCase().includes(query))
            );
            renderProfiles(filtered);
        }

        function openModal() { document.getElementById('scan-modal').style.display = 'flex'; }
        function closeModal() { document.getElementById('scan-modal').style.display = 'none'; }

        async function submitScan(e) {
            e.preventDefault();
            const payload = {
                source: document.getElementById('scan-source').value,
                profile_id: document.getElementById('scan-id').value,
                profile_url: document.getElementById('scan-url').value,
                html_content: document.getElementById('scan-html').value,
            };

            try {
                const res = await fetch('/api/scan', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                if (res.ok) {
                    closeModal();
                    loadData();
                } else {
                    const err = await res.json();
                    alert('Extraction Error: ' + err.detail);
                }
            } catch(e) {
                alert('Network Error');
            }
        }

        loadData();
    </script>
</body>
</html>"""
    return html_content
