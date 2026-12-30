# MetroPT-3 Data-Quality Findings

## Scope

This report records read-only checks against the raw MetroPT-3 CSV. It does not modify, clean, resample, or impute the raw data.

Run the checks with:

```bash
uv run python scripts/analyze_data_quality.py
```

## Source-index findings

- Rows: 1,516,948
- Distinct source indices: 1,516,948
- Minimum source index: 0
- Maximum source index: 15,169,470

The source index is unique, but its range is much larger than the row count. It will be preserved as an opaque source identifier and will not be treated as a row-number or time index.

## Sensor findings

- No null values were found in the audited columns.
- The eight inspected digital signals have only `0.0` and `1.0` values.
- No non-binary digital rows were found.
- Analog signals have different observed ranges and must retain their documented units.
- `TP2` and `DV_pressure` include values close to zero and slightly below zero; these should not be removed without confirming the sensor semantics and expected operating range.

## Processing implications

- Do not delete values solely because they look unusual.
- Do not normalize all sensors in the base telemetry table.
- Preserve the original engineering units and raw values.
- Rename the source index explicitly to `source_index` in the processed table.
- Keep data-quality flags separate from the original measurements where possible.
- Use the documented failure intervals and engineering descriptions before defining valid-value rules.

## Next checks

- Review the supplied sensor descriptions and units.
- Create failure-event records from the documented failure intervals.
- Produce visualizations of sensor distributions and failure windows.
- Decide whether any derived analytical view needs a regular time grid.
