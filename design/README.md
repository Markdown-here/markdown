---
type: Readme
---

# Design

Two Marp themes that share fonts, layout, and the logo. Slides use the dark green-screen theme. Cheat sheets use the light purple-and-amber one, because they get printed.

Both use Asap Condensed for text and headings and Cascadia Code for code. The theme loads Asap Condensed (400, 500, 700, and 400 italic) from Google Fonts, so building needs a network connection. Offline, it falls back to Segoe UI.

| File | What |
|:---|:---|
| [markdown101-terminal.css](markdown101-terminal.css) | The slide theme `markdown101-terminal`: dark slate, with what you type in bright green (#00ED64) and what you get in off-white. It builds on `markdown101` |
| [markdown101.css](markdown101.css) | The [Marp](../references/tools/marp.md) theme `markdown101`: light, purple and amber. Cheat sheets use it. `npm run slides:purple` builds the decks in it too |
| [logo/markdown-here-logo-green.svg](logo/markdown-here-logo-green.svg) | The wordmark for the slides: green mark and dot, off-white text |
| [logo/markdown-here-logo.svg](logo/markdown-here-logo.svg) | The wordmark for light backgrounds: ink text, purple dot |
| [logo/markdown-here-logo-white.svg](logo/markdown-here-logo-white.svg) | The same for purple and dark backgrounds: white text, amber dot |

## Logo

The wordmark is the Markdown mark (M and a down arrow in a rounded box), then "markdown", a larger dot, and "here", set in Asap Condensed Bold with the text converted to paths.

The theme draws it centred at the bottom of every slide and cheat sheet, as the footer's link. In the HTML and PDF it clicks through to that page on markdown.here. The PowerPoint export is made of pictures, so the link doesn't survive there. The build sets each slide's link to its lesson page, like `markdown.here/courses/markdown-101/headings/`. Title and section slides aren't on the site, so they link to the course.

The themes embed the SVGs as data URIs. If you change an SVG, paste the new version into `--logo` or `--logo-white` in the theme file.

## Use it

Start a Markdown file with the block below. For a slide deck, put the same settings under `frontmatter:` in its deck file instead (see [Extending Markdown 101](../course/markdown-101/extending.md)).

```yaml
---
type: Presentation    # or Cheatsheet
marp: true
theme: markdown101-terminal    # markdown101 for a cheat sheet
footer: "Markdown 101 [markdown.here](https://markdown.here/courses/markdown-101/)"
---
```

The footer shows "Markdown 101" on the left. Its link becomes the logo, so the link text isn't shown.

| For | Add | Size |
|:---|:---|:---|
| Slides | `paginate: true` | 16:9 |
| A one-page handout | `size: a4-portrait` and `class: cheatsheet` | A4 portrait, two columns |

Slide classes: `<!-- _class: lead -->` for title and closing slides, `<!-- _class: break -->` for section dividers.

## Preview and export

- **VS Code:** install Marp for VS Code. The repo's [`.vscode/settings.json`](../.vscode/settings.json) registers both themes, so the preview uses them. Export from the Marp button.
- **Command line:** `npm install`, then `npm run build`. HTML, PDF, and PowerPoint files land in `dist/`, which isn't committed. To put them somewhere else, set `OUT_DIR` first.
- **Releases:** GitHub builds everything on each push and publishes a release for each version tag. See [Releases](../docs/building.md#releases).

Always credit the source: the footer links to [markdown.here](https://markdown.here).
