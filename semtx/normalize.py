from __future__ import annotations

import pandas as pd


DISTRICT_MAP = {
    "mladost": "Mladost",
    "младост": "Mladost",
    "lyulin": "Lyulin",
    "люлин": "Lyulin",
    "pancharevo": "Pancharevo",
    "панчарево": "Pancharevo",
    "krasno selo": "Krasno Selo",
    "красно село": "Krasno Selo",
}


def normalize_district(value: str) -> str:
    if value is None:
        return "Unknown"
    key = str(value).strip().lower()
    return DISTRICT_MAP.get(key, str(value).strip().title())


def normalize_municipality(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["district"] = out["district"].map(normalize_district)
    out["kindergarten"] = out["kindergarten"].astype(str).str.strip()
    out["enrollment_month"] = pd.to_datetime(out["enrollment_month"]).dt.to_period("M").astype(str)
    return out


def normalize_air_quality(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["district"] = out["district"].map(normalize_district)
    out["timestamp"] = pd.to_datetime(out["timestamp"])
    out["reporting_month"] = out["timestamp"].dt.to_period("M").astype(str)
    out["pollutant"] = out["pollutant"].str.upper().str.replace(".", "", regex=False)
    out["pollutant"] = out["pollutant"].replace({"P1": "PM10", "P2": "PM25", "PM2 5": "PM25"})
    out["provider_station_id"] = out["provider_station_id"].astype(str)
    return out
