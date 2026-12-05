---
type: Course
---

# Markdown 201

**Goal:** People who know the basics can add frontmatter and callouts, build a table, add a footnote, leave notes that readers don't see, link notes by name, and draw diagrams from text.

**Before this:** [Markdown 101](../markdown-101/README.md), or the same basics from somewhere else: headings, lists, links, and code.

**Format:** Live, hands-on, about 30 minutes. Attendees type along in any editor with a preview, such as [VS Code](../../references/tools/vs-code.md) (`Ctrl+Shift+V`) or [Obsidian](../../references/tools/obsidian.md), or in a [GitHub](../../references/organizations/github.md) comment box. GitHub draws everything in this course except wikilinks.

## Agenda

| Time | Segment | Key points |
|---|---|---|
| 0:00–0:02 | **Before you start** | What this builds on. Send anyone new to Markdown 101 |
| 0:02–0:07 | **Frontmatter** | A YAML block between `---` lines at the top. Google's [Open Knowledge Format](../../references/resources/open-knowledge-format.md) (OKF) requires one field, `type`. We put it first |
| 0:07–0:10 | **Callouts** | `> [!NOTE]` and the other four GitHub alerts. Obsidian uses the same syntax |
| 0:10–0:14 | **Tables** | Pipes and a separator row. Colons to align columns |
| 0:14–0:16 | **Footnotes** | `[^1]` in the text, `[^1]:` for the note. [GitHub](../../references/organizations/github.md) and Obsidian draw them, plain [CommonMark](../../references/organizations/commonmark.md) doesn't |
| 0:16–0:21 | **Comments** | `<!-- -->` hides text but stays in the HTML. `[//]: # (...)` leaves nothing. [Obsidian](../../references/tools/obsidian.md) `%%`, [MDX](../../references/tools/mdx.md) `{/* */}`. `Ctrl+/` in [VS Code](../../references/tools/vs-code.md) |
| 0:21–0:23 | **Wikilinks** | `[[Note name]]` links notes by name. [Obsidian](../../references/tools/obsidian.md), [Taio](../../references/tools/taio.md), [GitJournal](../../references/tools/gitjournal.md), and [iA Writer](../../references/tools/ia-writer.md) support them, GitHub files don't |
| 0:23–0:29 | **Diagrams** | Diagrams as code with [Mermaid](../../references/tools/mermaid.md): which apps draw it ([GitHub](../../references/organizations/github.md), [Obsidian](../../references/tools/obsidian.md), [VS Code](../../references/tools/vs-code.md) 1.121 and later), then a flowchart, sequence diagram, and Gantt chart |
| 0:29–0:30 | **Wrap** | Cheat sheet, where to learn more |

## Materials

- [x] Slides, one Markdown file per slide: the [deck](deck.yml). It's built the same way as Markdown 101's: see [Extending Markdown 101](../markdown-101/extending.md)
- [x] Diagrams: [`flowchart-publish`](../../media/flowchart-publish.mmd), [`sequence-login`](../../media/sequence-login.mmd), [`gantt-launch`](../../media/gantt-launch.mmd) in `media/`
- [ ] Cheat sheet
- [ ] Exercise
