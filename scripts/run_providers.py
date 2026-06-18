from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from providers.aq_operator.bootstrap_sample import bootstrap as bootstrap_aq
from providers.aq_operator.run_preparation import run_preparation as prepare_aq
from providers.municipality.bootstrap_sample import bootstrap as bootstrap_municipality
from providers.municipality.run_preparation import run_preparation as prepare_municipality


def main() -> None:
    municipality_df = bootstrap_municipality()
    aq_df = bootstrap_aq()
    municipality_stats = prepare_municipality()
    aq_stats = prepare_aq()

    print("Provider preparation complete.")
    print(f"Municipality raw rows: {len(municipality_df)}")
    print(f"AQ raw rows: {len(aq_df)}")
    print(f"Municipality assets: {municipality_stats}")
    print(f"AQ assets: {aq_stats}")


if __name__ == "__main__":
    main()
