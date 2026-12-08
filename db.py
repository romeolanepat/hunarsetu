"""SQLite schema and small helpers. No phone, email, address or ID columns, by design."""
import os
import sqlite3

from config import writable_dir

SCHEMA = """
CREATE TABLE IF NOT EXISTS profiles (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  first_name TEXT NOT NULL,
  locality_id TEXT NOT NULL,
  role TEXT NOT NULL CHECK (role IN ('need','offer')),
  skill_id TEXT NOT NULL,
  level TEXT NOT NULL CHECK (level IN ('beginner','intermediate','expert')),
  languages TEXT NOT NULL,
  slots TEXT NOT NULL,
  raw_text TEXT NOT NULL,
  parsed_by TEXT NOT NULL CHECK (parsed_by IN ('ai','keyword','manual')),
  risk TEXT NOT NULL CHECK (risk IN ('low','medium','high')),
  is_org INTEGER NOT NULL DEFAULT 0,
  org_type TEXT CHECK (org_type IN ('repair_cafe','ngo','school','professional')),
  handles_high_risk INTEGER NOT NULL DEFAULT 0,
  is_simulated INTEGER NOT NULL DEFAULT 0,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
CREATE TABLE IF NOT EXISTS matches (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  need_id INTEGER NOT NULL REFERENCES profiles(id),
  offer_id INTEGER NOT NULL REFERENCES profiles(id),
  score REAL NOT NULL,
  breakdown_json TEXT NOT NULL,
  why_text TEXT,
  intro_text TEXT,
  status TEXT NOT NULL DEFAULT 'suggested'
    CHECK (status IN ('suggested','need_accepted','offer_accepted','confirmed','declined')),
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
  confirmed_at TEXT,
  UNIQUE (need_id, offer_id)
);
CREATE TABLE IF NOT EXISTS rule_log (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  profile_id INTEGER NOT NULL REFERENCES profiles(id),
  rule_id TEXT NOT NULL,
  message TEXT NOT NULL,
  created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);
"""

PROFILE_FIELDS = ("first_name", "locality_id", "role", "skill_id", "level", "languages", "slots",
                  "raw_text", "parsed_by", "risk", "is_org", "org_type", "handles_high_risk", "is_simulated")


def db_path():
    return os.path.join(writable_dir(), "hunarsetu.db")


def connect(path=None):
    conn = sqlite3.connect(path or db_path())
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db(conn):
    conn.executescript(SCHEMA)
    conn.commit()


def insert_profile(conn, **fields):
    row = {k: fields.get(k) for k in PROFILE_FIELDS}
    row["is_org"] = row["is_org"] or 0
    row["handles_high_risk"] = row["handles_high_risk"] or 0
    row["is_simulated"] = row["is_simulated"] or 0
    cur = conn.execute(
        f"INSERT INTO profiles ({','.join(PROFILE_FIELDS)}) VALUES ({','.join('?' * len(PROFILE_FIELDS))})",
        [row[k] for k in PROFILE_FIELDS])
    conn.commit()
    return cur.lastrowid
