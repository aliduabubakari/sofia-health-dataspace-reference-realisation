from __future__ import annotations

from functools import lru_cache
from pathlib import Path

import yaml

from journal_demo.paths import POLICIES


@lru_cache(maxsize=1)
def load_policy_catalog() -> dict[str, dict]:
    catalog: dict[str, dict] = {}
    for policy_path in sorted(POLICIES.glob("*.yaml")):
        payload = yaml.safe_load(policy_path.read_text()) or {}
        for asset_name, policy in (payload.get("assets") or {}).items():
            catalog[asset_name] = {
                "policy_file": policy_path.name,
                **policy,
            }
    return catalog


def refresh_policy_catalog() -> None:
    load_policy_catalog.cache_clear()


def get_asset_policy(asset_name: str) -> dict:
    policy = load_policy_catalog().get(asset_name)
    if policy is None:
        raise KeyError(f"No policy found for asset '{asset_name}' in {POLICIES}")
    return policy


def get_allowed_purposes(policy: dict) -> list[str]:
    purposes = policy.get("allowed_purposes")
    if purposes:
        return list(purposes)
    if "allowed_purpose" in policy:
        return [policy["allowed_purpose"]]
    return []


def summarize_policy(policy: dict) -> str:
    roles = ",".join(policy.get("allowed_roles", []))
    purposes = ",".join(get_allowed_purposes(policy))
    delivery_mode = policy.get("delivery_mode", "consumer_workspace_copy")
    query_mode = policy.get("query_mode", "consumer_workspace_sql")
    return (
        f"roles={roles}; purposes={purposes}; "
        f"delivery_mode={delivery_mode}; query_mode={query_mode}"
    )
