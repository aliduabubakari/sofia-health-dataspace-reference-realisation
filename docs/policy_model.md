# Policy Model

The paper argues that access conditions are attached to prepared asset
variants rather than being buried in consumer-side logic. This workspace
represents that idea through YAML policy files under `config/policies/`.

## Current policy files

- `config/policies/municipality_assets.yaml`
- `config/policies/aq_assets.yaml`

Each policy file defines, per asset:

- `access_tier`
- `allowed_roles`
- `allowed_purposes`
- `delivery_mode`
- `query_mode`

These fields are loaded by `dataspace/policies.py` and used during:

- Catalog publication;
- Offer-like policy summarization;
- access-request evaluation;
- Agreement issuance and access orchestration.

## Why this matters

In the paper's architecture, policy is a property of the **prepared asset
variant**, not only of the provider and not only of the consumer. That is
why the dataspace simulation publishes each reporting or research asset
with its own policy-derived summary.
