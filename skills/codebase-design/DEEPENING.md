# Deepening

How to deepen a cluster of shallow modules, given its dependencies, in the vocabulary of [SKILL.md](SKILL.md).

## Dependency categories

Classify each dependency of the candidate. The category tells you which stand-in or adapter can exist; the Scenario decides whether a test uses it, as `tdd`'s fakes rule says (`../tdd/triggers/fakes.md`).

1. **In-process**: pure computation and in-memory state, no I/O. Always deepenable: merge the modules and test through the new interface.
2. **Local-substitutable**: a dependency with a local stand-in (PGLite for Postgres, in-memory SQLite, an in-memory filesystem). Deepenable when the stand-in exists. When the Scenario's behaviour includes the query, the test runs the real repository against the stand-in; otherwise the repository is faked.
3. **Remote but owned**: your own services across a network (microservices, internal APIs). Recommend a **port** at the seam: the deep module owns the logic, and the transport is an injected **adapter**, HTTP, gRPC or a queue in production and in-memory in tests.
4. **True external (port and fake)**: third-party services you do not control (Stripe, Twilio). A core module reaches the service through a port, a small structural `Protocol`, and the peripheral adapter that implements it takes the real client. How that client is faked, or passed in with its library's test double, is in the fakes rule.

## Testing: replace, don't layer

- A test that proves a Scenario is rewritten at the deepened module's interface, not deleted.
- An old test on a shallow module that proves no Scenario is claimed or removed by spec-driven's rule for a touched old test (`../spec-driven/triggers/touched-old-test.md`).
- New tests go through the deepened module's interface and assert observable outcomes, so they survive internal refactors.
