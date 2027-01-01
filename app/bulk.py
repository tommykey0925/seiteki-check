"""ユーザーの一括登録。"""

import sqlite3


def bulk_insert_users(conn: sqlite3.Connection, rows: list[tuple[str, str]]) -> None:
    """複数ユーザーを1回の INSERT で登録する。"""
    conn.executemany(
        "INSERT INTO users (name, email) VALUES (?, ?)",
        rows,
    )
    conn.commit()
