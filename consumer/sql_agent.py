from __future__ import annotations

import re

from journal_demo.db import connect
from journal_demo.paths import CONSUMER_DB


def describe_consumer_tables() -> dict[str, list[str]]:
    with connect(CONSUMER_DB) as conn:
        tables = [
            row[0]
            for row in conn.execute(
                """
                SELECT table_name
                FROM information_schema.tables
                WHERE table_schema = 'main'
                ORDER BY table_name
                """
            ).fetchall()
        ]
        return {
            table_name: [
                row[0]
                for row in conn.execute(
                    """
                    SELECT column_name
                    FROM information_schema.columns
                    WHERE table_name = ?
                    ORDER BY ordinal_position
                    """,
                    [table_name],
                ).fetchall()
            ]
            for table_name in tables
        }


def generate_sql(question: str) -> str:
    available_tables = describe_consumer_tables()
    required_tables = {"municipality_reporting_asset", "aq_reporting_asset"}
    missing = required_tables.difference(available_tables)
    if missing:
        raise ValueError(f"Required approved assets are not materialized in the consumer workspace: {sorted(missing)}")

    text = question.lower()
    pollutant = "PM25" if ("pm25" in text or "pm2.5" in text) else "PM10"
    return f"""
    SELECT
      m.district,
      m.enrollment_month AS reporting_month,
      SUM(m.child_count) AS child_count,
      ROUND(AVG(a.avg_value), 2) AS avg_pollutant
    FROM municipality_reporting_asset m
    JOIN aq_reporting_asset a
      ON a.district = m.district
     AND a.reporting_month = m.enrollment_month
    WHERE a.pollutant = '{pollutant}'
    GROUP BY 1, 2
    ORDER BY avg_pollutant DESC, child_count DESC
    """


def validate_sql(sql: str, allowed_tables: set[str] | None = None) -> None:
    allowed_tables = allowed_tables or {"municipality_reporting_asset", "aq_reporting_asset"}
    referenced_tables = {
        match.lower()
        for match in re.findall(r"(?:from|join)\s+([a-zA-Z_][a-zA-Z0-9_]*)", sql, flags=re.IGNORECASE)
    }
    if not referenced_tables.issubset({table.lower() for table in allowed_tables}):
        raise PermissionError(
            f"SQL references tables outside the approved consumer workspace: {sorted(referenced_tables)}"
        )


def execute_sql(sql: str):
    validate_sql(sql)
    with connect(CONSUMER_DB) as conn:
        return conn.execute(sql).df()
