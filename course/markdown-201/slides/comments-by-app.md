---
type: Slide
---

## Comments in apps

<style scoped>
section td:first-child, section td code { white-space: nowrap; }
section table { font-size: 0.85em; }
</style>

The first two are part of CommonMark and GitHub Markdown. The last two only work in their own apps.

| App | You type | Good to know |
|---|---|---|
| Most apps | `<!-- note -->` | Works almost everywhere |
| Any app | `[//]: # (note)` | Hidden from the HTML too. Blank line above, no parentheses inside |
| [Obsidian](https://markdown.here/tools/obsidian/) | `%% note %%` | Other apps show the `%%` |
| [MDX](https://markdown.here/tools/mdx/) | `{/* note */}` | HTML comments don't work |

**Shortcut:** in [VS Code](https://markdown.here/tools/vs-code/), select a line and press `Ctrl+/` (`Cmd+/` on a Mac) to wrap it in `<!-- -->`. Press it again to undo.

**Don't nest them:** a comment ends at the first `-->`, so the rest of an outer one shows.

<!--
[//]: # (note) is a link definition that nothing links to, so the app drops it and nothing reaches the HTML. Without the blank line above, it joins the paragraph and shows as text. Obsidian shows %% comments only in Editing view. Obsidian also has a Toggle comment command you can give a hotkey.
-->
