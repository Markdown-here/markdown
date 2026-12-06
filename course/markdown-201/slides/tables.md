---
type: Slide
---

## Tables

<style scoped>
section > pre { padding-top: 8px; padding-bottom: 8px; line-height: 1.3; }
section .you-get th, section .you-get td { padding-top: 4px; padding-bottom: 4px; }
section > ul { margin-top: 0.3em; }
section > ul li { margin: 0.1em 0; }
</style>

**You type:**

```markdown
| Task         | Owner       | Due        |
|--------------|-------------|------------|
| Update guide | Sam Jackson | 2026-12-10 |
```

**You get:**

<div class="you-get">

| Task | Owner | Due |
|---|---|---|
| Update guide | Sam Jackson | 2026-12-10 |

</div>

- Three dashes are enough: `|---|`, and pipes `|` at start and end sometimes optional.
- The header and row of dashes must have the same number of cells
- A blank line ends the table, so don't put one in the middle

<!--
The GFM spec doesn't set a minimum number of dashes, but some tools need three, so teach three. It recommends the outer pipes for readability without requiring them.
-->
