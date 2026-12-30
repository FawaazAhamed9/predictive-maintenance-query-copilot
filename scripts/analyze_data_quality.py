"""Run read-only data-quality checks on the raw MetroPT-3 CSV."""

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

    print("=== Source-index uniqueness ===")
    index_summary = connection.execute(
        """
        SELECT
            COUNT(*) AS row_count,
            COUNT(DISTINCT column00) AS distinct_source_indices,
            MIN(column00) AS minimum_source_index,
            MAX(column00) AS maximum_source_index
        FROM telemetry_raw
        """
    ).fetchone()
    print(f"Rows: {index_summary[0]}")
    print(f"Distinct source indices: {index_summary[1]}")
    print(f"Minimum source index: {index_summary[2]}")
    print(f"Maximum source index: {index_summary[3]}")

    print("\n=== Observed numeric ranges and distribution summaries ===")
    summary = connection.execute("SUMMARIZE telemetry_raw").fetchall()
    for row in summary:
        (
            column,
            _column_type,
            minimum,
            maximum,
            _approx_unique,
            mean,
            _std,
            q25,
            q50,
            q75,
            _count,
            null_percentage,
        ) = row
        print(
            f"{column}: min={minimum}, max={maximum}, mean={mean}, "
            f"median={q50}, q25={q25}, q75={q75}, null%={null_percentage}"
        )

    print("\n=== Non-binary values in digital signals ===")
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
    for column in digital_columns:
        invalid_count = connection.execute(
            f'SELECT COUNT(*) FROM telemetry_raw WHERE "{column}" NOT IN (0.0, 1.0)'
        ).fetchone()[0]
        print(f"{column}: {invalid_count} non-binary rows")


if __name__ == "__main__":
    main()
