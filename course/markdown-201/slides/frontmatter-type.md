---
type: Slide
---

## Start with `type`

Google's [Open Knowledge Format](https://cloud.google.com/blog/products/data-analytics/how-the-open-knowledge-format-can-improve-data-sharing) (OKF) asks for just one field: `type`.

```markdown
---
type: Meeting
---
```

- `type` says what the file is: a meeting, a person, a how-to
- Everything else is up to you
- Put it **first**, so people and AI tools see it straight away

<!--
OKF came out in June 2026. It's a way to keep knowledge as a folder of Markdown files that people and AI agents can both read. The spec only requires type. Putting it first is our own rule, from HAL_md, and every file in the markdown.here repo follows it.
-->
