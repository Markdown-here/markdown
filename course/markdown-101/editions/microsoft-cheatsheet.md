---
type: Cheatsheet
marp: true
footer: "Markdown 101 [markdown.here](https://markdown.here/courses/markdown-101-microsoft/cheatsheet/)"
theme: markdown101-print
size: a4-portrait
class: cheatsheet
---

# Markdown cheat sheet: Microsoft edition

Plain text with a few symbols. Save as `.md`. Our standard is [GitHub Flavored Markdown](https://github.github.com/gfm/).

## Where to write it

- **Copilot:** prompt "answer in Markdown" or "turn into Markdown"
- **OneDrive:** *+ Create or upload* › *Markdown document*
- **Notepad** on Windows 11
- **VS Code:** preview with `Ctrl+Shift+V`, side by side with `Ctrl+K V`

## The core: works everywhere

| You want | You type |
|---|---|
| Heading | `# Title` and `## Section` |
| Paragraph | A **blank line** between |
| Bold | `**bold**` |
| Italic | `*italic*` or `_italic_` |
| Bullets | `- item` or `* item` |
| Numbers | `1. item` |
| Link | `[text](url)` |
| Image | `![alt text](pic.png)` |
| Code | `` `code` `` |
| Code block | ` ```python ` … ` ``` ` |
| Quote | `> text` |
| Divider | `---` after a blank line |

## Level up: in files, not chat

| You want | You type |
|---|---|
| Task list | `- [ ] to do`, `- [x] done` |
| Table | `\| A \| B \|` then `\|---\|---\|` |
| Strikethrough | `~~old~~` |
| Diagram | ` ```mermaid ` code block |

## Teams is not Markdown

| You type | In Markdown | In Teams chat |
|---|---|---|
| `*text*` | *italic* | **bold** |
| `_text_` | *italic* | *italic* |
| `` `text` `` | `code` | `code` |
| A table | a table | plain text |

In Teams chats, stick to bold, italic, and code. **(verify)** every row in Teams.

## Gotchas

- **No blank line, no new paragraph.** Two lines in a row join into one.
- **Nest a list** (sub-bullets) by indenting four spaces.
- **Put a space after the symbol:** `# Title`, not `#Title`.
- **Show a symbol as-is** with a backslash: `\*not italic\*`.

## VS Code extensions

- [**markdownlint**](https://marketplace.visualstudio.com/items?itemName=DavidAnson.vscode-markdownlint) checks your style
- [**Marp for VS Code**](https://marketplace.visualstudio.com/items?itemName=marp-team.marp-vscode) makes slides from Markdown
- [**Markdown Preview Mermaid Support**](https://marketplace.visualstudio.com/items?itemName=bierner.markdown-mermaid) draws diagrams

## Learn more

- [Markdown Guide](https://www.markdownguide.org/)
- [CommonMark: learn Markdown in 60 seconds](https://commonmark.org/help/)
- [Use Markdown formatting in Teams](https://support.microsoft.com/en-us/office/use-markdown-formatting-in-teams-4d10bd65-55e2-4b2d-a1f3-2bebdcd2c772)
- [markdown.here](https://markdown.here)
