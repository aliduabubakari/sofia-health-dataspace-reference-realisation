from __future__ import annotations

from journal_demo.db import connect
from journal_demo.paths import DATASPACE_DB
from dataspace.init_registry import init_registry


def issue_contract(request_id: int) -> dict:
    init_registry()
    with connect(DATASPACE_DB) as conn:
        req = conn.execute(
            """
            SELECT consumer_id, asset_name, status
            FROM access_requests
            WHERE request_id = ?
            """,
            [request_id],
        ).fetchone()
        if req is None:
            raise ValueError(f"Unknown request_id={request_id}")
        consumer_id, asset_name, status = req
        grant_status = "GRANTED" if status == "APPROVED" else "REJECTED"
        contract_id = conn.execute("SELECT nextval('contract_id_seq')").fetchone()[0]
        conn.execute(
            """
            INSERT INTO contracts (contract_id, request_id, asset_name, consumer_id, grant_status)
            VALUES (?, ?, ?, ?, ?)
            """,
            [contract_id, request_id, asset_name, consumer_id, grant_status],
        )
        event_id = conn.execute("SELECT nextval('event_id_seq')").fetchone()[0]
        conn.execute(
            """
            INSERT INTO audit_log (event_id, event_type, entity_name, details)
            VALUES (?, ?, ?, ?)
            """,
            [
                event_id,
                "contract_issued",
                asset_name,
                f"request_id={request_id}; consumer_id={consumer_id}; grant_status={grant_status}",
            ],
        )
        return {
            "contract_id": contract_id,
            "asset_name": asset_name,
            "consumer_id": consumer_id,
            "grant_status": grant_status,
        }
