from __future__ import annotations

import json
from contextlib import contextmanager
from pathlib import Path

import duckdb


@contextmanager
def connect(db_path: Path):
    db_path.parent.mkdir(parents=True, exist_ok=True)
    conn = duckdb.connect(str(db_path))
    try:
        yield conn
    finally:
        conn.close()


def reset_database(db_path: Path) -> None:
    if db_path.exists():
        db_path.unlink()


def table_exists(conn: duckdb.DuckDBPyConnection, table_name: str) -> bool:
    row = conn.execute(
        """
        SELECT COUNT(*)
        FROM information_schema.tables
        WHERE table_name = ?
        """,
        [table_name],
    ).fetchone()
    return bool(row and row[0])


def write_dataframe(conn: duckdb.DuckDBPyConnection, table_name: str, df, replace: bool = True) -> None:
    if replace and table_exists(conn, table_name):
        conn.execute(f"DROP TABLE IF EXISTS {table_name}")
    conn.register("_tmp_df", df)
    conn.execute(f"CREATE TABLE {table_name} AS SELECT * FROM _tmp_df")
    conn.unregister("_tmp_df")


def insert_json_row(conn: duckdb.DuckDBPyConnection, table_name: str, payload: dict) -> None:
    columns = ", ".join(payload.keys())
    placeholders = ", ".join(["?"] * len(payload))
    values = [json.dumps(v) if isinstance(v, (dict, list)) else v for v in payload.values()]
    conn.execute(f"INSERT INTO {table_name} ({columns}) VALUES ({placeholders})", values)
