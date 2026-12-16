# HTML Report Format

The review is one self-contained, static HTML file in the OS temp directory: no app code, and no script beyond the Tailwind CDN and the Mermaid import. Use Mermaid for graph-shaped diagrams and hand-built divs and inline SVG for the editorial ones; mix the two so the report does not look generic.

## Scaffold

```html
<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8" />
    <title>Architecture review for {{repo name}}</title>
    <script src="https://cdn.tailwindcss.com"></script>
    <script type="module">
      import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
      mermaid.initialize({ startOnLoad: true, theme: "neutral" });
    </script>
    <style>
      .seam { stroke-dasharray: 4 4; }
      .leak { stroke: #dc2626; }
      .deep { background: linear-gradient(135deg, #0f172a, #1e293b); }
    </style>
  </head>
  <body class="bg-stone-50 text-slate-900 font-sans">
    <main class="max-w-5xl mx-auto px-6 py-12 space-y-12">
      <header>...</header>
      <section id="candidates" class="space-y-10">...</section>
      <section id="top-recommendation">...</section>
    </main>
  </body>
</html>
```

## Header

The repository's name, the date, and a compact legend: solid box = module, dashed line = seam, red arrow = leakage, thick dark box = deep module. No introduction; go straight to the candidates.

## Candidate card

Each candidate is one `<article>`. The diagram carries the weight; prose is sparse.

- **Title**: names the deepening ("Collapse the Order intake pipeline").
- **Badges**: the recommendation strength (`Strong` emerald, `Worth exploring` amber, `Speculative` slate) and the dependency category (`in-process`, `local-substitutable`, `remote but owned`, `true external`).
- **Files**: a monospaced list (`font-mono text-sm`).
- **Before / After diagram**: two columns side by side, from the patterns below.
- **Problem**: one sentence on what hurts.
- **Solution**: one sentence on what changes.
- **Removes**: one line naming what goes, concretely: modules, lines, concepts or cases ("3 shallow modules and about 60 lines fewer").
- **Wins**: bullets of at most six words, in glossary terms, including how tests improve: "locality: bugs concentrate in one module", "leverage: one interface, many call sites", "Tests hit one interface", "Delete 4 shallow modules". Never "easier to maintain" or "cleaner code".
- **Decision callout**, when the candidate contradicts an active Decision: one line in an amber box naming the Decision by ID (`D-billing-rules.3`), or a legacy decision by file name or entry ID, and saying why it is worth reopening.

If a diagram needs a paragraph to be understood, redraw the diagram.

## Diagram patterns

Pick the pattern that fits each candidate, and vary them.

**Mermaid graph**, for dependencies and call flow ("X calls Y calls Z, and look at the mess"), in a Tailwind card, with `classDef` colouring leakage red and the deep module dark. A sequence diagram suits "before: 6 round-trips; after: 1".

```html
<div class="rounded-lg border border-slate-200 bg-white p-4">
  <pre class="mermaid">
    flowchart LR
      A[OrderHandler] --> B[OrderValidator]
      B --> C[OrderRepo]
      C -.leak.-> D[PricingClient]
      classDef leak stroke:#dc2626,stroke-width:2px;
      class C,D leak
  </pre>
</div>
```

**Hand-built boxes and arrows**, when Mermaid's layout fights you: modules as bordered `<div>`s, arrows as inline SVG over a relative container. Use it for an "after" that shows one thick-bordered deep module with greyed-out internals.

**Cross-section**, for a call that passes through many modules: stacked bands (`h-12 border-l-4`). Before: six thin modules that each do almost nothing. After: one band labelled with the consolidated responsibility.

**Call-graph collapse**: before, a tree of calls as nested boxes; after, the same tree as one box with the now-internal calls faded inside it.

## Style

- Editorial, not a corporate dashboard: generous whitespace, one accent (emerald or indigo), red for leakage, amber for warnings.
- Diagrams about 320px tall, so before and after sit side by side without scrolling.
- Module labels inside diagrams in `text-xs uppercase tracking-wider`, so they read as a schematic.

## Top recommendation

One larger card: the candidate's name, one sentence on why it comes first, and an anchor link to its card.

## Wording

Use the vocabulary of `codebase-design` exactly: module, component, connector, core, periphery, interface, implementation, depth, deep, shallow, leverage, locality, seam, adapter. Never substitute service or unit for module, API or signature for interface, boundary for seam, or layer or wrapper for module.

Phrasings that fit: "Order intake module is shallow: callers must know every step it takes." "Pricing leaks across the seam." "Deepen: one interface, one place to test." "Two adapters justify the seam: HTTP in production, in-memory in tests."

No hedging and no throat-clearing. If a sentence could be a bullet, make it one; if a bullet could be cut, cut it.
