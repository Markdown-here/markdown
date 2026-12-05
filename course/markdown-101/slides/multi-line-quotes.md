---
type: Slide
---

## Multi-line quotes

<style scoped>
section p { margin: 0.3em 0; }
section pre { margin: 0.3em 0 0.6em; }
section li { margin: 0.05em 0; }
/* The source line, last on the slide */
.you-get > p:last-of-type { margin-top: 0.8em; font-size: 0.7em; color: var(--muted); }
.you-get > p:last-of-type em { color: inherit; }
</style>

**You type:**

```markdown
> A network is something you have, not something you "do".
>
> Build it before you need it.
```

**You get:**

<div class="you-get">

> A network is something you have, not something you "do".
>
> Build it before you need it.

From *Never Eat Alone* by Keith Ferrazzi (2005)

</div>

<!--
Point at the lines with just `>`: they keep the blank lines inside the quote. Without them, the quote ends there.
-->
