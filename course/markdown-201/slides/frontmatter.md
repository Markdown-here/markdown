---
type: Slide
---

## Frontmatter

<style scoped>
section > pre { padding-top: 10px; padding-bottom: 10px; line-height: 1.35; }
</style>

A block of `name: value` pairs at the very top of the file, between two `---` lines which applications read to sort, search, and build pages.

**You type:**

```markdown
---
type: Meeting
title: Website relaunch kickoff
tags: [website, launch]
---
```

**You get:**

<div class="you-get">

Nothing on the page.

</div>

<!--
The format inside is YAML: a name, a colon, a space, a value. Obsidian calls these Properties and shows them as a form. GitHub shows frontmatter as a small table at the top of the file. The site generators behind many docs sites read it too.
-->
