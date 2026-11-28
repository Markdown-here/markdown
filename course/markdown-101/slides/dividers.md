---
type: Slide
---

## Dividers

<style scoped>
p { margin: 0.25em 0; }
pre { margin: 0.2em 0 0.4em; padding: 10px 22px; line-height: 1.25; }
/* Marp turns every divider into a new slide, so the rendered one is drawn here */
section > p:nth-of-type(4) { border-top: 2px solid var(--muted); margin-top: 0.4em; padding-top: 0.4em; }
ul { margin: 0.4em 0 0; font-size: 0.9em; }
li { margin: 0; }
</style>

**You type:**

```markdown
The meeting is on Tuesday.

---

Next up: the budget.
```

**You get:**

The meeting is on Tuesday.

Next up: the budget.

- `---` on its own line draws a line between sections
- Leave a **blank line above it**, or the text above turns into a heading
