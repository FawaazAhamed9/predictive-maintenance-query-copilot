# MetroPT-3 Dataset Audit Plan

## Purpose

Confirm that the approved MetroPT-3 dataset is suitable for this project before downloading or transforming it.

## Source

- Repository: UCI Machine Learning Repository
- Dataset: MetroPT-3 Dataset, ID 791
- DOI: https://doi.org/10.24432/C5VW3R
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)

## Audit checks

- Confirm the download source and license.
- Record the download URL, date, and file hash.
- Confirm the dataset contains compressor telemetry and documented failure intervals.
- Inspect file names, file size, columns, data types, and timestamp range.
- Check for missing values, duplicate rows, and unexpected timestamp behavior.
- Document the relationship between telemetry rows and failure-event records.
- Confirm that no confidential Guardian AI or cPacket data is involved.

## Out of scope

- No AWS resources.
- No model training.
- No SQL generation implementation.
- No claims about model performance.

## Completion condition

The audit is complete when the source, license, schema, failure information, data-quality findings, and limitations are documented and reviewed before the dataset is used by the application.
