from __future__ import annotations

from functools import lru_cache

import yaml

from journal_demo.paths import CONSUMERS


@lru_cache(maxsize=1)
def load_consumer_profiles() -> dict[str, dict]:
    profiles: dict[str, dict] = {}
    for consumer_path in sorted(CONSUMERS.glob("*.yaml")):
        payload = yaml.safe_load(consumer_path.read_text()) or {}
        consumer_id = payload.get("consumer_id")
        if consumer_id:
            profiles[consumer_id] = {
                "profile_file": consumer_path.name,
                **payload,
            }
    return profiles


def get_consumer_profile(consumer_id: str) -> dict | None:
    return load_consumer_profiles().get(consumer_id)


def get_consumer_allowed_purposes(profile: dict) -> list[str]:
    purposes = profile.get("allowed_purposes")
    if purposes:
        return list(purposes)
    if "allowed_purpose" in profile:
        return [profile["allowed_purpose"]]
    return []
