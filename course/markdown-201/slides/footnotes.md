---
type: Slide
---

## Footnotes

<style scoped>
section small { font-size: 0.7em; }
section p, section ul, section pre { margin-top: 0.3em; margin-bottom: 0.3em; }
section > pre { padding-top: 10px; padding-bottom: 10px; }
</style>

This is an extended feature.

- [GitHub](https://markdown.here/organizations/github/) and [Obsidian](https://markdown.here/tools/obsidian/) show footnotes
- Plain [CommonMark](https://markdown.here/organizations/commonmark/) doesn't

**You type:**

```markdown
Markdown first came out in 2004.[^1]

[^1]: John Gruber, with help from Aaron Swartz.
```

**You get:**

<div class="you-get">

Markdown first came out in 2004.<sup>1</sup><br><small>1. John Gruber, with help from Aaron Swartz.</small>

</div>

<!--
The note can go anywhere in the file. The app numbers the notes in order and lists them at the bottom, with links back and forth. This slide tool doesn't draw footnotes, so the result above is faked. Show it on GitHub.
-->
