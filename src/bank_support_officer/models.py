"""Models for Bank Support Officer."""

from __future__ import annotations

import sqlite3
from dataclasses import dataclass

from pydantic import BaseModel


@dataclass
class DatabaseConn:
    """A wrapper over the SQLite connection."""

    sqlite_conn: sqlite3.Connection

    async def customer_name(self, *, id: int) -> str | None:
        query = "SELECT name FROM customers WHERE id=?"
        cur = self.sqlite_conn.execute(query, (id,))
        row = cur.fetchone()
        if row:
            return row[0]
        return None
    
    async def customer_balance(self, *, id: int) -> float:
        query = "SELECT balance FROM customers WHERE id=?"
        cur = self.sqlite_conn.execute(query, (id,))
        row = cur.fetchone()
        if row:
            return row[0]
        else:
            raise ValueError('Customer not found')


@dataclass
class SupportDependencies:
    customer_id: int
    db: DatabaseConn


class SupportOutput(BaseModel):
    support_advice: str
    """Advice returned to the customer"""
    block_card: bool
    """Whether to block their card or not"""
    risk: int
    """Risk level of query"""