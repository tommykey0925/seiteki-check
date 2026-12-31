"""ユーザー管理のための小さなリポジトリ層。"""

import sqlite3
from dataclasses import dataclass


@dataclass
class User:
    id: int
    name: str
    email: str


class UserRepository:
    def __init__(self, path: str = ":memory:") -> None:
        self.conn = sqlite3.connect(path)
        self.conn.execute(
            "CREATE TABLE IF NOT EXISTS users ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, "
            "name TEXT NOT NULL, "
            "email TEXT NOT NULL UNIQUE)"
        )

    def create(self, name: str, email: str) -> User:
        cur = self.conn.execute(
            "INSERT INTO users (name, email) VALUES (?, ?)", (name, email)
        )
        self.conn.commit()
        return User(cur.lastrowid, name, email)

    def get(self, user_id: int) -> User | None:
        row = self.conn.execute(
            "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
        ).fetchone()
        if row is None:
            return None
        return User(*row)

    def list(self) -> list[User]:
        rows = self.conn.execute(
            "SELECT id, name, email FROM users ORDER BY id"
        ).fetchall()
        return [User(*row) for row in rows]
