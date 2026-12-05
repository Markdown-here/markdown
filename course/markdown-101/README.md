---
type: Course
---

# Markdown 101 in 30 minutes

**Goal:** Everyone leaves able to write a clean README, meeting notes, or chat message in Markdown, and knows where to learn more.

**Next:** [Markdown 201](../markdown-201/README.md) covers frontmatter, callouts, tables, footnotes, comments, wikilinks, and diagrams.

**Format:** Live, hands-on. Attendees type along in any editor with a preview, such as [VS Code](../../references/tools/vs-code.md) (`Ctrl+Shift+V`) or [Obsidian](../../references/tools/obsidian.md), or in a chat or GitHub comment box.

## Editions

The core course below is tool-neutral. An edition keeps the same structure and timing but swaps in the tools and examples the audience already uses.

| Edition | For | What changes |
|:---|:---|:---|
| Core (this page) | Anyone | Nothing, uses general examples |
| [Microsoft](editions/microsoft.md) | Workplaces on Microsoft 365 | VS Code, Notepad, OneDrive, Teams, Copilot; leads into docs-as-code with GitHub and Confluence |

## Agenda

| Time | Segment | Key points |
|:---|:---|:---|
| 0:00–0:03 | **Hook** | Same text shown raw vs rendered. "You already use Markdown": chat apps, GitHub READMEs, Reddit comments, AI chatbot answers |
| 0:03–0:06 | **What and why** | 2004, Gruber + Swartz. Plain text, readable raw, portable, future-proof, diffable, AI-native |
| 0:06–0:16 | **The core 80%** (live) | Headings, paragraphs, **bold**/*italic*, lists (bulleted, numbered, nested), links, images, `inline code`, fenced code blocks, blockquotes, horizontal rules |
| 0:16–0:21 | **Level up** | Task lists `- [ ]`, a sneak peek at Markdown 201 (frontmatter, callouts, tables, footnotes, comments, diagrams). Flavors: CommonMark vs GFM vs chat-app formatting |
| 0:21–0:26 | **Exercise** | Rewrite a messy plain-text meeting note into well-structured Markdown (starter file provided) |
| 0:26–0:27 | **Wrap** | Cheat sheet handout, top tools and resources, and what's next: [Markdown 201](../markdown-201/README.md) |
| 0:27–0:29 | **Q&A** | Questions come before the close, so the audience doesn't get the last word |
| 0:29–0:30 | **Close** | Reveal: the deck is one Markdown file. End on one call to action, and stop |

## Materials to build

Shared by all editions unless an edition says otherwise.

- [x] Slides in [Marp](../../references/tools/marp.md), one Markdown file per slide: the [core deck](deck.yml) and the [Microsoft edition](editions/microsoft-deck.yml). To add your own slides or keep a private copy, see [Extending Markdown 101](extending.md)
- [x] [`cheatsheet.md`](cheatsheet.md): one page, printable
- [x] [`exercise-before.md`](exercise-before.md) / [`exercise-after.md`](exercise-after.md): the meeting-notes rewrite
- [ ] Demo script with exact keystrokes so the live part stays on time
- [ ] "Next steps" page linking to [references](../../references/) by ID

## Slide tool

**Decision: [Marp](../../references/tools/marp.md).** Each slide is a plain Markdown file. A [build script](../../scripts/build_deck.py) joins them into one Marp file, which is previewed in VS Code with the Marp extension and exported to PDF and PowerPoint. See [Extending Markdown 101](extending.md).

| Tool | Source | Editor | Export | Verdict |
|:---|:---|:---|:---|:---|
| [Marp](../../references/tools/marp.md) | Plain Markdown, `---` between slides | VS Code extension, live preview | HTML, PDF, PPTX (images by default) | **Chosen.** Simplest, and the source reads fine on GitHub and in OneDrive |
| [Quarto](../../references/tools/quarto.md) | Markdown plus Quarto syntax | VS Code extension | reveal.js, editable PPTX, PDF | Runner-up. Use it if an editable PowerPoint becomes a must |
| [Slidev](../../references/tools/slidev.md) | Markdown plus Vue | Any, runs a dev server | Web, PDF, PPTX, PNG | Too heavy: a Node project per deck |
| [reveal.js](../../references/tools/reveal-js.md) | HTML with Markdown inside | Any | Web; PDF via print or DeckTape | Most control, but not plain Markdown |
| [remark](../../references/tools/remark.md) | Markdown inside one HTML file | Any | Web | Simple, but barely maintained |

Comparison: [Slidev vs Marp vs reveal.js](../../references/resources/slidev-vs-marp-vs-revealjs.md).

The reveal at the end works with Marp too: open the built `.md` file and show that the whole deck is just Markdown.

How to view, export, and present a Marp deck: [Marp: how to use it](../../references/tools/marp.md#how-to-use-it). Each edition adds its own setup, for example [presenting the Microsoft edition](editions/microsoft.md#presenting).

## Credibility boosters

- Build the deck *in Markdown* and reveal that at the end, after Q&A, as the last thing people hear
- Show an AI answer's raw Markdown: "this is why your chatbot output looks nice"
- Hand out a cheat sheet that is itself a Markdown file in a repo
