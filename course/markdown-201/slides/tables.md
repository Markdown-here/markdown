---
type: Slide
---

## Tables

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

3 dashes are enough: `|---|`, and pipes `|` at start and end sometimes optional.

<!--
The GFM spec doesn't set a minimum number of dashes, but some tools need three, so teach three. It recommends the outer pipes for readability without requiring them.
-->
