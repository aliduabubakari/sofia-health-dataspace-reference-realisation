# Query validation notes

The SQL assistant is constrained to the approved consumer workspace.

## Allowed tables

- `municipality_reporting_asset`
- `aq_reporting_asset`

## Validation rules

- unknown tables are rejected;
- provider-side raw tables cannot be referenced;
- the workflow is intended for read-only reporting queries;
- reporting SQL is generated only after the approved assets are materialized.

## Rationale

These constraints support the paper's claim that LLM-assisted reporting
operates over approved assets only.
