from __future__ import annotations

from journal_demo.db import connect
from journal_demo.paths import DATASPACE_DB


def init_registry() -> None:
    with connect(DATASPACE_DB) as conn:
        conn.execute("CREATE SEQUENCE IF NOT EXISTS asset_id_seq START 1")
        conn.execute("CREATE SEQUENCE IF NOT EXISTS request_id_seq START 1")
        conn.execute("CREATE SEQUENCE IF NOT EXISTS contract_id_seq START 1")
        conn.execute("CREATE SEQUENCE IF NOT EXISTS event_id_seq START 1")
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS assets (
                asset_id INTEGER PRIMARY KEY,
                provider VARCHAR,
                asset_name VARCHAR UNIQUE,
                db_path VARCHAR,
                table_name VARCHAR,
                access_tier VARCHAR,
                allowed_purposes VARCHAR,
                policy_file VARCHAR,
                delivery_mode VARCHAR,
                query_mode VARCHAR,
                policy_summary VARCHAR,
                description VARCHAR
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS access_requests (
                request_id INTEGER PRIMARY KEY,
                consumer_id VARCHAR,
                consumer_role VARCHAR,
                asset_name VARCHAR,
                purpose VARCHAR,
                status VARCHAR,
                decision_reason VARCHAR
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS contracts (
                contract_id INTEGER PRIMARY KEY,
                request_id INTEGER,
                asset_name VARCHAR,
                consumer_id VARCHAR,
                grant_status VARCHAR
            )
            """
        )
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS audit_log (
                event_id INTEGER PRIMARY KEY,
                event_type VARCHAR,
                entity_name VARCHAR,
                details VARCHAR
            )
            """
        )


if __name__ == "__main__":
    init_registry()
