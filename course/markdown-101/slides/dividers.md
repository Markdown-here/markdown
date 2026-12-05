---
type: Slide
---

## Dividers

<style scoped>
section p { margin: 0.25em 0; }
section pre { margin: 0.2em 0 0.4em; padding: 10px 22px; line-height: 1.25; }
/* Marp turns every divider into a new slide, so the rendered one is drawn here */
.you-get > p:nth-of-type(2) { border-top: 2px solid var(--muted); margin-top: 0.4em; padding-top: 0.4em; }
</style>

**You type:**

```markdown
The meeting is on Tuesday.

---

Next up: the budget.
```

**You get:**

<div class="you-get">

The meeting is on Tuesday.

Next up: the budget.

</div>

<div class="tip">

**Tip:** leave a **blank line above** the `---`, or the text above turns into a heading.

</div>
