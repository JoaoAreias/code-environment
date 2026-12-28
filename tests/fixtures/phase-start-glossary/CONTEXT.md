# Orders

How customers order products and are billed for them.

## Language

**Order**:
A customer's request to buy one or more products.
_Avoid_: purchase, cart

**Invoice**:
A request for payment sent to a customer.
_Avoid_: bill, receipt

## Relationships

- A customer places many **Orders**; each **Order** belongs to exactly one customer.

## Rules

- An **Order** total is stored in integer cents.
- An **Invoice** is never changed once it is sent.
