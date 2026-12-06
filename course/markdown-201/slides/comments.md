---
type: Slide
---

## Comments

There are multiple ways to create comments. With this approach, they are hidden on the page, but are still in the file and often in generated HTML. **Keep secrets out.**. Part of CommonMark and GitHub Flavored Markdown as both allow HTML.

**You type:**

```markdown
Ship it on Friday.

<!-- Check the date with Sam -->
```

**You get:**

<div class="you-get">

Ship it on Friday.

</div>

<!--
Markdown has no comments of its own, so we borrow HTML's. Ask: who has seen one of these in a README? A comment can also run over several lines. This deck's speaker notes are HTML comments too. Anyone who views the page source can read a comment, so never put passwords or private notes in one.
-->
