from __future__ import annotations

import pandas as pd

from journal_demo.db import connect, write_dataframe
from journal_demo.paths import MUNICIPALITY_DB, MUNICIPALITY_RAW, ensure_workspace


def build_sample_municipality_raw() -> pd.DataFrame:
    rows = [
        ("c001", 4, "mladost", "Mladost 2, bl. 101", "KG Mladost North", "2025-02-01", False),
        ("c002", 4, "mladost", "Mladost 3, bl. 202", "KG Mladost North", "2025-02-01", False),
        ("c003", 5, "lyulin", "Lyulin 5, bl. 12", "KG Lyulin West", "2025-02-01", True),
        ("c004", 5, "lyulin", "Lyulin 3, bl. 88", "KG Lyulin West", "2025-02-01", False),
        ("c005", 2, "pancharevo", "Pancharevo center 7", "KG Pancharevo", "2025-02-01", False),
        ("c006", 6, "pancharevo", "Pancharevo center 9", "KG Pancharevo", "2025-02-01", True),
        ("c007", 4, "krasno selo", "Krasno selo 17", "KG Krasno Selo", "2025-02-01", False),
        ("c008", 4, "krasno selo", "Krasno selo 19", "KG Krasno Selo", "2025-02-01", False),
    ]
    return pd.DataFrame(
        rows,
        columns=[
            "child_id",
            "age_years",
            "district",
            "full_address",
            "kindergarten",
            "enrollment_month",
            "special_program",
        ],
    )


def bootstrap() -> pd.DataFrame:
    ensure_workspace()
    df = build_sample_municipality_raw()
    df.to_csv(MUNICIPALITY_RAW, index=False)
    with connect(MUNICIPALITY_DB) as conn:
        write_dataframe(conn, "raw_municipality_records", df)
    return df


if __name__ == "__main__":
    bootstrap()
