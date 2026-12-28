# Callouts

Read when choosing a callout type, nesting callouts or styling a custom one.

A callout is a blockquote whose first line is `[!type]`. Text after it on that line is the title; without one the type name is used.

```markdown
> [!note]
> Body text.

> [!info] A custom title
> Body text.

> [!tip] Title only
```

## Folding

`-` right after the type collapses it, `+` opens it; both let the reader toggle.

```markdown
> [!faq]- Collapsed at first
> Hidden until opened.

> [!faq]+ Open at first
> Can be closed.
```

## Nesting

Add one more `>` per level:

```markdown
> [!question] Outer
> > [!note] Inner
> > Nested text.
```

## Types

| Type | Aliases | Look |
|---|---|---|
| `note` | none | blue, pencil |
| `abstract` | `summary`, `tldr` | teal, clipboard |
| `info` | none | blue, info mark |
| `todo` | none | blue, checkbox |
| `tip` | `hint`, `important` | cyan, flame |
| `success` | `check`, `done` | green, check mark |
| `question` | `help`, `faq` | yellow, question mark |
| `warning` | `caution`, `attention` | orange, warning sign |
| `failure` | `fail`, `missing` | red, cross |
| `danger` | `error` | red, bolt |
| `bug` | none | red, bug |
| `example` | none | purple, list |
| `quote` | `cite` | grey, quote mark |

An unknown type renders like `note`.

## Custom type

A theme or CSS snippet defines a new type; use it as `> [!custom-type]`:

```css
.callout[data-callout="custom-type"] {
  --callout-color: 255, 0, 0;
  --callout-icon: lucide-alert-circle;
}
```

`--callout-color` is an RGB triple; the icon is a Lucide icon name.

## In a vault note

Use a callout for a short aside, a warning or a decision. A long argument belongs in its own note, linked, not in a callout.
