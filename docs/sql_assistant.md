# SQL Assistant

The consumer-side reporting path is implemented as a constrained SQL
assistant rather than unrestricted free-form querying.

## Inputs

- a natural-language reporting request;
- the approved consumer workspace schema.

## Constraints

- only approved workspace tables may be referenced;
- the current workflow assumes read-only SQL;
- unknown tables are rejected by validation;
- provider-side raw tables are never exposed to the consumer.

## Current approved reporting tables

- `municipality_reporting_asset`
- `aq_reporting_asset`

## Why this supports the paper

The paper's reporting claim is not that an LLM can recover structure from
arbitrary messy data. It is that upstream preparation plus governed
asset-level access makes a constrained reporting flow possible.

## Sample files

- `data/sample_queries/reporting_query_01_nl.txt`
- `data/sample_queries/reporting_query_01.sql`
- `data/sample_queries/reporting_query_02_nl.txt`
- `data/sample_queries/reporting_query_02.sql`
- `data/sample_queries/query_validation_notes.md`
