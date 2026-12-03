# Deepening

How to deepen a cluster of shallow modules safely, given its dependencies. Assumes the vocabulary in [SKILL.md](SKILL.md): **module**, **interface**, **seam**, **adapter**.

## Dependency categories

When assessing a candidate for deepening, classify its dependencies. The category determines how the deepened module is tested across its seam.

### 1. In-process

Pure computation, in-memory state, no I/O. Always deepenable: merge the modules and test through the new interface directly. No adapter needed.

### 2. Local-substitutable

Dependencies that have local test stand-ins (PGLite for Postgres, in-memory SQLite, in-memory filesystem). Deepenable if the stand-in exists. The Scenario draws the line of what a test runs, as [mocking.md](../tdd/mocking.md) says. When the Scenario's behaviour includes the query, the test runs the real repository against a local stand-in database in the test suite. Otherwise the repository lies outside the line and is faked.

### 3. Remote but owned (Ports & Adapters)

Your own services across a network boundary (microservices, internal APIs). Define a **port** (interface) at the seam. The deep module owns the logic; the transport is injected as an **adapter**. Tests use an in-memory adapter. Production uses an HTTP/gRPC/queue adapter.

Recommendation shape: *"Define a port at the seam, implement an HTTP adapter for production and an in-memory adapter for testing, so the logic sits in one deep module even though it's deployed across a network."*

### 4. True external (Mock)

Third-party services (Stripe, Twilio, etc.) you don't control. A deepened module in the core never takes the third-party client: it reaches the service through a port, a small structural `Protocol` that its tests fake, and the peripheral adapter that implements the port takes the real client ([design.md](../spec-driven/references/design.md) step 5). Only periphery code receives the third-party client as a typed dependency. When the client's library ships its own test double (such as `httpx.MockTransport`), the periphery's tests pass in the real client configured with that double, and no port or fake class is written for it. Otherwise the client is faked through a port, and tests provide a fake adapter ([mocking.md](../tdd/mocking.md)).

## Seam discipline

- **One adapter means a hypothetical seam. Two adapters means a real one.** Don't introduce a port unless at least two adapters are justified (typically production + test), with one exception: a `Protocol` toward an outside system or volatile periphery is justified even before a second adapter exists, because the core must not depend on that system ([design.md](../spec-driven/references/design.md) step 5). Anywhere else, a single-adapter seam is just indirection.
- **Internal seams vs external seams.** A deep module can have internal seams (private to its implementation) as well as the external seam at its interface. Tests go through the external seam, so an internal seam is never exposed through the interface for a test.

## Testing strategy: replace, don't layer

- Old unit tests on shallow modules that prove no Scenario are claimed by a back-filled Scenario or removed, and each removal is recorded in the commit body as a `Removed test:` Claim, as [standards.md](../spec-driven/references/standards.md) section 3 says. A test that proves a Scenario is rewritten at the deepened module's interface, not deleted.
- Write new tests at the deepened module's interface. The **interface is the test surface**.
- Tests assert on observable outcomes through the interface, not internal state.
- Tests should survive internal refactors, since they describe behaviour, not implementation. If a test has to change when the implementation changes, it's testing past the interface.
