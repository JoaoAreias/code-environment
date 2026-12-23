# ledger · How the ledger rounds amounts

- **Date**: 2026-02-03
- **Specs**: `ledger`
- **Binds**: project
- **Areas**: `src/`
- **Status**: draft

## Context

**Purpose**: _(written when the grill closes)_

## Session path

### Q1 · How does the ledger round an amount?
- **Options**: (a) half to even. (b) half up.
- **Recommended**: (a).
- **Answer**: (a). → D-ledger.1

## Decisions

### D-ledger.1 · Amounts round half to even
- **Choice**: every amount is rounded half to even.
- **Binds**: project · **Decided by**: user
