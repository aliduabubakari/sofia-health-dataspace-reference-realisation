from __future__ import annotations

from datetime import datetime, timezone


def lineage_record(provider: str, asset_name: str, source_name: str, transform_summary: str) -> dict:
    return {
        "provider": provider,
        "asset_name": asset_name,
        "source_name": source_name,
        "transform_summary": transform_summary,
        "created_at": datetime.now(timezone.utc).isoformat(),
    }

