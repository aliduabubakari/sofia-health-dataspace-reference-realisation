from __future__ import annotations

import pandas as pd

from consumer.sql_agent import execute_sql, generate_sql
from journal_demo.paths import REPORT_OUT, REPORT_RESULT_OUT, SQL_LOG_OUT


def render_report(question: str) -> dict:
    sql = generate_sql(question)
    df = execute_sql(sql)

    lines = [
        "# Consumer Reporting Demo",
        "",
        f"Question: {question}",
        "",
        "## Generated SQL",
        "```sql",
        sql.strip(),
        "```",
        "",
        "## Result Summary",
    ]
    for row in df.itertuples(index=False):
        lines.append(
            f"- {row.district} ({row.reporting_month}): child_count={row.child_count}, avg_pollutant={row.avg_pollutant}"
        )

    REPORT_OUT.write_text("\n".join(lines))
    SQL_LOG_OUT.write_text(sql.strip() + "\n")
    df.to_csv(REPORT_RESULT_OUT, index=False)
    return {
        "sql": sql,
        "result_rows": len(df),
        "report_path": str(REPORT_OUT),
        "result_preview_path": str(REPORT_RESULT_OUT),
    }
