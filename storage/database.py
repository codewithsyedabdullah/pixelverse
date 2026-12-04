
"""SQLite persistence for PIXELVERSE simulation snapshots."""

from __future__ import annotations

import json
import sqlite3
from pathlib import Path


DEFAULT_DB_PATH = Path(__file__).with_name("pixelverse.sqlite")


class SnapshotDatabase:
    """Store and manage simulation snapshots using SQLite."""

    def __init__(self, db_path=DEFAULT_DB_PATH):
        self.db_path = Path(db_path)
        self._create_table()

    def _connect(self):
        return sqlite3.connect(self.db_path)

    def _create_table(self):
        with self._connect() as connection:
            connection.execute("""
                CREATE TABLE IF NOT EXISTS snapshots (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL UNIQUE,
                    data TEXT NOT NULL,
                    created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
                )
            """)

    def save_snapshot(self, name, data):
        """Save or replace a named snapshot."""
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Snapshot name cannot be empty")

        if not isinstance(data, dict):
            raise TypeError("Snapshot data must be a dictionary")

        serialized = json.dumps(data)

        with self._connect() as connection:
            connection.execute("""
                INSERT INTO snapshots (name, data)
                VALUES (?, ?)
                ON CONFLICT(name) DO UPDATE SET
                    data = excluded.data,
                    created_at = CURRENT_TIMESTAMP
            """, (name.strip(), serialized))

    def load_snapshot(self, name):
        """Load a snapshot by name. Return None if it does not exist."""
        with self._connect() as connection:
            row = connection.execute(
                "SELECT data FROM snapshots WHERE name = ?",
                (name,)
            ).fetchone()

        return json.loads(row[0]) if row else None

    def delete_snapshot(self, name):
        """Delete one snapshot. Return True if it existed."""
        with self._connect() as connection:
            cursor = connection.execute(
                "DELETE FROM snapshots WHERE name = ?",
                (name,)
            )
            return cursor.rowcount > 0

    def list_snapshots(self):
        """Return snapshot names and creation timestamps."""
        with self._connect() as connection:
            rows = connection.execute("""
                SELECT name, created_at
                FROM snapshots
                ORDER BY created_at DESC, id DESC
            """).fetchall()

        return [
            {"name": name, "created_at": created_at}
            for name, created_at in rows
        ]

    def clear_snapshots(self):
        """Delete all snapshots and return the number deleted."""
        with self._connect() as connection:
            cursor = connection.execute("DELETE FROM snapshots")
            return cursor.rowcount

