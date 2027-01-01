---
type: Reference
width: full
---

# What works where

The same Markdown can look different in each app. Find your app in the table, then tap its name for the details.

> Last checked: 2027-01-01, mostly against each app's documentation.

## Find your app

<!-- yes-no -->

| App | Basics | Tables | Tasks | Mermaid |
|---|---|---|---|---|
| [Confluence](#confluence) | **Yes** | No | *Partly* | *Partly* |
| [Discord](#discord) | **Yes** | No | No | No |
| [GitHub](#github) | **Yes** | **Yes** | **Yes** | **Yes** |
| [Notion](#notion) | *Partly* | *Partly* | *Partly* | **Yes** |
| [Obsidian](#obsidian) | **Yes** | **Yes** | **Yes** | **Yes** |
| [OneDrive](#onedrive) | **Yes** | **Yes** | **Yes** | No |
| [Reddit](#reddit) | **Yes** | **Yes** | No | No |
| [SharePoint](#sharepoint) | **Yes** | **Yes** | **Yes** | No |
| [Slack](#slack) | *Partly* | No | No | No |
| [Teams chat](#teams-chat) | *Partly* | No | No | No |
| [VS Code](#vs-code) | **Yes** | **Yes** | No | **Yes** |

<!-- /yes-no -->

**Partly** means it works, but not in the usual way. **Basics** means headings, bold, italic, lists, links, code, and quotes. **Tasks** means checkboxes, `- [ ] task`. **Mermaid** means diagrams written as text.

## App by app

### Confluence

Confluence Cloud has no Markdown mode. What you type turns into formatting, and the page is stored in Confluence's own format. [1]

- **Works as you type:** headings, `**bold**`, `*italic*`, `~~strikethrough~~`, numbered lists, links, code, and quotes.
- **Different:** use `*` for bullets. Type `[]` and a space for an action item. Mermaid needs a Marketplace app.
- **Doesn't work:** images and tables. Use the toolbar.
- **Watch out:** pasted Markdown converts only some of the time. If you'll need the Markdown again, keep the original somewhere else. [2]

### Discord

- **Works:** `**bold**`, `*italic*`, `~~strikethrough~~`, lists, links, code, quotes, and headings with one to three `#`.
- **Different:** `__text__` underlines. In standard Markdown it's bold.
- **Only in Discord:** `||spoiler||`, `-# small text`, and `>>>` to quote everything after it.
- **Doesn't work:** tables, checkboxes, and images in Markdown. Attach the image instead. [3] [4]

### GitHub

[GitHub](../references/organizations/github.md) supports everything in the table, plus images, in files, issues, pull requests, and comments. Its flavor, [GitHub Flavored Markdown (GFM)](../references/resources/gfm-spec.md), is one that many other tools follow.

- **Different:** frontmatter shows as a small table at the top of the file.

### Notion

[Notion](../references/tools/notion.md) turns what you type into its own blocks. Pasting Markdown gets you more than typing it. [5] [6]

- **Works as you type:** `**bold**`, `*italic*`, lists, inline code, and headings with one to three `#`.
- **Different:** type `"` and a space for a quote, because `>` makes a toggle. Type `~text~` for strikethrough and `[]` and a space for a checkbox.
- **Works only when pasted:** links, images, and tables.
- **Mermaid:** add a code block and pick Mermaid as its language. [20]

### Obsidian

[Obsidian](../references/tools/obsidian.md) supports everything in the table, plus images, and your notes stay plain `.md` files. [7]

- **Different:** frontmatter shows as a form called Properties.
- **Extras other apps may not show:** `[[links between notes]]`, `==highlights==`, and `%%comments%%`.

### OneDrive

Since 2026, `.md` files open in a built-in editor with View, Edit, and Split modes. It works in the browser and on iPhone and Android. [17] [18] [21] [22]

- **Works:** headings, bold, italic, strikethrough, lists, links, images, tables, checkboxes, and highlighted code.
- **Different:** frontmatter can display badly.
- **Doesn't work:** Mermaid diagrams show as code.
- **Not documented:** quotes.
- **To create a file:** *+ Create or upload* › *Markdown document* on the web, or *Add New* › *Markdown Document* in the iPhone app.

### Reddit

- **First:** on the web, switch the editor to Markdown. New posts start in the rich text editor.
- **Works:** headings, `**bold**`, `*italic*`, `~~strikethrough~~`, lists, links, tables, code, and quotes.
- **Only on Reddit:** `>!spoiler!<` and `^superscript`.
- **Doesn't work:** checkboxes, and images in Markdown. Use the rich text editor for images. [8] [9]
- **Watch out:** old Reddit doesn't show code blocks made with three backticks. Indent each line by four spaces instead.

### SharePoint

- **`.md` files** in a document library use the same editor as [OneDrive](#onedrive). [10]
- **The Markdown web part** shows Markdown on a SharePoint page. It uses [Marked.js](https://marked.js.org/), which handles tables, checkboxes, and strikethrough, but not Mermaid. Frontmatter turns into a heading. It isn't available in SharePoint Server 2019. [11]

### Slack

Slack has its own rules that look like Markdown. [12] [13] [14]

- **Works:** `` `code` ``, code blocks, and `> quote`.
- **Different:** `*bold*` with one asterisk, `_italic_`, and `~strikethrough~`. Type `*` or `1.` and a space to start a list.
- **Doesn't work:** headings, checkboxes, images, and typed tables. Drag the image in instead.
- **Links:** `[text](url)` works once you turn on *Preferences* › *Advanced* › *Format messages with markup*. Lists then stop formatting as you type.

### Teams chat

Microsoft says the formatting in Teams "doesn't fully match standard Markdown". [15]

- **Works:** lists, links, `` `code` ``, code blocks, quotes, and headings with one to three `#`.
- **Different:** `*bold*` with one asterisk, `_italic_`, and `~strikethrough~`.
- **Doesn't work:** tables, checkboxes, and images in Markdown. Paste the image instead.
- **On mobile** you can read formatted messages but not write them.

### VS Code

[VS Code](../references/tools/vs-code.md) edits `.md` files. Preview with `Ctrl+Shift+V`, or side by side with `Ctrl+K V`. [16]

- **Works:** the basics, strikethrough, images, tables, and Mermaid (since version 1.121, May 2026). [19]
- **Different:** frontmatter shows as a table. To hide it, change the `markdown.preview.frontMatter` setting.
- **Doesn't work:** checkboxes show as `[ ]`. An extension adds them.

## What to do

1. **For files, write GitHub Flavored Markdown.** Most of it works in GitHub, Obsidian, VS Code, OneDrive, and SharePoint.
2. **In Slack and Teams, watch out for `*`.** One asterisk makes text bold there, and italic in Markdown.
3. **In chat apps, don't type tables.** Put the text in a code block, or send a picture.
4. **Use Mermaid where it's drawn for you,** and export an image for everywhere else.

## References

1. [Keyboard shortcuts and autocomplete](https://support.atlassian.com/confluence-cloud/docs/keyboard-shortcuts-markdown-and-autocomplete) - Atlassian Support
2. [How to insert Markdown text into my Confluence page](https://community.atlassian.com/forums/Confluence-questions/How-to-insert-markdown-text-into-my-Confluence-Page/qaa-p/3037606) - Atlassian Community
3. [Markdown Text 101](https://support.discord.com/hc/en-us/articles/210298617) - Discord Support
4. [Discord](https://www.markdownguide.org/tools/discord/) - Markdown Guide
5. [Keyboard shortcuts](https://www.notion.com/help/keyboard-shortcuts) - Notion Help
6. [Notion](https://www.markdownguide.org/tools/notion/) - Markdown Guide
7. [Obsidian Flavored Markdown](https://obsidian.md/help/obsidian-flavored-markdown) - Obsidian Help
8. [Reddit-flavored Markdown](https://reddit.rtrace.io/wiki/markdown) - Copy of Reddit's wiki
9. [Reddit](https://www.markdownguide.org/tools/reddit/) - Markdown Guide
10. [SharePoint Markdown File Support](https://sharemaster.io/tools/sharepoint-markdown-file-support-reference) - ShareMaster
11. [Use the Markdown web part](https://support.microsoft.com/en-us/sharepoint/sites-pages/use-the-markdown-web-part) - Microsoft Support
12. [Format your messages in Slack with markup](https://slack.com/help/articles/360039953113-Use-markup-to-format-your-messages) - Slack Help
13. [Format your messages](https://slack.com/intl/en-sg/help/articles/202288908-Format-your-messages) - Slack Help
14. [Slack](https://www.markdownguide.org/tools/slack/) - Markdown Guide
15. [Use Markdown formatting in Microsoft Teams](https://support.microsoft.com/en-US/teams/chat/use-markdown-formatting-in-microsoft-teams) - Microsoft Support
16. [Markdown in Visual Studio Code](https://code.visualstudio.com/docs/languages/markdown) - VS Code docs
17. [Introducing Markdown support in SharePoint and OneDrive](https://techcommunity.microsoft.com/blog/onedriveblog/introducing-markdown-support-in-sharepoint-and-onedrive/4512174) - Post, Microsoft OneDrive Blog, 2026
18. [Native Markdown editing now in OneDrive and SharePoint](https://office-watch.com/2026/markdown-editing-onedrive-sharepoint/) - Article, Office Watch, 2026-05-19
19. [Visual Studio Code 1.121](https://code.visualstudio.com/updates/v1_121) - Release notes, 2026-05-20
20. [Embed Mermaid in Notion](https://dev.to/levi_liu/embed-mermaid-in-notion-the-4-working-approaches-in-2026-257f) - Post, DEV Community, 2026-05-26
21. [MC1423113: Create, view, and edit Markdown files in OneDrive mobile](https://mc.merill.net/message/MC1423113) - Microsoft 365 Message Center, 2026-07-10
22. [What I missed: Markdown in OneDrive and SharePoint](https://www.noteapps.ca/what-i-missed-markdown-in-onedrive-and-sharepoint/) - Article, NoteApps.ca, 2026-08-16
