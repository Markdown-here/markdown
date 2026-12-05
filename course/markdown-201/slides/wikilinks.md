---
type: Slide
---

## Wikilinks

Link one note to another by its name. No path or URL needed.

Works in [Obsidian](https://markdown.here/tools/obsidian/), [Taio](https://markdown.here/tools/taio/), [GitJournal](https://markdown.here/tools/gitjournal/), [iA Writer](https://markdown.here/tools/ia-writer/) but does not work in [GitHub](https://markdown.here/organizations/github/).

**You type** a note's filename in double brackets:

```markdown
See [[2026-12-05 - notes]] for the decisions
or the [[2026-11-23 - notes|previous meeting]] notes.
```

**You get** (in [Obsidian](https://markdown.here/tools/obsidian/)):

<style scoped>
section > p:has(> strong:first-child) { margin-top: 1.1em; }
.wikilink-demo { color: #4fc98a; text-decoration: underline; text-underline-offset: 0.15em; }
</style>

<div class="you-get">

See <span class="wikilink-demo">2026-12-05 - notes</span> for the decisions or the <span class="wikilink-demo">previous meeting</span> notes.

</div>

<!--
Wikilinks aren't part of CommonMark or GitHub Flavored Markdown. Notes apps added them because typing a note's name is quicker than a file path. In Obsidian, [[2026-12-05 - notes#Decisions]] jumps to a heading. Obsidian can also write normal Markdown links instead, which work everywhere. iA Writer has wikilinks on Mac, iPhone, and iPad.
-->
