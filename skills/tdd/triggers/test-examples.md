# Test Examples

Open this when a test is flagged as Implementation-Coupled, shallow or tautological, or when the user asks what makes a good test.

## Good Tests

**Behaviour through real code**: Run the behaviour the Scenario names for real, and fake only what lies outside it. [fakes](fakes.md) says how a test fakes what lies outside it.

```typescript
// GOOD: runs the real checkout; the payment gateway lies outside the Scenario, so it is a fake
test("user can checkout with valid cart", async () => {
  const cart = createCart();
  cart.add(product);
  const result = await checkout(cart, new FakeGateway({ approves: true }));
  expect(result.status).toBe("confirmed");
});

// GOOD: the charge sent to the payment gateway is the behaviour, so the test asserts what the fake received
test("checkout charges the cart total", async () => {
  const gateway = new FakeGateway({ approves: true });
  await checkout(cartWithTotal(1500), gateway);
  expect(gateway.charges).toEqual([{ amountCents: 1500 }]);
});
```

Characteristics:

- Tests behavior users/callers care about
- Uses public API only
- Survives internal refactors
- Describes WHAT, not HOW
- One Scenario per test, with an assertion for every Then step

## Bad Tests

**Implementation-Coupled Tests**: they assert how the code works instead of what it achieves, so they break on a refactor that changes no behavior.

```typescript
// BAD: fakes the discount the Scenario is about, so the test proves only the fake
test("checkout applies the member discount", async () => {
  jest.mock("./discount", () => ({ applyMemberDiscount: () => 90 }));
  const result = await checkout(memberCartWithTotal(100), new FakeGateway({ approves: true }));
  expect(result.total).toBe(90);
});

// BAD: only checks a mock call; nothing checkout produces is asserted, and no message leaves the system
test("checkout calls calculateTotal", async () => {
  const spy = jest.spyOn(pricing, "calculateTotal");
  await checkout(cart, new FakeGateway({ approves: true }));
  expect(spy).toHaveBeenCalledTimes(1);
});
```

Red flags:

- Faking the behaviour the Scenario names instead of running it
- Asserting a call on a fake when the behaviour is not a message sent outside the system (a charge sent to a payment gateway, an email sent)
- Testing private methods
- Test breaks when refactoring without behavior change
- Test name describes HOW not WHAT
- Verifying through external means instead of interface

```typescript
// BAD: Bypasses interface to verify
test("createUser saves to database", async () => {
  await createUser({ name: "Alice" });
  const row = await db.query("SELECT * FROM users WHERE name = ?", ["Alice"]);
  expect(row).toBeDefined();
});

// GOOD: Verifies through interface
test("createUser makes user retrievable", async () => {
  const user = await createUser({ name: "Alice" });
  const retrieved = await getUser(user.id);
  expect(retrieved.name).toBe("Alice");
});
```

**Tautological tests**: Expected value restates the implementation, so the test passes by construction.

```typescript
// BAD: Expected value is recomputed the way the code computes it
test("calculateTotal sums line items", () => {
  const items = [{ price: 10 }, { price: 5 }];
  const expected = items.reduce((sum, i) => sum + i.price, 0);
  expect(calculateTotal(items)).toBe(expected);
});

// GOOD: Expected value is an independent, known literal
test("calculateTotal sums line items", () => {
  expect(calculateTotal([{ price: 10 }, { price: 5 }])).toBe(15);
});
```
