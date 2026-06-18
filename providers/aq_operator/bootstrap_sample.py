from __future__ import annotations

from pathlib import Path

import pandas as pd

from journal_demo.db import connect, write_dataframe
from journal_demo.paths import AQ_DB, AQ_RAW, ensure_workspace


def build_sample_aq_raw() -> pd.DataFrame:
    rows = [
        ("s101", "mladost", "2025-01-05 08:00:00", "PM2.5", 18.2, "regulatory"),
        ("s101", "mladost", "2025-01-15 08:00:00", "PM2.5", 21.3, "regulatory"),
        ("s102", "lyulin", "2025-01-05 09:00:00", "PM2.5", 25.0, "citizen"),
        ("s102", "lyulin", "2025-01-15 09:00:00", "PM2.5", 24.1, "citizen"),
        ("s103", "pancharevo", "2025-01-05 10:00:00", "PM2.5", 12.7, "regulatory"),
        ("s103", "pancharevo", "2025-01-15 10:00:00", "PM2.5", 15.4, "regulatory"),
        ("s104", "krasno selo", "2025-01-05 11:00:00", "PM2.5", 19.9, "citizen"),
        ("s104", "krasno selo", "2025-01-15 11:00:00", "PM2.5", 22.8, "citizen"),
        ("s101", "mladost", "2025-01-05 08:00:00", "PM10", 31.1, "regulatory"),
        ("s102", "lyulin", "2025-01-05 09:00:00", "PM10", 39.0, "citizen"),
        ("s103", "pancharevo", "2025-01-05 10:00:00", "PM10", 24.2, "regulatory"),
        ("s104", "krasno selo", "2025-01-05 11:00:00", "PM10", 35.2, "citizen"),
    ]
    return pd.DataFrame(
        rows,
        columns=["provider_station_id", "district", "timestamp", "pollutant", "value", "source"],
    )


def bootstrap() -> pd.DataFrame:
    ensure_workspace()
    if Path(AQ_RAW).exists():
        df = pd.read_csv(AQ_RAW)
    else:
        df = build_sample_aq_raw()
        df.to_csv(AQ_RAW, index=False)
    with connect(AQ_DB) as conn:
        write_dataframe(conn, "raw_aq_measurements", df)
    return df


if __name__ == "__main__":
    bootstrap()
