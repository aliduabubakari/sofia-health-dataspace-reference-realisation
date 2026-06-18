# Sofia Health Dataspace Reference Realisation

This workspace is the **paper-first reproducibility package** for the
Sofia case study in the manuscript
*Compliance-Aware Semantic Data Preparation for LLM-Powered Urban Health
Reporting: A DataPACT Dataspace Approach*.

It is intended to make the paper's architecture concrete and rerunnable:
provider-side preparation, dataspace-governed asset publication and
agreement, consumer-workspace materialization, and constrained
LLM-assisted reporting over approved assets only.

It is organized around the paper's architectural claims:

1. providers maintain separate local stores;
2. SemT-inspired preparation derives governed asset variants;
3. a dataspace simulation publishes Catalog entries and Offer-like policy summaries;
4. access requests lead to Agreements when policy conditions are satisfied;
5. approved assets are materialized into a consumer workspace;
6. a constrained SQL assistant produces reports over approved assets only;
7. logs, exported tables, and sample outputs make the workflow auditable.

## What this repository demonstrates

The reference realisation demonstrates one end-to-end governed reporting
path:

- a municipality provider derives research and reporting assets from a
  schema-realistic synthetic kindergarten input sample;
- an AQ provider derives detailed and reporting assets from the February
  2025 AQ subset used in the paper;
- a dataspace simulation publishes Catalog entries and Offer-like policy
  summaries;
- a reporting consumer requests access for an operational reporting
  purpose;
- approved assets are materialized into the consumer workspace;
- a constrained SQL assistant produces a report and execution log.

## Repository layout

```text
config/            policies, consumer profiles, and raw-schema descriptions
consumer/          discovery, access requests, workspace materialization, SQL reporting
data/              inputs, expected outputs, sample queries, sample outputs, paper exports
databases/         provider stores, dataspace registry, consumer workspace
dataspace/         catalog publication, negotiation, agreements, access orchestration
docs/              reproducibility notes for policy, simulation, SQL, and audit logic
journal_demo/      shared paths and DuckDB helpers
providers/         municipality and AQ provider preparation/publication logic
scripts/           paper-aligned workflow entry points
semtx/             SemT-inspired preparation and derivation utilities
```

## Quick start

```bash
cd /Users/abubakarialidu/sofia-health-dataspace-journal-demo
python -m venv .venv
source .venv/bin/activate
pip install -e .
python scripts/demo_end_to_end.py
```

After the run completes, inspect:

- `data/sample_outputs/` for the report and SQL log;
- `data/expected_outputs/` for stable CSV snapshots of prepared assets;
- `data/paper_exports/` for manuscript-facing tables, schemas, and logs.

## Workflow entry points

```bash
python scripts/reset_demo.py
python scripts/run_providers.py
python scripts/run_dataspace_flow.py
python scripts/run_reporting_workflow.py
python scripts/demo_end_to_end.py
python scripts/export_paper_examples.py
python scripts/sync_package_data.py
```

## Reproducibility sequence

For a stepwise run that mirrors the paper:

```bash
python scripts/reset_demo.py
python scripts/run_providers.py
python scripts/run_dataspace_flow.py
python scripts/run_reporting_workflow.py
python scripts/export_paper_examples.py
python scripts/sync_package_data.py
```

## Key data locations

- `data/inputs/`
  Public-safe input snapshots used by the package.
- `data/expected_outputs/`
  Stable CSV exports of the prepared provider assets.
- `data/sample_queries/`
  Natural-language reporting requests and validated SQL examples.
- `data/sample_outputs/`
  The generated markdown report, SQL log, and result preview.
- `data/paper_exports/`
  Tables, schemas, figures, and logs used to support the paper.

## What is included

- a manuscript-aligned February 2025 AQ raw subset;
- a schema-realistic synthetic municipality input sample;
- provider-side derived reporting and research assets;
- policy files used by the dataspace simulation;
- access requests, Agreements, audit logs, and workspace materialization events;
- stable natural-language reporting requests and their validated SQL counterparts;
- report output and paper-export tables.

## What is intentionally excluded

- legacy comparison imports from older workspaces;
- real municipality administrative records;
- claims of a full Eclipse Dataspace Components deployment;
- unrestricted SQL or direct access to provider-side raw data from the consumer layer.

## SemT and SemT-X note

The cited publication is the SemT paper. This workspace therefore
implements **SemT-inspired preparation functions** that reflect the
paper's preparation logic without claiming to reproduce a separately
published SemT-X product artifact.

## Scope note

This is a **reference realisation**, not a full Eclipse Dataspace
Components deployment. It uses dataspace concepts such as Catalog,
Offer, Agreement, and approved-asset materialization to make the paper's
design pattern reproducible and inspectable.

For the full paper-oriented execution narrative, see
[REPRODUCIBILITY.md](/Users/abubakarialidu/sofia-health-dataspace-journal-demo/REPRODUCIBILITY.md).
