---
type: Guide
---

# The website

[markdown.here](https://markdown.here/) is the course for people learning Markdown. It's built from the files in this repo. Nothing is copied: when you change a slide, a cheat sheet, or a reference, the site changes too. Setting it up the first time is a separate guide: [Website setup](website-setup.md).

The site is for learners only. Course plans, these docs, templates, and everything about building and releasing stay here on GitHub. The site's footer links here for anyone who wants to teach the course or contribute.

## How it works

```mermaid
flowchart LR
    A[You change a .md file] --> B[Push to main]
    B --> C[Website workflow<br>on GitHub]
    C --> D[Hugo builds<br>the pages]
    D --> E[GitHub Pages<br>publishes them]
    E --> F[markdown.here]
```

- **[Hugo](https://gohugo.io/)** is the program that turns Markdown into web pages.
- **[Hextra](https://imfing.github.io/hextra/)** is the theme: the look, the sidebar, search, dark mode, and diagrams.
- **[GitHub Pages](https://docs.github.com/en/pages)** hosts the pages for free.
- **The [Website workflow](../.github/workflows/pages.yml)** runs all of it on every push to `main`. It takes about 2 minutes **(verify)**.

You never edit web pages and you never commit them. The workflow builds them fresh each time.

## What's on the site

| On the site | Built from |
|---|---|
| `/courses/markdown-101/` | The course intro in [`site/content/courses/markdown-101/_index.md`](../site/content/courses/markdown-101/_index.md) |
| `/courses/markdown-101/headings/` and the other lessons | One page per slide in `course/markdown-101/slides/`, in the order of [`deck.yml`](../course/markdown-101/deck.yml) |
| `/courses/markdown-101/exercise-before/`, `exercise-after/` | The exercise files, shown as text to copy |
| `/courses/markdown-101/cheatsheet/` | [`cheatsheet.md`](../course/markdown-101/cheatsheet.md) |
| `/courses/markdown-101-microsoft/…` | The same, from the Microsoft edition's deck, slides, cheat sheet, and Teams recap exercise |
| `/tools/`, `/resources/`, `/people/`, `/organizations/` | Cards built from [`references.json`](../references/references.json): the cached logo from [`media/logos/`](../media/logos/README.md) if there is one, the name, the first sentence of the summary, and the first 3 tags (`+3` means there are 3 more, on the entry's page). Tools and resources are grouped by type. On wide screens the right-hand column lists the names of the featured entries ([`featured-side.html`](../site/layouts/_partials/featured-side.html)), here and on `/courses/`, and their cards sit in their usual places. Narrow screens don't have that column, so featured entries come first there instead. On Tools, People, and Organizations, a [tag filter](../site/layouts/_partials/tag-filter.html) sits above the cards (on wide screens, in the left panel, above the A to Z list): each tag you pick narrows the list, and the picks go in the address, like `/tools/?tag=macos&tag=free`. On Tools, `reviewed` comes first: it shows the tools with `reviewed: yes`, which have a review on NoteApps.ca |
| `/tags/` | Cards too: one per tag with its count. A tag's own page, like `/tags/android/`, lists featured entries first, then the rest, each A to Z. It has the same tag filter once it has 6 or more entries. On wide screens it sits in the left panel, grouped by platform, type, cost, and so on (the groups are listed at the top of the same file) |
| `/courses/` | Our own featured courses first, in the right-hand column on wide screens and under Featured on narrow ones (`featured: true`, `featured_order`, and the `card` text in each course's `_index.md`, which also features them on Resources unless it has `featured_on_resources: false`). More courses has our courses without `featured`, which sit under Practical authoring on Resources, then the [resources](../references/README.md#tag-vocabulary) tagged `course` |
| `/tools/pandoc/` and the other entries | Each entry file in `references/`. In its People, Organizations, and Products sections, a bullet that starts with a link to another entry becomes a small card with the picture, name, and role ([`link-cards.html`](../site/layouts/_partials/link-cards.html)). Citation numbers like `[3]` don't show on the cards, but keep them in the source. Outside links stay bullets. Write plain bullets in the source |
| `/resources/what-works-where/` | [`markdown-support.md`](../microsoft-atlassian/markdown-support.md), listed under Practical authoring on Resources |
| `/history/` | [`markdown-history.md`](../history/markdown-history.md): in the menu as History. The old address, `/wip/`, forwards here (`site/static/wip/index.html`) |
| `/tools/pandoc.md`, `/tools/index.md`, and so on | A plain Markdown copy of every page except the home page and tag pages, for AI tools ([`page-markdown.html`](../site/layouts/_partials/page-markdown.html)). Website-only HTML is taken out and links point at the other copies |
| `/llms.txt` | The index for AI tools: every page with its one-line description, linking to the Markdown copies ([`llms.txt`](../site/layouts/llms.txt)) |
| `/` | The home page in [`site/content/_index.md`](../site/content/_index.md). "Recently added" is the newest 5 tools and resources by their `added` date ([`recently-added.html`](../site/layouts/_shortcodes/recently-added.html)), so there's nothing to update by hand. Its card counts and total come from the published entries ([`ref-stats.html`](../site/layouts/_partials/ref-stats.html)) |

**Not on the site:** the course plans (`course/markdown-101/README.md`, `editions/microsoft.md`), `extending.md`, `docs/`, `RELEASING.md`, `references/README.md`, `inbox.md`, `templates/`, and the rest of `microsoft-atlassian/`. Links to them from the site open them on GitHub.

**Slides left out of the lessons:** slides marked `<!-- _class: lead -->` (title, closing) or `<!-- _class: break -->` (section dividers) are for live sessions. Speaker notes (`<!-- ... -->`) are left out too.

**Reference entry pages:** tags sit under the title, then the entry's link with its icon (GitHub, LinkedIn and so on, or a globe), then a facts box with people, organizations, profiles, and work. The type (App, Book, and so on) is in the breadcrumb, like Tools > Apps > Haptic.

**Reference entries left out:** entries with `state: draft`, `broken`, or `deprecated`. The list is `hideStates` in [`hugo.yaml`](../hugo.yaml).

**Sections left out:** none. Every section shows, `## Notes` included, so write notes that are fine for learners to read. To hide a section again, list it under `hideSections` in `hugo.yaml`, like `hideSections: [Notes]`.

**URLs are permanent**, like slugs and slide IDs. Renaming a file changes its URL and breaks every link to it from other sites.

## Which file does what

| File | What it does | How often you touch it |
|---|---|---|
| Slides, cheat sheets, exercises, references | The content | All the time |
| `deck.yml` and `microsoft-deck.yml` | The order of the lessons, same as for the slides | When you add or move a slide |
| [`hugo.yaml`](../hugo.yaml) | Settings: the courses, which other files become pages, the menu, titles and order | When you add a course or a section |
| [`site/content/`](../site/content/) | Pages that exist only on the site: home, the Courses list, each course's intro and downloads | When a course's intro or downloads change |
| [`site/content/_content.gotmpl`](../site/content/_content.gotmpl) | The template that turns repo files into pages | Almost never |
| [`site/layouts/`](../site/layouts/) | The other templates: links, images, the download box, the footer | Almost never |
| [`site/assets/css/custom.css`](../site/assets/css/custom.css) | Colors and small style fixes | Almost never |
| [`tool-image.html`](../site/layouts/_partials/tool-image.html) | Draws each tool's preview image, the picture people see when its link is shared. It uses the entry's logo, card text, makers, and tags, so there's nothing to fill in. Fonts and background are in `site/assets/`. X gets its own copy without the cost tags (`twitter_cards.html`), because it prints the page title over them. If a local preview shows an old picture after you edit an entry, delete the `.hugo-resources` folder; the live site always draws new ones | Almost never |
| [`site/static/`](../site/static/) | The browser tab icon (`favicon.*`), the phone home screen icons, and the preview image for shared links, except tools | Almost never |
| [`go.mod`](../go.mod) | Which version of the Hextra theme to use | When you upgrade it |
| [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) | Builds, checks, and publishes. Also sets the Hugo version | When you upgrade Hugo |

## Change something

### Edit a lesson

Edit the slide file and push. The slide's `## heading` is the lesson's title. Everything else on the slide is the lesson, except speaker notes.

- Link to other files the same way you do for GitHub: `[Pandoc](../../../references/tools/pandoc.md)`. The site turns that into `/tools/pandoc/`. A link to a file that isn't on the site opens it on GitHub.
- A link to a `.md` file that doesn't exist stops the build, so a typo can't reach the site.

### The "Try it" box

Every `markdown` code block in the core Markdown 101 slides gets a "Try it" button on the site. It turns the example into a text box, and the "You get" pane follows what you type. There's nothing to add to the slide. An example that links to a picture in an `images/` folder has no button, because the site doesn't have that picture.

The script is [`try-it.js`](../site/assets/js/try-it.js). It uses [markdown-it](../references/tools/markdown-it.md), saved in `site/assets/js/vendor/`. To upgrade it, run `npm pack markdown-it`, and replace everything after the license comment in our copy with `dist/browser/markdown-it.umd.min.js`. Markdown 201 doesn't have the button: markdown-it on its own doesn't draw callouts, footnotes, or Mermaid.

### Add, move, or drop a lesson

Change the deck, as you would for the slides (see [Extending Markdown 101](../course/markdown-101/extending.md)). The website follows the deck: a new slide becomes a new lesson in the same place, and a removed slide disappears from the site.

### Edit the cheat sheet, an exercise, or a reference

Edit the file and push. Page titles come from the first `# heading`. For references, run `python scripts/build_references.py` as usual (see [Adding an entry](../references/README.md#adding-an-entry)). A new entry gets its own page, like `/tools/pandoc/`, and shows up in the list, its tag pages, and search once its state is `active`, `watch`, or `stale`.

### Make a diagram expandable

Give the image the title `expand`, like `![Subway map](../media/markdown-subway.svg "expand")`. The site shows it at full column width with a full-screen button in its top right corner.

### Make a timeline

Put `<!-- timeline -->` and `<!-- /timeline -->` around part of a page, each on its own line with a blank line before and after. The site draws a line down the left side. Bullets that start with a bold date and a colon, like `- **Mar 2008:** GitHub started...`, become dots on it. On GitHub it stays a normal list. The [Markdown history](../history/markdown-history.md) uses it.

### Change "Not sure? Start here"

It's `startHere` in `hugo.yaml`, keyed by the list's folder (`tools`). The line is closed until someone clicks it. Change the text, the link's words, or where it goes. Remove the entry to remove the line.

### Count visitors

The site can count page views with [GoatCounter](https://www.goatcounter.com/), which is free for reasonable public use and says it needs no cookies. It's off until you give it a site code.

1. Sign up at [goatcounter.com](https://www.goatcounter.com/signup) and pick a code. Visitors can see the code in the page source, so don't use a private name.
2. In `hugo.yaml`, set `goatcounter: yourcode` under `params`, and push.
3. Open `https://yourcode.goatcounter.com` to see the counts. Check in its settings who else can see them.

To stop counting, set it back to `""`. Local previews with `hugo server` aren't counted.

### Make a yes/no table

Put `<!-- yes-no -->` and `<!-- /yes-no -->` around a table, each on its own line with a blank line before and after. Write the answers as `**Yes**`, `*Partly*`, and `No`. The site centers every column but the first and colors the answers. [What works where](../microsoft-atlassian/markdown-support.md) uses it.

### Put a page in a set place, or give it another title

Under `pages` in `hugo.yaml`, keyed by the file's repo path:

```yaml
  pages:
    course/markdown-101/exercise-before.md: { title: "Example: before", after: exercise, order: 1 }
    course/markdown-101/cheatsheet.md: { weight: 100000 }
```

- `title` replaces the `# heading`. The exercises need this, because their heading is the meeting's name.
- `after: exercise` puts the page right after the `exercise` lesson. `order` sorts pages that follow the same lesson.
- `weight` sets a place directly: lessons are 10, 20, 30, and so on, so `100000` means last. In a reference section, `weight: 1` puts a page first.
- `list: resources` with a `summary` pins a page to the top of that reference list. On Resources, `best_for` (such as `authoring`) puts it in that group among the entries instead, which is where "What works where" sits. Add `featured: true` as well to give it a green star and feature it.

### Add a course

1. Make its deck, as for the slides.
2. Add it under `courses` in `hugo.yaml`, like `- { deck: course/markdown-201/deck.yml, path: courses/markdown-201 }`.
3. Copy `site/content/courses/markdown-101/` to `site/content/courses/markdown-201/` and change the intro text, the downloads, and the first lesson's link.
4. In that new `_index.md`, set `card` (its text on the Courses page). To feature it, add `featured: true` and `featured_order` (its place there). That features it on Resources too; `featured_on_resources: false` keeps it under Practical authoring there.
5. To add its cheat sheet or exercises, add lines under `sources` in `hugo.yaml`, the way Markdown 101's are.

### Add another file or folder to the site

Add a line under `sources` in `hugo.yaml`, like `- { from: guides/, to: guides/ }`. A file mapped to `<folder>/README.md` becomes that folder's main page. To add it to the top menu, add a line under `menu: main:`, like `- { name: Guides, pageRef: /guides, weight: 4 }`.

## Preview on your computer

You don't have to: the workflow checks every push. But a preview shows your change in a second, before anyone else sees it.

### One-time setup on Windows

Open **Terminal** (or PowerShell) and install three programs:

```bat
winget install Hugo.Hugo.Extended
```

```bat
winget install GoLang.Go
```

```bat
winget install Git.Git
```

Close the terminal and open a new one, so it finds them. Check with `hugo version`: it should say `extended`. Hugo needs Go to download the theme.

### One-time setup on Android (Termux)

```bash
pkg install hugo golang git
```

Check with `hugo version`. **(verify)** that Termux's Hugo says `extended`.

### Preview

From the repo folder:

```bash
hugo server
```

Open <http://localhost:1313/> in your browser. Leave the command running: when you save a file, the page reloads by itself. Stop it with **Ctrl+C** when you're done.

The first run downloads the theme, so it needs internet access.

## Publish

Push to `main`. That's all.

1. On GitHub, open **Actions › Website**. A run appears within a minute.
2. When it turns green, the change is live. Refresh [markdown.here](https://markdown.here/).

If it turns red, open the run and click the step with the red X. The table below covers the usual causes.

Pull requests run the same build and checks, but don't publish.

## Downloads

Each course's intro page links to its slides and cheat sheet on the [latest release](https://github.com/Markdown-here/markdown/releases/latest). The [Course workflow](../.github/workflows/course.yml) builds them when you tag a version (see [Release a version](../RELEASING.md)). Until the first version is tagged, the download links don't work. The list of files is in each course's `_index.md` in `site/content/courses/`.

## Upgrade

**Hugo:** change `HUGO_VERSION` in [`pages.yml`](../.github/workflows/pages.yml) to the new version from [Hugo releases](https://github.com/gohugoio/hugo/releases). Update Hugo on your computer too (`winget upgrade Hugo.Hugo.Extended`).

**Hextra:** check its [release notes](https://github.com/imfing/hextra/releases) first, then:

```bash
hugo mod get github.com/imfing/hextra@v0.14.0
```

```bash
hugo mod tidy
```

Then preview the site, and commit `go.mod` and `go.sum`. Our copied templates, `site/layouts/single.html` and `list.html`, come from Hextra's `layouts/docs/`, and `site/layouts/_partials/utils/page-description.html` from the same file in Hextra. If a new Hextra version changes those, copy them again.

## Something broke

| Symptom | Cause | Fix |
|---|---|---|
| Build fails with `link "..." points at ..., which doesn't exist` | A link to a `.md` file has a typo, or the file was moved | Fix the link in the file the message names |
| Build fails with `points outside the repo` | Too many `../` in a link | Count the folders again |
| Build fails with `slide "..." not found` or `can't insert next to` | The deck names a slide that doesn't exist | Fix the deck. `python scripts/build_deck.py <deck> --check` gives the same error |
| Build fails with `isn't a lesson in` | An `after:` in `hugo.yaml` names a slide that isn't in that course | Fix the slide ID |
| Build fails at **Check the reference lists are up to date** | A reference changed but the lists weren't regenerated | `python scripts/build_references.py`, commit, push |
| Build fails at **Check links inside the website** | A link in `site/` points at a page that doesn't exist | Fix the path it prints |
| Build fails at **Get the site address** | GitHub Pages isn't turned on yet | Follow [Website setup](website-setup.md) |
| A new slide doesn't show up as a lesson | It isn't in the deck, or it's marked `_class: lead` or `break` | Add it to the deck, or remove the class |
| A new reference doesn't show up | Its state is `draft`, `broken`, or `deprecated` | Set `state: active` when it's ready |
| A page has the wrong title | The title comes from the first heading | Change the heading, or set `title` under `pages` in `hugo.yaml` |
| `hugo server` says `module "github.com/imfing/hextra" not found` | Go isn't installed, or no internet | Install Go, then try again online |
| `hugo server` says it needs the extended version | You installed plain Hugo | Install `Hugo.Hugo.Extended` |
| Download links give "Not Found" | No version has been released yet | Tag one: [Release a version](../RELEASING.md) |
| The site shows an old version | The browser cached it, or the run is still going | Wait for the green run, then hard-refresh (**Ctrl+F5**) |
