from __future__ import annotations

import pandas as pd

from semtx.normalize import normalize_air_quality, normalize_municipality
from semtx.privacy import derive_privacy_ready_municipality


def derive_municipality_assets(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    normalized = normalize_municipality(raw_df)
    privacy_ready = derive_privacy_ready_municipality(normalized)

    research_asset = privacy_ready[
        ["child_hash", "district", "age_band", "kindergarten", "enrollment_month", "special_program"]
    ].copy()

    reporting_asset = (
        privacy_ready.groupby(["district", "age_band", "enrollment_month"], as_index=False)
        .size()
        .rename(columns={"size": "child_count"})
    )

    return research_asset, reporting_asset


def derive_aq_assets(raw_df: pd.DataFrame) -> tuple[pd.DataFrame, pd.DataFrame]:
    normalized = normalize_air_quality(raw_df)

    detailed_asset = normalized[
        ["provider_station_id", "district", "timestamp", "reporting_month", "pollutant", "value", "source"]
    ].copy()

    reporting_asset = (
        normalized.groupby(["district", "reporting_month", "pollutant"], as_index=False)
        .agg(
            avg_value=("value", "mean"),
            max_value=("value", "max"),
            min_value=("value", "min"),
            observations=("value", "count"),
            source_count=("source", "nunique"),
        )
    )
    reporting_asset["avg_value"] = reporting_asset["avg_value"].round(2)
    reporting_asset["max_value"] = reporting_asset["max_value"].round(2)
    reporting_asset["min_value"] = reporting_asset["min_value"].round(2)
    return detailed_asset, reporting_asset

