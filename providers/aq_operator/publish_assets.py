from __future__ import annotations

from dataspace.catalog import register_asset
from journal_demo.paths import AQ_DB


def publish_assets() -> None:
    register_asset(
        provider="aq_operator",
        asset_name="aq_detailed_asset",
        db_path=str(AQ_DB),
        table_name="aq_detailed_asset",
        description="Canonical detailed AQ asset for richer analysis.",
    )
    register_asset(
        provider="aq_operator",
        asset_name="aq_reporting_asset",
        db_path=str(AQ_DB),
        table_name="aq_reporting_asset",
        description="District-level AQ reporting asset with monthly pollutant summaries.",
    )


if __name__ == "__main__":
    publish_assets()
