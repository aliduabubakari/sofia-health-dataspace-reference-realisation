from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CONFIG = ROOT / "config"
POLICIES = CONFIG / "policies"
CONSUMERS = CONFIG / "consumers"
DATA = ROOT / "data"
DATABASES = ROOT / "databases"
INPUTS = DATA / "inputs"
EXPECTED_OUTPUTS = DATA / "expected_outputs"
SAMPLE_QUERIES = DATA / "sample_queries"
SAMPLE_OUTPUTS = DATA / "sample_outputs"
PAPER_EXPORTS = DATA / "paper_exports"
PAPER_TABLES = PAPER_EXPORTS / "tables"
PAPER_FIGURES = PAPER_EXPORTS / "figures"
PAPER_LOGS = PAPER_EXPORTS / "logs"
PAPER_SCHEMAS = PAPER_EXPORTS / "schemas"

MUNICIPALITY_DB = DATABASES / "municipality_provider.duckdb"
AQ_DB = DATABASES / "aq_provider.duckdb"
DATASPACE_DB = DATABASES / "dataspace_registry.duckdb"
CONSUMER_DB = DATABASES / "consumer_workspace.duckdb"

MUNICIPALITY_RAW = DATA / "raw" / "municipality" / "municipality_raw_sample.csv"
AQ_RAW = DATA / "raw" / "air_quality" / "aq_raw_sample.csv"
REPORT_OUT = SAMPLE_OUTPUTS / "consumer_report.md"
SQL_LOG_OUT = SAMPLE_OUTPUTS / "consumer_sql_log.sql"
REPORT_RESULT_OUT = SAMPLE_OUTPUTS / "report_result_preview.csv"


def ensure_workspace() -> None:
    for path in [
        DATABASES,
        DATA / "raw" / "municipality",
        DATA / "raw" / "air_quality",
        INPUTS / "aq",
        INPUTS / "municipality",
        EXPECTED_OUTPUTS,
        SAMPLE_QUERIES,
        SAMPLE_OUTPUTS,
        PAPER_TABLES,
        PAPER_FIGURES,
        PAPER_LOGS,
        PAPER_SCHEMAS,
    ]:
        path.mkdir(parents=True, exist_ok=True)
