---
type: Slide
---

## Start with `type`

Google's [Open Knowledge Format](https://markdown.here/resources/open-knowledge-format/) (OKF) asks for just one field: `type`.

<style scoped>
section .type-get { display: grid; grid-template-columns: 1fr 1fr; gap: 28px; align-items: start; }
section .type-get .you-get h1 { font-size: 1.3em; margin: 0.15em 0; }
section > ul { margin-top: 0.5em; }
section > ul li { margin: 0.1em 0; }
</style>

<div class="type-get">
<div>

**You type:**

```markdown
---
type: Meeting
---
# 2026-12-05 - notes
```

</div>
<div>

**You get:**

<div class="you-get">

# 2026-12-05 - notes

</div>

</div>
</div>

- `type` says what the file is: a Meeting, a Person, a How-to
- The types are yours: pick the ones that fit you or your organization
- Everything else is up to you, but we suggest using [templates](https://markdown.here/tools/hal-md/)
- Put it **first**, so people and AI tools see it straight away

<!--
OKF came out in June 2026. It's a way to keep knowledge as a folder of Markdown files that people and AI agents can both read. The spec only requires type. Putting it first is our own rule, from HAL_md, and every file in the markdown.here repo follows it.
-->
