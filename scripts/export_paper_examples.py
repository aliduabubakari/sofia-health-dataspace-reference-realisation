from __future__ import annotations

from pathlib import Path
import sys

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from journal_demo.db import connect
from journal_demo.paths import (
    AQ_DB,
    CONSUMER_DB,
    DATASPACE_DB,
    MUNICIPALITY_DB,
    PAPER_FIGURES,
    PAPER_LOGS,
    PAPER_SCHEMAS,
    PAPER_TABLES,
    REPORT_OUT,
    REPORT_RESULT_OUT,
    SAMPLE_QUERIES,
    SQL_LOG_OUT,
    ensure_workspace,
)


SCHEMA_DIR = PAPER_SCHEMAS
ROWS_DIR = PAPER_TABLES / "example_rows"


TABLE_SPECS = [
    (MUNICIPALITY_DB, "raw_municipality_records"),
    (MUNICIPALITY_DB, "municipality_research_asset"),
    (MUNICIPALITY_DB, "municipality_reporting_asset"),
    (AQ_DB, "raw_aq_measurements"),
    (AQ_DB, "aq_detailed_asset"),
    (AQ_DB, "aq_reporting_asset"),
    (DATASPACE_DB, "assets"),
    (DATASPACE_DB, "access_requests"),
    (DATASPACE_DB, "contracts"),
    (DATASPACE_DB, "audit_log"),
    (CONSUMER_DB, "municipality_reporting_asset"),
    (CONSUMER_DB, "aq_reporting_asset"),
]


def _slug(db_path: Path, table_name: str) -> str:
    return f"{db_path.stem}__{table_name.replace('.', '_')}"


def _write_markdown_table(df: pd.DataFrame, out_path: Path) -> None:
    if df.empty:
        out_path.write_text("_No rows exported._\n")
        return

    widths = {
        col: max(len(str(col)), *(len(str(val)) for val in df[col].fillna("").astype(str).tolist()))
        for col in df.columns
    }
    header = "| " + " | ".join(f"{col:<{widths[col]}}" for col in df.columns) + " |"
    divider = "| " + " | ".join("-" * widths[col] for col in df.columns) + " |"
    rows = [
        "| " + " | ".join(f"{str(val):<{widths[col]}}" for col, val in row.items()) + " |"
        for row in df.fillna("").astype(str).to_dict(orient="records")
    ]
    out_path.write_text("\n".join([header, divider, *rows, ""]) )


def export_table(db_path: Path, table_name: str, out_name: str) -> None:
    with connect(db_path) as conn:
        df = conn.execute(f"SELECT * FROM {table_name}").df()
    out_root = PAPER_LOGS if db_path == DATASPACE_DB and table_name in {"access_requests", "contracts", "audit_log"} else PAPER_TABLES
    out_path = out_root / out_name
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_path, index=False)
    print(f"wrote {out_path}")


def export_schema_snapshot(db_path: Path, table_name: str) -> None:
    with connect(db_path) as conn:
        schema_df = conn.execute(f"DESCRIBE {table_name}").df()
    slug = _slug(db_path, table_name)
    SCHEMA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = SCHEMA_DIR / f"{slug}_schema.csv"
    md_path = SCHEMA_DIR / f"{slug}_schema.md"
    schema_df.to_csv(csv_path, index=False)
    _write_markdown_table(schema_df, md_path)
    print(f"wrote {csv_path}")
    print(f"wrote {md_path}")


def export_example_rows(db_path: Path, table_name: str, limit: int = 5) -> None:
    with connect(db_path) as conn:
        rows_df = conn.execute(f"SELECT * FROM {table_name} LIMIT {limit}").df()
    slug = _slug(db_path, table_name)
    ROWS_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = ROWS_DIR / f"{slug}_rows.csv"
    md_path = ROWS_DIR / f"{slug}_rows.md"
    rows_df.to_csv(csv_path, index=False)
    _write_markdown_table(rows_df, md_path)
    print(f"wrote {csv_path}")
    print(f"wrote {md_path}")


def export_policy_overview() -> None:
    with connect(DATASPACE_DB) as conn:
        df = conn.execute(
            """
            SELECT provider, asset_name, access_tier, allowed_purposes, policy_file, delivery_mode, query_mode
            FROM assets
            ORDER BY provider, asset_name
            """
        ).df()
    out_csv = PAPER_FIGURES / "policy_overview.csv"
    out_md = PAPER_FIGURES / "policy_overview.md"
    PAPER_FIGURES.mkdir(parents=True, exist_ok=True)
    df.to_csv(out_csv, index=False)
    _write_markdown_table(df, out_md)
    print(f"wrote {out_csv}")
    print(f"wrote {out_md}")


def export_sample_outputs() -> None:
    for path in [REPORT_OUT, SQL_LOG_OUT, REPORT_RESULT_OUT]:
        if path.exists():
            target = PAPER_LOGS / path.name
            target.write_text(path.read_text() if path.suffix != ".csv" else path.read_text())
            print(f"wrote {target}")


def export_query_files() -> None:
    if not SAMPLE_QUERIES.exists():
        return
    for query_file in SAMPLE_QUERIES.iterdir():
        if query_file.is_file():
            target = PAPER_LOGS / query_file.name
            target.write_text(query_file.read_text())
            print(f"wrote {target}")


def main() -> None:
    ensure_workspace()
    for directory in [SCHEMA_DIR, ROWS_DIR]:
        if directory.exists():
            for old_file in directory.iterdir():
                if old_file.is_file():
                    old_file.unlink()

    export_table(DATASPACE_DB, "assets", "dataspace_assets.csv")
    export_table(DATASPACE_DB, "access_requests", "dataspace_access_requests.csv")
    export_table(DATASPACE_DB, "contracts", "dataspace_contracts.csv")
    export_table(DATASPACE_DB, "audit_log", "dataspace_audit_log.csv")
    export_table(CONSUMER_DB, "municipality_reporting_asset", "consumer_municipality_reporting_asset.csv")
    export_table(CONSUMER_DB, "aq_reporting_asset", "consumer_aq_reporting_asset.csv")

    for db_path, table_name in TABLE_SPECS:
        export_schema_snapshot(db_path, table_name)
        export_example_rows(db_path, table_name, limit=5)

    export_policy_overview()
    export_sample_outputs()
    export_query_files()


if __name__ == "__main__":
    main()
