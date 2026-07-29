import json
from src.db.database import get_connection, USE_POSTGRES

def insert_profile_data(
    source, profile_id, profile_url, raw_payload, 
    parser_version, status='raw', tags=None, **kwargs
):
    conn = get_connection()
    cursor = conn.cursor()
    
    # Extract optional fields
    name = kwargs.get('name')
    title = kwargs.get('title')
    hourly_rate = kwargs.get('hourly_rate')
    freshness_score = kwargs.get('freshness_score')
    failure_reason = kwargs.get('failure_reason')
    
    if USE_POSTGRES:
        # PostgreSQL JSONB requires proper json dump or dict
        if isinstance(raw_payload, str):
            raw_payload = json.loads(raw_payload)
        
        # Tags array
        if tags and isinstance(tags, str):
            tags = json.loads(tags)
            
        sql = """
            INSERT INTO profile_data (
                source, profile_id, profile_url, raw_payload, parser_version, status,
                name, title, hourly_rate, tags, freshness_score, failure_reason
            ) VALUES (
                %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s
            ) ON CONFLICT (source, profile_id) DO UPDATE SET
                profile_url = EXCLUDED.profile_url,
                raw_payload = EXCLUDED.raw_payload,
                parser_version = EXCLUDED.parser_version,
                status = EXCLUDED.status,
                name = EXCLUDED.name,
                title = EXCLUDED.title,
                hourly_rate = EXCLUDED.hourly_rate,
                tags = EXCLUDED.tags,
                freshness_score = EXCLUDED.freshness_score,
                failure_reason = EXCLUDED.failure_reason
            RETURNING id;
        """
        import psycopg2.extras
        cursor.execute(sql, (
            source, profile_id, profile_url, psycopg2.extras.Json(raw_payload), 
            parser_version, status,
            name, title, hourly_rate, tags, freshness_score, failure_reason
        ))
        row_id = cursor.fetchone()[0]
    else:
        # SQLite
        if isinstance(raw_payload, dict):
            raw_payload = json.dumps(raw_payload)
            
        if tags and isinstance(tags, list):
            tags = json.dumps(tags)
            
        sql = """
            INSERT INTO profile_data (
                source, profile_id, profile_url, raw_payload, parser_version, status,
                name, title, hourly_rate, tags, freshness_score, failure_reason
            ) VALUES (
                ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?
            )
            ON CONFLICT(source, profile_id) DO UPDATE SET
                profile_url=excluded.profile_url,
                raw_payload=excluded.raw_payload,
                parser_version=excluded.parser_version,
                status=excluded.status,
                name=excluded.name,
                title=excluded.title,
                hourly_rate=excluded.hourly_rate,
                tags=excluded.tags,
                freshness_score=excluded.freshness_score,
                failure_reason=excluded.failure_reason
        """
        cursor.execute(sql, (
            source, profile_id, profile_url, raw_payload, parser_version, status,
            name, title, hourly_rate, tags, freshness_score, failure_reason
        ))
        row_id = cursor.lastrowid
        
    conn.commit()
    conn.close()
    return row_id
