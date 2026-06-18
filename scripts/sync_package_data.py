from __future__ import annotations

import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from journal_demo.db import connect
from journal_demo.paths import (
    AQ_DB,
    AQ_RAW,
    EXPECTED_OUTPUTS,
    INPUTS,
    MUNICIPALITY_DB,
    MUNICIPALITY_RAW,
    ensure_workspace,
)


def export_table(db_path, table_name: str, out_path) -> None:
    with connect(db_path) as conn:
        df = conn.execute(f"SELECT * FROM {table_name}").df()
    df.to_csv(out_path, index=False)
    print(f"wrote {out_path}")


def main() -> None:
    ensure_workspace()

    aq_inputs = INPUTS / "aq"
    municipality_inputs = INPUTS / "municipality"
    aq_inputs.mkdir(parents=True, exist_ok=True)
    municipality_inputs.mkdir(parents=True, exist_ok=True)
    EXPECTED_OUTPUTS.mkdir(parents=True, exist_ok=True)

    shutil.copy2(AQ_RAW, aq_inputs / "aq_observations_feb2025_subset.csv")
    shutil.copy2(MUNICIPALITY_RAW, municipality_inputs / "kindergarten_enrolment_synthetic_sample.csv")
    print(f"copied {AQ_RAW}")
    print(f"copied {MUNICIPALITY_RAW}")

    export_table(AQ_DB, "aq_detailed_asset", EXPECTED_OUTPUTS / "aq_detailed_asset_feb2025.csv")
    export_table(AQ_DB, "aq_reporting_asset", EXPECTED_OUTPUTS / "aq_reporting_asset_feb2025.csv")
    export_table(
        MUNICIPALITY_DB,
        "municipality_research_asset",
        EXPECTED_OUTPUTS / "kindergarten_research_asset_synthetic.csv",
    )
    export_table(
        MUNICIPALITY_DB,
        "municipality_reporting_asset",
        EXPECTED_OUTPUTS / "kindergarten_reporting_asset_synthetic.csv",
    )


if __name__ == "__main__":
    main()
