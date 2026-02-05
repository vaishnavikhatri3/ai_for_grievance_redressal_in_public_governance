"""
Script to create the PostgreSQL database for Samadhan Setu
"""

import os
import psycopg2
from psycopg2 import sql
from psycopg2.extensions import ISOLATION_LEVEL_AUTOCOMMIT
from dotenv import load_dotenv
from urllib.parse import urlparse

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    raise ValueError("DATABASE_URL not found in environment variables")

# ✅ SAFE URL parsing
parsed = urlparse(DATABASE_URL)

user = parsed.username
password = parsed.password
host = parsed.hostname
port = parsed.port or 5432
dbname = parsed.path.lstrip("/")

print("Attempting to connect to PostgreSQL...")
print(f"Host: {host}")
print(f"Port: {port}")
print(f"User: {user}")
print(f"Database to create: {dbname}")

try:
    conn = psycopg2.connect(
        host=host,
        port=port,
        user=user,
        password=password,
        database="postgres"
    )
    conn.set_isolation_level(ISOLATION_LEVEL_AUTOCOMMIT)

    cursor = conn.cursor()

    cursor.execute("SELECT 1 FROM pg_database WHERE datname = %s", (dbname,))
    exists = cursor.fetchone()

    if exists:
        print(f"✓ Database '{dbname}' already exists!")
    else:
        cursor.execute(sql.SQL("CREATE DATABASE {}").format(sql.Identifier(dbname)))
        print(f"✓ Database '{dbname}' created successfully!")

    cursor.close()
    conn.close()
    print("\n✓ Database setup complete!")

except Exception as e:
    print(f"\n✗ Error: {e}")
    exit(1)
