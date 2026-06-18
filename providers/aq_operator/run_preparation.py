from __future__ import annotations

from journal_demo.db import connect, insert_json_row, write_dataframe
from journal_demo.paths import AQ_DB
from semtx.derive_assets import derive_aq_assets
from semtx.lineage import lineage_record


def run_preparation() -> dict:
    with connect(AQ_DB) as conn:
        raw_df = conn.execute("SELECT * FROM raw_aq_measurements").df()
        detailed_df, reporting_df = derive_aq_assets(raw_df)
        write_dataframe(conn, "aq_detailed_asset", detailed_df)
        write_dataframe(conn, "aq_reporting_asset", reporting_df)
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
                provider="aq_operator",
                asset_name="aq_reporting_asset",
                source_name="raw_aq_measurements",
                transform_summary="normalize timestamps and pollutant labels, aggregate by district and month",
            ),
        )
    return {
        "detailed_rows": len(detailed_df),
        "reporting_rows": len(reporting_df),
    }


if __name__ == "__main__":
    print(run_preparation())

