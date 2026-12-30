"""Run a first-pass, read-only audit of the raw MetroPT-3 CSV."""

from pathlib import Path

import duckdb

PROJECT_ROOT = Path(__file__).resolve().parents[1]
CSV_PATH = PROJECT_ROOT / "data" / "raw" / "extracted" / "MetroPT3(AirCompressor).csv"


def quoted_path(path: Path) -> str:
    return str(path).replace("'", "''")


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"Raw CSV not found: {CSV_PATH}")

    connection = duckdb.connect()
    connection.execute(
        f"""
        CREATE OR REPLACE TEMP VIEW telemetry_raw AS
        SELECT *
        FROM read_csv_auto('{quoted_path(CSV_PATH)}', header = true, sample_size = -1)
        """
    )

    print("=== Schema ===")
    for row in connection.execute("DESCRIBE telemetry_raw").fetchall():
        print(f"{row[0]}: {row[1]}")

    summary = connection.execute(
        """
        SELECT
            COUNT(*) AS row_count,
            MIN(timestamp) AS first_timestamp,
            MAX(timestamp) AS last_timestamp,
            COUNT(DISTINCT timestamp) AS distinct_timestamps
        FROM telemetry_raw
        """
    ).fetchone()
    print("\n=== Overall summary ===")
    print(f"Rows: {summary[0]}")
    print(f"First timestamp: {summary[1]}")
    print(f"Last timestamp: {summary[2]}")
    print(f"Distinct timestamps: {summary[3]}")

    columns = [row[0] for row in connection.execute("DESCRIBE telemetry_raw").fetchall()]
    print("\n=== Null counts ===")
    null_count_sql = ", ".join(
        f'COUNT(*) - COUNT("{column.replace(chr(34), chr(34) * 2)}")'
        for column in columns
    )
    null_counts = connection.execute(f"SELECT {null_count_sql} FROM telemetry_raw").fetchone()
    for column, null_count in zip(columns, null_counts):
        print(f"{column}: {null_count}")

    print("\n=== Distinct values for likely digital signals ===")
    digital_columns = [
        "COMP",
        "DV_eletric",
        "Towers",
        "MPG",
        "LPS",
        "Pressure_switch",
        "Oil_level",
        "Caudal_impulses",
    ]
    digital_identifiers = ", ".join(f'"{column}"' for column in digital_columns)
    digital_rows = connection.execute(
        f"SELECT DISTINCT {digital_identifiers} FROM telemetry_raw"
    ).fetchall()
    for index, column in enumerate(digital_columns):
        values = sorted({row[index] for row in digital_rows})
        print(f"{column}: {values}")

    interval_summary = connection.execute(
        """
        WITH intervals AS (
            SELECT
                date_diff(
                    'second',
                    LAG(timestamp) OVER (ORDER BY timestamp),
                    timestamp
                ) AS interval_seconds
            FROM telemetry_raw
        )
        SELECT
            COUNT(*) FILTER (WHERE interval_seconds IS NOT NULL),
            MIN(interval_seconds),
            MAX(interval_seconds),
            MEDIAN(interval_seconds),
            COUNT(*) FILTER (WHERE interval_seconds = 10)
        FROM intervals
        """
    ).fetchone()
    print("\n=== Timestamp intervals in seconds ===")
    print(f"Intervals checked: {interval_summary[0]}")
    print(f"Minimum: {interval_summary[1]}")
    print(f"Maximum: {interval_summary[2]}")
    print(f"Median: {interval_summary[3]}")
    print(f"Exactly 10 seconds: {interval_summary[4]}")


if __name__ == "__main__":
    main()
