from __future__ import annotations

from dataspace.catalog import list_assets


def discover_assets():
    return list_assets()


if __name__ == "__main__":
    print(discover_assets())

