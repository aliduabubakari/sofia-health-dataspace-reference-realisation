from __future__ import annotations

from dataspace.orchestrate_access import materialize_asset


def materialize(contract_id: int, target_table: str | None = None) -> str:
    return materialize_asset(contract_id=contract_id, target_table=target_table)

