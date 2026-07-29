import sqlite3
import os
import psycopg2
from psycopg2.extras import Json

# Determine if we should use SQLite or Postgres
USE_POSTGRES = os.environ.get("USE_POSTGRES", "false").lower() == "true"
DB_PATH = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "data.db")

def get_connection():
    if USE_POSTGRES:
        conn = psycopg2.connect(
            dbname=os.environ.get("DB_NAME", "freelancer_os"),
            user=os.environ.get("DB_USER", "postgres"),
            password=os.environ.get("DB_PASSWORD", "postgres"),
            host=os.environ.get("DB_HOST", "localhost"),
            port=os.environ.get("DB_PORT", "5432")
        )
        return conn
    else:
        conn = sqlite3.connect(DB_PATH)
        conn.row_factory = sqlite3.Row
        return conn

def init_db():
    conn = get_connection()
    cursor = conn.cursor()
    
    schema_file = "schema.sql" if USE_POSTGRES else "schema_sqlite.sql"
    schema_path = os.path.join(os.path.dirname(__file__), schema_file)
    
    with open(schema_path, "r", encoding="utf-8") as f:
        schema_sql = f.read()
    
    if USE_POSTGRES:
        cursor.execute(schema_sql)
    else:
        cursor.executescript(schema_sql)
        
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    print("Database initialized successfully.")
