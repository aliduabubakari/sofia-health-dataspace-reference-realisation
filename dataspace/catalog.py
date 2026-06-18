from __future__ import annotations

from journal_demo.db import connect
from journal_demo.paths import DATASPACE_DB
from dataspace.init_registry import init_registry
from dataspace.policies import get_asset_policy, get_allowed_purposes, summarize_policy


def register_asset(
    provider: str,
    asset_name: str,
    db_path: str,
    table_name: str,
    description: str,
) -> None:
    init_registry()
    policy = get_asset_policy(asset_name)
    access_tier = policy["access_tier"]
    allowed_purposes = ",".join(get_allowed_purposes(policy))
    policy_file = policy["policy_file"]
    delivery_mode = policy.get("delivery_mode", "consumer_workspace_copy")
    query_mode = policy.get("query_mode", "consumer_workspace_sql")
    policy_summary = summarize_policy(policy)
    with connect(DATASPACE_DB) as conn:
        existing = conn.execute(
            "SELECT asset_id FROM assets WHERE asset_name = ?",
            [asset_name],
        ).fetchone()
        if existing is None:
            asset_id = conn.execute("SELECT nextval('asset_id_seq')").fetchone()[0]
        else:
            asset_id = existing[0]
            conn.execute("DELETE FROM assets WHERE asset_name = ?", [asset_name])
        conn.execute(
            """
            INSERT INTO assets
            (
                asset_id, provider, asset_name, db_path, table_name, access_tier,
                allowed_purposes, policy_file, delivery_mode, query_mode, policy_summary, description
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            [
                asset_id,
                provider,
                asset_name,
                db_path,
                table_name,
                access_tier,
                allowed_purposes,
                policy_file,
                delivery_mode,
                query_mode,
                policy_summary,
                description,
            ],
        )


def list_assets():
    init_registry()
    with connect(DATASPACE_DB) as conn:
        return conn.execute(
            """
            SELECT provider, asset_name, access_tier, allowed_purposes, query_mode, description
            FROM assets
            ORDER BY provider, asset_name
            """
        ).df()
