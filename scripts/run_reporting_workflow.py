from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from consumer.materialize_workspace import materialize
from consumer.reporting import render_report
from consumer.request_access import request_and_contract


def main() -> None:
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
    print(result)


if __name__ == "__main__":
    main()
