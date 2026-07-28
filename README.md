# dpo-admin-tools

Thin Wave 5 admin control-plane layer that consumes dpo-ledger-tools.

## Scope

- Read repo-state rows from the shared ledger
- Validate intended admin action payloads
- Write deterministic repo-state updates through shared ledger APIs

## Constraints

- No direct schema ownership or duplication
- No external execution automation
- No UI layer in this repo bootstrap

## Dependency

- dpo-ledger-tools is the required upstream package

## Tests

- Read repo-state path
- Validate payload path
- Write deterministic repo-state update path
DPO ecosystem repository: dpo-admin-tools
