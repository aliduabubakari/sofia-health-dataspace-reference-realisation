from __future__ import annotations

from pathlib import Path

import duckdb
import pandas as pd

from journal_demo.paths import AQ_RAW, ensure_workspace


DEFAULT_SOURCE_DB = Path("/Users/abubakarialidu/sofia-health-dataspace/data/database/airsofia_paper_year.duckdb")
DEFAULT_DISTRICTS = ["Младост", "Люлин", "Панчарево", "Красно село"]


def import_old_aq_sample(
    source_db: Path = DEFAULT_SOURCE_DB,
    start_date: str = "2025-02-01",
    end_date: str = "2025-02-03",
    max_sensors_per_district: int = 2,
    output_csv: Path = AQ_RAW,
) -> pd.DataFrame:
    ensure_workspace()
    con = duckdb.connect(str(source_db), read_only=True)
    districts_sql = ", ".join([f"'{d}'" for d in DEFAULT_DISTRICTS])
    query = f"""
    WITH chosen_sensors AS (
      SELECT district, sensor_id
      FROM (
        SELECT
          district,
          sensor_id,
          ROW_NUMBER() OVER (PARTITION BY district ORDER BY sensor_id) AS rn
        FROM aq_sensors
        WHERE district IN ({districts_sql})
      )
      WHERE rn <= {max_sensors_per_district}
    )
    SELECT
      CAST(r.sensor_id AS VARCHAR) AS provider_station_id,
      s.district,
      r.timestamp,
      r.parameter AS pollutant,
      r.value,
      r.source
    FROM raw_aq_measurements r
    JOIN chosen_sensors cs ON cs.sensor_id = r.sensor_id
    JOIN aq_sensors s ON s.sensor_id = r.sensor_id
    WHERE CAST(r.timestamp AS DATE) BETWEEN DATE '{start_date}' AND DATE '{end_date}'
      AND r.parameter IN ('P1', 'P2', 'PM10', 'PM2.5', 'PM25')
    ORDER BY s.district, r.sensor_id, r.timestamp
    """
    df = con.execute(query).df()
    con.close()
    output_csv.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    return df


if __name__ == "__main__":
    df = import_old_aq_sample()
    print(f"Imported {len(df):,} AQ rows into {AQ_RAW}")

