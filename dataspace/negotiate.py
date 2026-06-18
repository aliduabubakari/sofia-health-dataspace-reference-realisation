from __future__ import annotations

from journal_demo.db import connect
from journal_demo.paths import DATASPACE_DB
from dataspace.consumers import get_consumer_allowed_purposes, get_consumer_profile
from dataspace.init_registry import init_registry
from dataspace.policies import get_allowed_purposes, get_asset_policy


def request_access(consumer_id: str, consumer_role: str, asset_name: str, purpose: str) -> dict:
    init_registry()
    with connect(DATASPACE_DB) as conn:
        asset = conn.execute(
            "SELECT asset_name, access_tier FROM assets WHERE asset_name = ?",
            [asset_name],
        ).fetchone()
        if asset is None:
            status = "DENIED"
            reason = "asset_not_found"
        else:
            _, access_tier = asset
            policy = get_asset_policy(asset_name)
            profile = get_consumer_profile(consumer_id)
            if profile is None:
                status = "DENIED"
                reason = "unknown_consumer"
            elif profile["consumer_role"] != consumer_role:
                status = "DENIED"
                reason = (
                    f"consumer_role_mismatch:profile={profile['consumer_role']}:requested={consumer_role}"
                )
            elif access_tier != policy["access_tier"]:
                status = "DENIED"
                reason = f"registry_policy_mismatch:{access_tier}:{policy['access_tier']}"
            elif consumer_role not in policy.get("allowed_roles", []):
                status = "DENIED"
                reason = f"role_not_allowed:{consumer_role}"
            elif purpose not in get_allowed_purposes(policy):
                status = "DENIED"
                reason = f"asset_purpose_not_allowed:{purpose}"
            elif purpose not in get_consumer_allowed_purposes(profile):
                status = "DENIED"
                reason = f"consumer_purpose_not_allowed:{purpose}"
            else:
                status = "APPROVED"
                reason = f"policy_match:{policy['policy_file']}:{profile['profile_file']}"

        request_id = conn.execute("SELECT nextval('request_id_seq')").fetchone()[0]
        conn.execute(
            """
            INSERT INTO access_requests
            (request_id, consumer_id, consumer_role, asset_name, purpose, status, decision_reason)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            """,
            [request_id, consumer_id, consumer_role, asset_name, purpose, status, reason],
        )
        event_id = conn.execute("SELECT nextval('event_id_seq')").fetchone()[0]
        conn.execute(
            """
            INSERT INTO audit_log (event_id, event_type, entity_name, details)
            VALUES (?, ?, ?, ?)
            """,
            [
                event_id,
                "access_requested",
                asset_name,
                (
                    f"request_id={request_id}; consumer_id={consumer_id}; "
                    f"consumer_role={consumer_role}; purpose={purpose}; status={status}; reason={reason}"
                ),
            ],
        )
        return {
            "request_id": request_id,
            "asset_name": asset_name,
            "status": status,
            "reason": reason,
        }
