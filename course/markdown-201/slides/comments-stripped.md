---
type: Slide
---

## Comments nobody can see

HTML comments stay in the page source. This trick leaves nothing behind:

```markdown
Ship it on Friday.

[//]: # (Check the date with Sam)

Then tell the team.
```

- It's a link definition that nothing links to, so the app drops it
- Put a **blank line above it**, or it shows as text
- No parentheses inside the note

<!--
[//] is the link's name and # is where it points. A link definition never shows up on the page. Without the blank line above, it becomes part of the paragraph and the whole line shows.
-->
