# Reproducibility Guide

This repository reproduces the **reference realisation** described in the
paper. It is designed to be inspectable and rerunnable, not to hide the
main architectural steps inside one opaque script.

## Reproduced claims

This package reproduces the following claims from the paper:

1. providers derive policy-differentiated assets locally;
2. dataspace interaction is mediated through Catalog publication,
   negotiation, Agreement, and access orchestration;
3. the consumer receives approved reporting assets rather than raw
   provider tables;
4. reporting is performed through a constrained SQL assistant over the
   consumer workspace only;
5. the workflow leaves inspectable audit artefacts.

## Data boundary

- `data/raw/air_quality/aq_raw_sample.csv`
  contains the safe February 2025 AQ subset used in the paper demo.
- `data/raw/municipality/municipality_raw_sample.csv`
  contains a schema-realistic synthetic municipality input sample.

The workspace does **not** release real municipality administrative
records.

## Workflow steps

### 1. Reset stores

```bash
python scripts/reset_demo.py
```

### 2. Prepare provider-side assets

```bash
python scripts/run_providers.py
```

This step bootstraps the public-safe inputs and creates provider-side
prepared assets in the separate municipality and AQ databases.

### 3. Publish assets and negotiate access

```bash
python scripts/run_dataspace_flow.py
```

This step initializes the dataspace registry, publishes Catalog entries,
evaluates policy conditions, and issues Agreements for the reporting
consumer.

### 4. Run the consumer reporting workflow

```bash
python scripts/run_reporting_workflow.py
```

This step materializes approved assets into the consumer workspace,
executes the constrained SQL assistant, and writes the report and SQL log.

### 5. Export paper-facing artefacts

```bash
python scripts/export_paper_examples.py
```

### 6. Full one-command reproduction

```bash
python scripts/demo_end_to_end.py
```

## Main output locations

- `data/expected_outputs/`
  Stable CSV copies of the prepared assets.
- `data/sample_queries/`
  Natural-language reporting requests and validated SQL examples.
- `data/sample_outputs/`
  Report output and SQL execution log.
- `data/paper_exports/`
  Tables, schemas, figures, and logs exported for manuscript support.

## Scope note

The dataspace logic here is a **simulation of the architectural pattern**
described in the paper. It uses Dataspace Protocol terminology and
workflow concepts such as Catalog, Offer, Agreement, and materialized
access, but it does not claim to implement the full Eclipse Dataspace
Components runtime.
