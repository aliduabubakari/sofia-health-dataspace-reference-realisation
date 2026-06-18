from __future__ import annotations

from journal_demo.db import connect
from journal_demo.paths import CONSUMER_DB, DATASPACE_DB
from dataspace.init_registry import init_registry
from dataspace.policies import get_asset_policy


def materialize_asset(contract_id: int, target_table: str | None = None) -> str:
    init_registry()
    with connect(DATASPACE_DB) as registry:
        row = registry.execute(
            """
            SELECT c.asset_name, c.grant_status, a.db_path, a.table_name, c.consumer_id
            FROM contracts c
            JOIN assets a ON a.asset_name = c.asset_name
            WHERE c.contract_id = ?
            """,
            [contract_id],
        ).fetchone()
    if row is None:
        raise ValueError(f"Unknown contract_id={contract_id}")
    asset_name, grant_status, db_path, source_table, consumer_id = row
    if grant_status != "GRANTED":
        raise PermissionError(f"Contract {contract_id} is not granted.")

    policy = get_asset_policy(asset_name)
    delivery_mode = policy.get("delivery_mode", "consumer_workspace_copy")
    if delivery_mode != "consumer_workspace_copy":
        raise NotImplementedError(f"Unsupported delivery_mode={delivery_mode}")

    target_table = target_table or asset_name
    with connect(CONSUMER_DB) as consumer_conn:
        consumer_conn.execute(f"DROP TABLE IF EXISTS {target_table}")
        consumer_conn.execute(f"ATTACH '{db_path}' AS provider_db")
        consumer_conn.execute(
            f"CREATE TABLE {target_table} AS SELECT * FROM provider_db.{source_table}"
        )
        consumer_conn.execute("DETACH provider_db")

    with connect(DATASPACE_DB) as registry:
        event_id = registry.execute("SELECT nextval('event_id_seq')").fetchone()[0]
        registry.execute(
            """
            INSERT INTO audit_log (event_id, event_type, entity_name, details)
            VALUES (?, ?, ?, ?)
            """,
            [
                event_id,
                "asset_materialized",
                asset_name,
                (
                    f"contract_id={contract_id}; consumer_id={consumer_id}; "
                    f"target_table={target_table}; query_mode={policy.get('query_mode', 'consumer_workspace_sql')}"
                ),
            ],
        )
    return target_table
