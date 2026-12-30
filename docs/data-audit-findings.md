# MetroPT-3 Initial Data Audit Findings

## Audit scope

This is the first read-only audit of the official UCI MetroPT-3 archive. The raw archive is preserved under `data/raw/` and is excluded from Git.

The repeatable audit command is:

```bash
uv run python scripts/inspect_metropt.py
```

## Observed structure

- Rows: 1,516,948
- CSV columns: 17, including the source row index, timestamp, and 15 sensor signals
- Source index column: inferred by DuckDB as `column00`; it will be renamed explicitly during processing
- Timestamp type: inferred as `TIMESTAMP`
- First timestamp: `2020-02-01 00:00:00`
- Last timestamp: `2020-09-01 03:59:50`
- Distinct timestamps: 1,516,948

## Data-quality observations

- No null values were found in the first audit.
- The eight digital signals inspected contain only `0.0` and `1.0`.
- The median timestamp interval is 10 seconds.
- 1,337,521 intervals are exactly 10 seconds.
- The minimum observed interval is 8 seconds.
- The maximum observed interval is 172,918 seconds, indicating a large gap in the telemetry.

## Processing decisions

- Preserve the downloaded archive and CSV unchanged.
- Rename the blank source index column to `source_index` in the processed table.
- Preserve the original timestamp values and document timezone assumptions rather than silently shifting them.
- Do not forward-fill or interpolate sensor values during the initial cleaning stage.
- Do not remove outliers until engineering ranges and failure-window behavior have been reviewed.
- Keep failure-event metadata in a separate table from telemetry readings.
- Treat irregular timestamp gaps as data-quality information, not as missing rows to automatically invent.

## Limitations still to investigate

- Confirm the exact engineering units and signal meanings from the supplied PDF.
- Inspect numeric ranges for analog sensors.
- Review duplicate full rows and source-index uniqueness.
- Formalize the four documented failure intervals.
- Decide whether downstream analytical views need a regularized time grid.
