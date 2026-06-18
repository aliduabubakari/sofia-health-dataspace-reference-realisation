from __future__ import annotations

from journal_demo.db import connect, insert_json_row, write_dataframe
from journal_demo.paths import MUNICIPALITY_DB
from semtx.derive_assets import derive_municipality_assets
from semtx.lineage import lineage_record


def run_preparation() -> dict:
    with connect(MUNICIPALITY_DB) as conn:
        raw_df = conn.execute("SELECT * FROM raw_municipality_records").df()
        research_df, reporting_df = derive_municipality_assets(raw_df)
        write_dataframe(conn, "municipality_research_asset", research_df)
        write_dataframe(conn, "municipality_reporting_asset", reporting_df)
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS asset_lineage (
                provider VARCHAR,
                asset_name VARCHAR,
                source_name VARCHAR,
                transform_summary VARCHAR,
                created_at TIMESTAMP
            )
            """
        )
        insert_json_row(
            conn,
            "asset_lineage",
            lineage_record(
                provider="municipality",
                asset_name="municipality_reporting_asset",
                source_name="raw_municipality_records",
                transform_summary="hash identifiers, remove addresses, generalize ages, aggregate by district and month",
            ),
        )
    return {
        "research_rows": len(research_df),
        "reporting_rows": len(reporting_df),
    }


if __name__ == "__main__":
    print(run_preparation())

