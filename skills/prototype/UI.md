# UI Prototype

Several radically different UI variations on one route, switched from a floating bottom bar. The user flips between them, picks one or takes parts of several, and the rest is thrown away.

## Where the variants live

Prefer an **existing page**. A variant is judged best against the real header, sidebar, data and density; an empty page makes every variant look fine.

- **On an existing page (the default).** The variants render on the same route, chosen by a `?variant=` URL parameter. The page's data fetching, params and auth stay; only the rendered subtree changes. Something that would naturally live inside a page (a new dashboard section, a new settings card, a new step in a flow) is mounted inside that host page.
- **On a new page**, only when nothing existing could host it. Create a throwaway route that follows the project's routing convention, with `prototype` in its path or file name, and the same `?variant=` parameter.

## 1. State the question and pick N

Default to three variants, at most five. Write the plan in one line at the top of the prototype: "Three variants of the settings page, switchable with `?variant=`, on the existing `/settings` route."

## 2. Generate radically different variants

Each variant serves the page's purpose with the data it has, uses the project's component library or styling system, and exports a clear name (`VariantA`, `VariantB`, `VariantC`). Variants differ in structure: layout, information hierarchy, primary affordance, not colour or copy. If two drafts come out alike, redo one with an explicit constraint such as "no card grid". A shared `<Header>` is fine; a shared `<Layout>` defeats the point.

Variants are read-only. One that needs to mutate calls a stub.

## 3. Wire them together

One switcher on the route; on an existing page, all data fetching stays above it:

```tsx
// pseudo-code, adapt to the project's framework
const variant = searchParams.get('variant') ?? 'A';
return (
  <>
    {variant === 'A' && <VariantA {...data} />}
    {variant === 'B' && <VariantB {...data} />}
    {variant === 'C' && <VariantC {...data} />}
    <PrototypeSwitcher variants={['A','B','C']} current={variant} />
  </>
);
```

## 4. Build the floating switcher

A small fixed bar at the bottom centre, next to the prototype and marked as prototype code, with a left arrow, the variant label (the key, and the variant's name if it exports one: `B (Sidebar layout)`) and a right arrow. Both arrows wrap around.

- An arrow updates the URL parameter through the framework's router (`router.replace` in Next, `navigate` in React Router), so a variant is shareable and survives a reload.
- The `←` and `→` keys cycle too, except while an `<input>`, `<textarea>` or `[contenteditable]` has focus.
- It looks plainly separate from the design: a high-contrast pill with a subtle shadow.
- It is hidden in production builds, behind `process.env.NODE_ENV !== 'production'` or the equivalent.

## 5. Hand it over

Give the URL and the `?variant=` keys. The useful feedback is usually "the header from B with the sidebar from C", which is the design the user wants. When the user says the question is settled, follow the hand-off in [SKILL.md](SKILL.md): the verdict names the winner, every variant and the switcher go to the throwaway branch, and the main branch keeps its page unchanged and holds no throwaway route.
