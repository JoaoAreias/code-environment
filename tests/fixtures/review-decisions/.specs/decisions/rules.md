# rules · How the code stores money

- **Date**: 2026-01-08
- **Specs**: `money`
- **Binds**: project
- **Areas**: `src/`
- **Status**: active

## Decisions

### D-rules.1 · Money is stored as integer cents
- **Choice**: every amount is an integer number of cents.
- **Reason**: floats lose cents.
- **Binds**: project · **Decided by**: user
