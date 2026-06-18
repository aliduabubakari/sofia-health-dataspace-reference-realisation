from __future__ import annotations

from dataspace.contracts import issue_contract
from dataspace.negotiate import request_access


def request_and_contract(consumer_id: str, consumer_role: str, asset_name: str, purpose: str) -> dict:
    request = request_access(consumer_id, consumer_role, asset_name, purpose)
    contract = issue_contract(request["request_id"])
    return {"request": request, "contract": contract}

