from __future__ import annotations

import hashlib
import pandas as pd


def hash_identifier(value: str, salt: str = "journal-demo") -> str:
    return hashlib.sha256(f"{salt}:{value}".encode("utf-8")).hexdigest()


def generalize_age_band(age_years: int) -> str:
    if age_years <= 2:
        return "2-3"
    if age_years <= 4:
        return "4-5"
    if age_years <= 6:
        return "5-6"
    return "7+"


def derive_privacy_ready_municipality(df: pd.DataFrame) -> pd.DataFrame:
    out = df.copy()
    out["child_hash"] = out["child_id"].astype(str).map(hash_identifier)
    out["age_band"] = out["age_years"].astype(int).map(generalize_age_band)
    out = out.drop(columns=["child_id", "full_address"])
    return out

