"""SQLite-based pricing cache with TTL support."""

from __future__ import annotations

import hashlib
import json
import os
import time
from typing import Optional

import aiosqlite

DEFAULT_DB_PATH = os.getenv("CACHE_DB_PATH", "pricing_cache.db")
DEFAULT_TTL_HOURS = int(os.getenv("CACHE_TTL_HOURS", "24"))


class PricingCache:
    """SQLite cache for pricing data with time-based expiry."""

    def __init__(self, db_path: str = DEFAULT_DB_PATH, default_ttl_hours: int = DEFAULT_TTL_HOURS):
        self.db_path = db_path
        self.default_ttl_hours = default_ttl_hours
        self._db: Optional[aiosqlite.Connection] = None

    async def _get_db(self) -> aiosqlite.Connection:
        if self._db is None:
            self._db = await aiosqlite.connect(self.db_path)
            await self._db.execute("""
                CREATE TABLE IF NOT EXISTS pricing_cache (
                    key TEXT PRIMARY KEY,
                    data TEXT NOT NULL,
                    fetched_at REAL NOT NULL,
                    ttl_hours INTEGER NOT NULL
                )
            """)
            await self._db.commit()
        return self._db

    async def close(self) -> None:
        if self._db:
            await self._db.close()
            self._db = None

    @staticmethod
    def _make_key(category: str, identifier: str) -> str:
        raw = f"{category}:{identifier}"
        return hashlib.sha256(raw.encode()).hexdigest()[:32]

    async def get(self, category: str, identifier: str) -> Optional[dict]:
        """Get cached data if it exists and hasn't expired."""
        db = await self._get_db()
        key = self._make_key(category, identifier)
        cursor = await db.execute(
            "SELECT data, fetched_at, ttl_hours FROM pricing_cache WHERE key = ?",
            (key,),
        )
        row = await cursor.fetchone()
        if row is None:
            return None

        data_str, fetched_at, ttl_hours = row
        age_hours = (time.time() - fetched_at) / 3600
        if age_hours > ttl_hours:
            await db.execute("DELETE FROM pricing_cache WHERE key = ?", (key,))
            await db.commit()
            return None

        return json.loads(data_str)

    async def set(
        self, category: str, identifier: str, data: dict, ttl_hours: Optional[int] = None
    ) -> None:
        """Store data in cache with TTL."""
        db = await self._get_db()
        key = self._make_key(category, identifier)
        await db.execute(
            """INSERT OR REPLACE INTO pricing_cache (key, data, fetched_at, ttl_hours)
               VALUES (?, ?, ?, ?)""",
            (key, json.dumps(data), time.time(), ttl_hours or self.default_ttl_hours),
        )
        await db.commit()

    async def invalidate(self, category: str, identifier: str) -> None:
        """Remove a specific cache entry."""
        db = await self._get_db()
        key = self._make_key(category, identifier)
        await db.execute("DELETE FROM pricing_cache WHERE key = ?", (key,))
        await db.commit()

    async def clear_expired(self) -> int:
        """Remove all expired entries. Returns count of removed entries."""
        db = await self._get_db()
        cursor = await db.execute(
            "DELETE FROM pricing_cache WHERE (? - fetched_at) / 3600.0 > ttl_hours",
            (time.time(),),
        )
        await db.commit()
        return cursor.rowcount

    async def clear_all(self) -> None:
        """Clear the entire cache."""
        db = await self._get_db()
        await db.execute("DELETE FROM pricing_cache")
        await db.commit()
