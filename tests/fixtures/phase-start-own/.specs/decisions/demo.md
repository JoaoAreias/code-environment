# demo · How the billing code stores money

- **Date**: 2026-01-10
- **Specs**: `demo`
- **Binds**: project
- **Areas**: `src/`
- **Status**: active

## Context

The billing code adds amounts.

## Decisions

### D-demo.1 · Money is stored as integer cents
- **Choice**: money is stored as integer cents.
- **Reason**: floats lose cents.
- **Binds**: project · **Decided by**: user
