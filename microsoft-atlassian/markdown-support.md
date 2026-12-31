---
type: Reference
width: full
---

# What works where

The same Markdown can look different in each app. Check here before you paste a table into Teams or a diagram into Confluence.

[GitHub](../references/organizations/github.md) is the baseline, because its flavor, [GitHub Flavored Markdown (GFM)](../references/resources/gfm-spec.md), is one that many other tools follow.

> Last checked: 2026-12-31, mostly against each app's documentation.

## At a glance

| | Write Markdown? | Where | Flavor |
|:---|:---|:---|:---|
| **GitHub** | ✔️ Files, issues, pull requests | Browser | Full GFM, plus Mermaid |
| **VS Code** | ✔️ `.md` files, with live preview | Desktop | CommonMark plus GFM tables and strikethrough, and Mermaid. More through extensions |
| **OneDrive** | ✔️ `.md` files: view, edit, or split view | Browser, iPhone, Android | Built in since 2026. Microsoft doesn't name the flavor |
| **SharePoint** | ✔️ `.md` files in libraries, and the Markdown web part on pages | Browser | Files: same editor as OneDrive. Web part: [Marked.js](https://marked.js.org/) |
| **Teams chat** | ⚠️ Typing shortcuts only | Desktop and web. Mobile can show it but not create it | Its own "Markdown-style" rules |
| **Confluence Cloud** | ⚠️ Typing shortcuts, and pasting sometimes | Browser | None. Pages are stored in Confluence's own format |

## Feature by feature

✔️ works · ⚠️ works differently · ✖️ doesn't work · ❓ not documented

In Teams chat and Confluence Cloud, the formatting appears as you type.

| Feature | You type | GitHub | VS Code | OneDrive and SharePoint files | SharePoint web part | Teams chat | Confluence Cloud |
|:---|:---|:---|:---|:---|:---|:---|:---|
| Headings | `# Title` | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ Levels 1 to 3 | ✔️ |
| Bold | `**bold**` | ✔️ | ✔️ | ✔️ | ✔️ | ⚠️ Use `*bold*` | ✔️ |
| Italic | `*italic*` | ✔️ | ✔️ | ✔️ | ✔️ | ⚠️ Use `_italic_` | ✔️ |
| Strikethrough | `~~text~~` | ✔️ | ✔️ | ✔️ | ✔️ | ⚠️ Use `~text~` | ✔️ |
| Lists | `- item`, `1. item` | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ Use `*` for bullets |
| Links | `[text](url)` | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Images | `![alt](file.png)` | ✔️ | ✔️ | ✔️ | ✔️ | ✖️ Paste the image instead | ✖️ Insert the image instead |
| Inline code | `` `code` `` | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ | ✔️ |
| Code block | Three backticks | ✔️ Highlighted | ✔️ Highlighted | ✔️ Highlighted | ✔️ | ✔️ | ✔️ |
| Blockquote | `> quote` | ✔️ | ✔️ | ❓ | ✔️ | ✔️ | ✔️ |
| Table | Pipes and dashes | ✔️ | ✔️ | ✔️ | ✔️ | ✖️ | ✖️ Use the table button |
| Task list | `- [ ] task` | ✔️ Tickable | ✖️ Shows `[ ]` as text. Needs an extension | ✔️ Checkboxes | ✔️ | ✖️ | ⚠️ Type `[]` and a space for an action item |
| Mermaid diagram | ` ```mermaid ` | ✔️ | ✔️ Since version 1.121 | ✖️ Shows the code | ✖️ | ✖️ | ⚠️ With a Marketplace app |
| Frontmatter | `---` block at the top | ⚠️ Shown as a table | ⚠️ Shown as a table. You can hide it in settings | ⚠️ Can display badly | ✖️ Turns into a heading | ✖️ | ✖️ |

## Notes per app

### VS Code

- Preview with `Ctrl+Shift+V`, or side by side with `Ctrl+K V`.
- Built on CommonMark. Since version 1.121 (May 2026) the preview draws Mermaid diagrams and shows frontmatter as a table. To hide the table, change the `markdown.preview.frontMatter` setting.
- Extensions add more, for example style checks with [markdownlint](../references/tools/markdownlint.md).

### OneDrive

- Since 2026, `.md` files open in a built-in editor in the browser. It has View, Edit, and Split modes, and a formatting toolbar.
- To create one: *+ Create or upload* › *Markdown document* on the web, or *Add New* › *Markdown Document* in the iPhone app.
- Tables, checkboxes, links, and highlighted code blocks work. Mermaid diagrams show as code.
- It's on by default.

### SharePoint

- **`.md` files** in a document library use the same editor as OneDrive.
- **Markdown web part** shows Markdown on a SharePoint page. It uses Marked.js, which handles tables, task lists, and strikethrough. It isn't available in SharePoint Server 2019.

### Teams chat

- Teams calls it Markdown, but Microsoft says it "doesn't fully match standard Markdown".
- The big trap is `*text*`, which means **bold** in Teams but *italic* in Markdown.
- No tables, task lists, or images in chat.
- On mobile you can read formatted messages but not write them.

### Confluence Cloud

- No Markdown mode. Markdown turns into formatting as you type. Pasted Markdown converts only some of the time, depending on the browser and the editor.
- Pages are stored in Confluence's own format, so Markdown isn't kept. If you want to keep the Markdown, write it somewhere else and copy or publish it to Confluence.

## What to do

1. **Write files in GitHub Flavored Markdown.** Most of it works in GitHub, VS Code, OneDrive, and SharePoint.
2. **In Teams, stick to the basics:** `_italic_`, `` `code` ``, code blocks, lists, and links. Watch out for `*`.
3. **Keep the original outside Confluence** if you'll need it as Markdown again.
4. **For diagrams, use Mermaid on GitHub and in VS Code.** Export an image for places that can't draw it.

## Sources

- [Use Markdown formatting in Microsoft Teams](https://support.microsoft.com/en-US/teams/chat/use-markdown-formatting-in-microsoft-teams) (Microsoft Support)
- [Use the Markdown web part](https://support.microsoft.com/en-us/sharepoint/sites-pages/use-the-markdown-web-part) (Microsoft Support)
- [Introducing Markdown support in SharePoint and OneDrive](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174) (Microsoft OneDrive blog, 2026)
- [Native Markdown editing now in OneDrive and SharePoint](https://office-watch.com/2026/markdown-editing-onedrive-sharepoint/) (Office Watch, 2026)
- [MC1423113: Create, view, and edit Markdown files in OneDrive mobile](https://mc.merill.net/message/MC1423113) (Message Center)
- [SharePoint Markdown File Support](https://sharemaster.io/tools/sharepoint-markdown-file-support-reference) (ShareMaster)
- [What I missed: Markdown in OneDrive and SharePoint](https://www.noteapps.ca/what-i-missed-markdown-in-onedrive-and-sharepoint/) (NoteApps.ca)
- [Markdown in Visual Studio Code](https://code.visualstudio.com/docs/languages/markdown) (VS Code docs)
- [Visual Studio Code 1.121](https://code.visualstudio.com/updates/v1_121) (VS Code release notes, 2026)
- [Keyboard shortcuts and autocomplete](https://support.atlassian.com/confluence-cloud/docs/keyboard-shortcuts-markdown-and-autocomplete) (Atlassian Support)
- [How to insert Markdown text into my Confluence page](https://community.atlassian.com/forums/Confluence-questions/How-to-insert-markdown-text-into-my-Confluence-Page/qaa-p/3037606) (Atlassian Community)
