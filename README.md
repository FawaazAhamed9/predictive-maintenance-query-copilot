# Predictive Maintenance Query Copilot

Cost-efficient natural-language-to-SQL over industrial telemetry.

## Project goal

Build a safe, reproducible copilot that allows an engineer to ask questions about compressor telemetry in plain English. The system will generate read-only SQL, validate it, execute it, and return the result.

The project will compare small language models with and without schema context and LoRA adaptation against a frontier-model baseline.

## Dataset

The project will use the public MetroPT-3 Dataset from the UCI Machine Learning Repository:

- Source: https://archive.ics.uci.edu/dataset/791/metropt%2B3%2Bdataset
- DOI: https://doi.org/10.24432/C5VW3R
- License: Creative Commons Attribution 4.0 International (CC BY 4.0)

The dataset will not be downloaded until the dataset-audit phase is approved.

## Development approach

We will develop locally first, using small steps and tested changes. AWS resources will only be created after explicit approval.

For each major step:

1. Agree on the scope.
2. Create a feature branch.
3. Implement the change.
4. Run tests.
5. Review the result.
6. Merge the branch into `main`.

## Current status

Phase 0: project direction agreed.

Next: complete the local development workflow, then audit the dataset before writing application code.

## Constraints

- Do not hardcode credentials.
- Do not create AWS resources without approval.
- Do not execute unsafe or write-enabled SQL.
- Do not claim model parity without benchmark evidence.
