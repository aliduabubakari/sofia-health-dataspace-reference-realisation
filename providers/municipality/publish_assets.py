from __future__ import annotations

from dataspace.catalog import register_asset
from journal_demo.paths import MUNICIPALITY_DB


def publish_assets() -> None:
    register_asset(
        provider="municipality",
        asset_name="municipality_research_asset",
        db_path=str(MUNICIPALITY_DB),
        table_name="municipality_research_asset",
        description="Semantically normalized cohort-oriented municipality asset.",
    )
    register_asset(
        provider="municipality",
        asset_name="municipality_reporting_asset",
        db_path=str(MUNICIPALITY_DB),
        table_name="municipality_reporting_asset",
        description="District-level municipal reporting asset with age-band counts.",
    )


if __name__ == "__main__":
    publish_assets()
