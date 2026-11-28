---
type: Readme
---

# Design

Three Marp themes that share fonts, layout, and the logo. Slides use the dark green-screen theme. Cheat sheets use a light green one, because they get printed. The purple-and-amber original stays as a fallback. The website ([../site/](../site/)) uses the same green-screen colors.

All text uses Asap, including headings. Code uses Cascadia Code. Only the logo uses Asap Condensed, and there the letters are paths, so it needs no font. The themes load Asap (400, 500, 700, and 400 italic) from Google Fonts, so building needs a network connection. Offline, they fall back to Segoe UI. We tried Asap Condensed for text first, but its tight letters made "Learn" read as "Leam". To try condensed headings again, set `--display` in [markdown101.css](markdown101.css) to `'Asap Condensed', var(--sans)`.

| File | What |
|---|---|
| [markdown101-terminal.css](markdown101-terminal.css) | The slide theme `markdown101-terminal`: dark slate, with what you type in bright green (#00ED64) and what you get in off-white |
| [markdown101-print.css](markdown101-print.css) | The cheat sheet theme `markdown101-print`: white page, dark green (#00684A) for text accents, bright green for bars |
| [markdown101.css](markdown101.css) | The base theme `markdown101`, light purple and amber. The other two build on it. `npm run slides:purple` builds the decks in it |
| [logo/markdown-here-logo-green.svg](logo/markdown-here-logo-green.svg) | The wordmark for dark pages: green mark and dot, off-white text. Slides and website |
| [logo/markdown-here-logo-ink-green.svg](logo/markdown-here-logo-ink-green.svg) | The wordmark for light pages: dark text, green mark and dot. Cheat sheets |
| [../site/static/logo.jpg](../site/static/logo.jpg) | The green wordmark on the slide background, 1000×250. Served at `https://markdown.here/logo.jpg`, the web image in the Images lesson |
| [logo/markdown-here-logo.svg](logo/markdown-here-logo.svg) | For the purple theme on light backgrounds: ink text, purple dot |
| [logo/markdown-here-logo-white.svg](logo/markdown-here-logo-white.svg) | For the purple theme on purple backgrounds: white text, amber dot |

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
theme: markdown101-terminal    # markdown101-print for a cheat sheet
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
