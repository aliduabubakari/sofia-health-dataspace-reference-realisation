from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from consumer.discover_assets import discover_assets
from consumer.request_access import request_and_contract
from dataspace.init_registry import init_registry
from providers.aq_operator.publish_assets import publish_assets as publish_aq
from providers.municipality.publish_assets import publish_assets as publish_municipality


def main() -> None:
    init_registry()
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

    print("\nAgreement results:")
    print(municipality_access)
    print(aq_access)


if __name__ == "__main__":
    main()
