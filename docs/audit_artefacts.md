# Audit Artefacts

The reference realisation preserves the main audit trail needed to
support the paper's governed reporting claim.

## Main artefacts

- dataspace Catalog entries
- access requests
- Agreements
- access orchestration events
- consumer SQL log
- report output

## Export locations

- `data/paper_exports/tables/`
- `data/paper_exports/logs/`
- `data/sample_outputs/`

## Why they matter

The paper argues that consumers report only over approved assets. The
audit artefacts make that claim inspectable by linking:

1. the requested asset;
2. the declared purpose;
3. the Agreement;
4. the materialized consumer tables;
5. the executed SQL;
6. the final report.
