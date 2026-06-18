from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from journal_demo.db import reset_database
from journal_demo.paths import AQ_DB, CONSUMER_DB, DATASPACE_DB, MUNICIPALITY_DB


def main() -> None:
    for db_path in [MUNICIPALITY_DB, AQ_DB, DATASPACE_DB, CONSUMER_DB]:
        reset_database(db_path)
        print(f"reset {db_path}")


if __name__ == "__main__":
    main()
