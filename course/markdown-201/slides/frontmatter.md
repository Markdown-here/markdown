---
type: Slide
---

## Frontmatter

A block of `name: value` pairs at the very top of the file, between two `---` lines which applications use read to sort, search, and build pages.

**You type:**

```markdown
---
type: Meeting
title: Website relaunch kickoff
tags: [website, launch]
---
```

**You get:** 
<br><br>
Nothing on the page.

<!--
The format inside is YAML: a name, a colon, a space, a value. Obsidian calls these Properties and shows them as a form. GitHub shows frontmatter as a small table at the top of the file. The site generators behind many docs sites read it too.
-->
