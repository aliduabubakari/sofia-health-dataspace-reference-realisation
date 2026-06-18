from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from consumer.discover_assets import discover_assets
from consumer.materialize_workspace import materialize
from consumer.reporting import render_report
from consumer.request_access import request_and_contract
from dataspace.init_registry import init_registry
from journal_demo.db import reset_database
from journal_demo.paths import AQ_DB, CONSUMER_DB, DATASPACE_DB, MUNICIPALITY_DB, ensure_workspace
from providers.aq_operator.bootstrap_sample import bootstrap as bootstrap_aq
from providers.aq_operator.publish_assets import publish_assets as publish_aq
from providers.aq_operator.run_preparation import run_preparation as prepare_aq
from providers.municipality.bootstrap_sample import bootstrap as bootstrap_municipality
from providers.municipality.publish_assets import publish_assets as publish_municipality
from providers.municipality.run_preparation import run_preparation as prepare_municipality
from scripts.export_paper_examples import main as export_paper_examples


def main() -> None:
    ensure_workspace()
    for db_path in [MUNICIPALITY_DB, AQ_DB, DATASPACE_DB, CONSUMER_DB]:
        reset_database(db_path)

    init_registry()
    bootstrap_municipality()
    bootstrap_aq()
    prepare_municipality()
    prepare_aq()
    publish_municipality()
    publish_aq()

    print("Published assets:")
    print(discover_assets().to_string(index=False))

    municipality_access = request_and_contract(
        consumer_id="consumer_reporting_demo",
        consumer_role="reporting_consumer",
        asset_name="municipality_reporting_asset",
        purpose="operational_reporting",
    )
    aq_access = request_and_contract(
        consumer_id="consumer_reporting_demo",
        consumer_role="reporting_consumer",
        asset_name="aq_reporting_asset",
        purpose="operational_reporting",
    )

    materialize(municipality_access["contract"]["contract_id"], "municipality_reporting_asset")
    materialize(aq_access["contract"]["contract_id"], "aq_reporting_asset")

    result = render_report("Generate a district-level PM2.5 reporting summary for February 2025")
    export_paper_examples()
    print("\nReport generated:")
    print(result)


if __name__ == "__main__":
    main()
