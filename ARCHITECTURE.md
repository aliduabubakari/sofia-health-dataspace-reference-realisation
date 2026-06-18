# Architecture Notes

## Purpose

This reference realisation mirrors the architecture argued in the paper
without claiming to be a complete production dataspace deployment.

## Boundary-preserving storage model

The workspace uses four DuckDB databases:

- `municipality_provider.duckdb`
- `aq_provider.duckdb`
- `dataspace_registry.duckdb`
- `consumer_workspace.duckdb`

This split makes the paper's main boundary visible in code:
the dataspace is a governance and exchange layer, not a shared storage
system, and the consumer only sees approved assets after agreement and
workspace materialization.

## Layer-by-layer mapping

### Provider layer

- `providers/municipality/`
- `providers/aq_operator/`
- `semtx/`

These scripts create local provider inputs and derive:

- `municipality_research_asset`
- `municipality_reporting_asset`
- `aq_detailed_asset`
- `aq_reporting_asset`

### Dataspace layer

- `dataspace/catalog.py`
- `dataspace/policies.py`
- `dataspace/negotiate.py`
- `dataspace/contracts.py`
- `dataspace/orchestrate_access.py`

This layer simulates:

- Catalog publication;
- Offer-like policy binding through local YAML configuration;
- access request evaluation;
- Agreement creation;
- approved asset materialization into the consumer workspace.

### Consumer layer

- `consumer/discover_assets.py`
- `consumer/request_access.py`
- `consumer/materialize_workspace.py`
- `consumer/sql_agent.py`
- `consumer/reporting.py`

The consumer does not connect to provider raw tables directly.
Instead, it works only over the approved reporting assets copied into the
consumer workspace.

## End-to-end execution path

1. Bootstrap public-safe inputs.
2. Derive provider-side research and reporting assets.
3. Publish dataspace Catalog entries with policy summaries.
4. Submit reporting-purpose access requests.
5. Evaluate policies and issue Agreements.
6. Materialize approved reporting assets into the consumer workspace.
7. Translate a natural-language request into constrained read-only SQL.
8. Execute the query and export the report, SQL log, and audit artefacts.

## Evidence exported for the paper

The workspace exports:

- raw and prepared example rows;
- schema snapshots;
- dataspace Catalog entries;
- access requests and Agreements;
- audit logs;
- validated SQL;
- markdown report output.
