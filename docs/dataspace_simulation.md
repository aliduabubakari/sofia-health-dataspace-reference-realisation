# Dataspace Simulation

This repository uses Dataspace Protocol terminology in a deliberately
lightweight reference realisation.

## What is simulated

- Catalog publication of prepared assets
- Offer-like policy summaries
- access requests
- Agreement creation
- approved asset materialization
- audit logging of the interaction path

## What is not claimed

- a complete EDC runtime
- protocol-complete network connectors
- production identity and credential management
- production transfer-process orchestration

## Why this is still useful

The paper's research contribution is an architectural design pattern and
reference realisation, not a full brokered dataspace implementation. The
simulation therefore makes the workflow inspectable while preserving the
paper's main boundaries:

- provider-controlled stores remain separate;
- the dataspace mediates discovery and agreement;
- the consumer only works on approved assets.
