---
type: Slide
---

## Callouts

A quote that starts with `[!TYPE]` becomes a coloured box. GitHub has five: `NOTE`, `TIP`, `IMPORTANT`, `WARNING`, `CAUTION`. [Obsidian](https://markdown.here/tools/obsidian/) uses the same syntax and has more.

**You type:**

```markdown
> [!WARNING]
> The contact form is broken. Fix it before launch.
```

**You get** (on [GitHub](https://markdown.here/organizations/github/)):

<style scoped>
.callout-demo { border-left: 4px solid #d29922; padding: 0.1em 0 0.1em 0.8em; margin: 0.3em 0; }
.callout-demo p { margin: 0.3em 0; }
.callout-demo strong { color: #d29922 !important; }
</style>

<div class="you-get">

<div class="callout-demo">

**Warning**

The contact form is broken. Fix it before launch.

</div>

</div>

<!--
GitHub calls them alerts. Its advice: one or two per page at most, and never two in a row. Obsidian adds types like info, todo, and question, custom titles after the type, and + or - after the type to make the box fold open or closed. Apps that don't know callouts show a plain quote with [!WARNING] in it.
-->
