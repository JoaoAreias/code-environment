# demo · How the billing code stores money

- **Date**: 2026-01-10
- **Specs**: `billing`
- **Binds**: project
- **Areas**: `src/`
- **Status**: active

## Context

The billing code adds amounts.

## Decisions

### D-demo.1 · Money is stored as integer cents
- **Choice**: every amount is an integer number of cents.
- **Reason**: floats lose cents.
- **Binds**: project · **Decided by**: user
