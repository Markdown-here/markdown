---
type: Readme
---

# References

Curated, well-formed, AI-friendly references. **One Markdown file per entry**, using [HAL_md](https://github.com/thephm/hal_md)-style templates, so entries can move between this site and an Obsidian vault.

| Section | Folder | Template | Generated list |
|:---|:---|:---|:---|
| Resources | [`resources/`](resources/) | [Resource.md](../templates/Resource.md) | [resources.md](resources.md) |
| Tools | [`tools/`](tools/) | [Tool.md](../templates/Tool.md) | [tools.md](tools.md) |
| People | [`people/`](people/) | [Person.md](../templates/Person.md) | [people.md](people.md) |
| Organizations | [`organizations/`](organizations/) | [Organization.md](../templates/Organization.md) | [organizations.md](organizations.md) |

Not yet triaged: [inbox.md](inbox.md).

Everything is also exported to [`references.json`](references.json) for AI agents and the site.

## Unique ID and deep link

- The **`slug`** is the unique ID: lowercase, hyphenated, and the same as the filename (`pandoc` → `tools/pandoc.md`).
- The **ID** is `<section>/<slug>`, e.g. `tools/pandoc`. That's the deep link in the repo, and it'll be the site URL (`/tools/pandoc`).
- **Slugs are permanent.** Never rename or reuse one. To deprecate an entry, set `state: deprecated` and keep the file.
- Cross-references use slugs: `people: [john-macfarlane]`, `organizations: [commonmark]`. The build fails if a slug doesn't exist.
- Every entry with `people:` also has a `## People` section, after `## References`, with one line per person and their role, like `- [Kev Quirk](../people/kev-quirk.md) - creator`. Use a role the sources support (author, creator, maintainer, editor) or leave it off. The site shows people there, not in the box under the title.
- Likewise, every entry with `organizations:` has a `## Organizations` section, after `## People` (or `## References`), like `- [Microsoft](../organizations/microsoft.md) - maker`. Roles: publisher, maker, maintainer, founder, and so on, only where the sources support them.
- Each line under `## Products` on a person or organization ends with what the work is, using its `type`, like `- [How Markdown Took Over the World](../resources/how-markdown-took-over-the-world.md) - Article`. A short description can follow, as in `- App, with Brett Terpstra`.

## Common fields

| Field | Required | Notes |
|:---|:---|:---|
| `type` | yes | First property, per HAL_md's OKF convention. Resources: `Resource`, `Book`, `Article`, `Post`, `Video`, `Technology`. Tools: `App`, `Technology`, `Service`. Plus `Person` and `Organization` |
| `slug` | yes | Unique ID, matches the filename |
| `title` | yes* | Display name (*people use `first_name` + `last_name`) |
| `url` | yes* | Canonical link (*optional for `Person` and `Book`) |
| `state` | yes | See states below |
| `source` | no | Where it came from: `personal use`, `c:\notes`, a slug like `people/john-gruber`, or a URL. Leave it out if none of those fit |
| `added` | yes | `YYYY-MM-DD` |
| `updated` | no | `YYYY-MM-DD` of the last meaningful change |
| `tags` | no | List, without `#`. Obsidian shows them as `#tags` |
| `best_for` | yes* | *Resources only. What the entry is best for, which sets its group on the Resources page: `spec` (canonical specs, and references built on them), `authoring` (practical help writing Markdown: guides, cheat sheets, tutorials, style guides), `history` (where Markdown came from and why it works the way it does), or `directory` (tool lists, communities, related formats). `directory` entries close the page as a short list of links, not cards |
| `github_id`, `linkedin_id`, `x_id`, `instagram_id`, `bsky_id`, `youtube_id`, `facebook_id`, `reddit_id` | no | People and organizations. Just the handle: `github_id: mattcone`, `bsky_id: ben.balter.com`, `youtube_id: someone` (no `@`), `reddit_id: r/Markdown` or `u/someone`. `linkedin_id` can also be a path, like `showcase/vs-code`. The site shows each as an icon and name in the box under the title |
| `gitlab`, `discord`, `slack`, `vcard`, `mastodon`, `threads`, `tiktok`, `twitch`, `medium`, `lastfm`, `orcid`, `patreon`, `opencollective`, `pixelfed`, `signal`, `telegram`, `matrix`, `fluxer`, `bilibili`, `soundcloud`, `devto`, `qiita`, `zenn`, `pling`, `researchgate`, `producthunt`, `hackernews`, `kofi`, `buymeacoffee`, `fivehundredpx` | no | Full URLs: a GitLab profile or repo on any GitLab host (`https://gitlab.gnome.org/somas`), a Discord invite (`https://discord.gg/...`), a Slack invite (`https://join.slack.com/t/...` or `https://workspace.slack.com/join/shared_invite/...`), a `.vcf` file, a Mastodon profile (`https://fosstodon.org/@kev`), a Threads profile (`https://www.threads.net/@zengobi`), a Patreon page (`https://www.patreon.com/cw/webdevsimplified`), an Open Collective page (`https://opencollective.com/unified`), a TikTok profile (`https://www.tiktok.com/@vscode`), a Twitch channel (`https://www.twitch.tv/tallguyjenks`), a Medium profile (`https://medium.com/@tallguyjenks` or `https://a2nb.medium.com/`), a Last.fm profile (`https://www.last.fm/user/TobiasBerg`), an ORCID record (`https://orcid.org/0000-0002-9604-3069`), a Pixelfed profile (`https://pixelfed.social/ttscoff`), a `signal.me` link, a `t.me` link, a `matrix.to` room link (`https://matrix.to/#/#helixnotes:matrix.arkhost.com`), a Fluxer community invite on any host, a Bilibili space (`https://space.bilibili.com/54262925`), a SoundCloud profile (`https://soundcloud.com/technicallytrue`), a DEV profile (`https://dev.to/a2nof`), a Qiita profile (`https://qiita.com/m-naoki-m`), a Zenn profile (`https://zenn.dev/m_naoki_m`), a Pling profile (`https://www.pling.com/u/a2-n`), a ResearchGate profile (`https://www.researchgate.net/profile/Benny-Nielsen`), a Product Hunt profile or product (`https://www.producthunt.com/@marek_vybiral`), a Hacker News user (`https://news.ycombinator.com/user?id=SiNTEx`), a Ko-fi page (`https://ko-fi.com/alecdotdev`), a Buy Me a Coffee page (`https://buymeacoffee.com/h3pdesign`), a 500px profile (`https://500px.com/p/h3p`). Shown the same way |
| `image` | no | People only. Our own copy of a photo the person publishes, like `/media/people/bob-german.jpg`. To add one, paste the photo's web address here and run `python scripts/cache_images.py <slug>` (needs Pillow): it saves the photo in `media/people/` and fills in the path. The check fails if a photo is still on another site. Shown as a tall rectangle (4:5) at the top of the box, so the sides of a square photo are trimmed a little |
| `initials` | no | For a person with no photo or a tool with no logo: up to 3 letters, like `AGB`. Shown in a box in the picture's spot on their page and on cards. Tools without it get 2 or 3 letters from the name on their own (`SearchLink` is SL, `signal_jsonl_md` is SJM), so only set it to change those. People without it get their first and last initials, on cards only |
| `email` | no | A plain address, like `office@marespopa.com`. Shown as a mail link in the box, so only use an address the person or organization publishes |
| `featured` | no | People, organizations, tools, and resources. `yes` or `no`, default `no`. A featured entry gets a green star beside its name in the left-hand list, on its card, and on its own page. On wide screens, its list page shows it in the right-hand column, and its card sits in its usual place. On phones and narrow windows, which don't have that column, it comes first on the list page: in a Featured group on Tools and Resources. The JSON has it as `true` or `false` |
| `reviewed` | no | Tools only. `yes` or `no`, default `no`. `yes` means the tool has a review on [NoteApps.ca](https://www.noteapps.ca/), linked in its References. Being listed doesn't mean a tool was reviewed. On the site, the Tools filter has a "reviewed" button that shows only these |
| `card` | no | Plain text for the entry's card on list and tag pages, in place of the first sentence of its Summary or Bio. **People and organizations need one**, unless they're featured. Tools and resources need one when that first sentence doesn't fit 2 lines: see [Card text](#card-text) |
| `tagline` | no | A few words about a featured entry, like `Pandoc, CommonMark`. Not shown on the site now: the right-hand column lists names only |
| `featured_order` | no | Featured people and organizations only. Their place among the featured names in the list page's right-hand column, and at the top of the page on phones: `1` comes first. Entries without one come after, by name |
| `appstore_rating` | no | Tools only. The Apple App Store star rating out of 5, like `4.0`. Shown in the box as "4.0*", to the right of the App Store link. A tool's first App Store link shows in the box even without a rating |
| `playstore_rating` | no | Tools only. The Google Play star rating out of 5, like `3.7`. Shown in the box as "3.7*", to the right of the Play Store link. For either store, the link is `url` or the first link to that store on the page; with no link, the box shows "Play Store: 3.7*" |

Each template also keeps its HAL_md-specific fields (`organizations`, `people`, `integrations`, `skills`, and so on) and body sections (`## Summary`, `## Bio`, `## References`, `## Positions`, and so on).

## Card text

On the People, Organizations, Tools, and Resources pages, each card has a picture (or the initials), the name, 2 lines of text, and the first 3 tags. If there are more, a count like `+3` follows them, and the entry's page shows them all.

- Fit 2 lines, so everything lines up: aim for 52 characters. `build_references.py` stops with an error if the text is over 70.
- Featured entries can run longer.
- One short sentence. Use only facts already in the entry. The Bio or Summary stays as it is.
- **People and organizations** need a `card`. Say what they did for Markdown, not what their job is now. Start with the role and the work, then say what the work is: `Creator of Paste as Markdown, a LibreOffice extension.` For an organization: `Makes Glow, a Markdown reader for the terminal.` Skip the city, employer, and years of experience.
- **Tools and resources** need a `card` only if the first sentence of the Summary is too long. Say what it is and the one thing that sets it apart: `Mac Markdown editor that feels like TextEdit.` Skip who made it and the list of features.

## States

| State | Meaning |
|:---|:---|
| `draft` | Captured, not ready to show on the site |
| `active` | Current, and shown on the site |
| `watch` | Interesting, keeping an eye on it |
| `stale` | Unmaintained or outdated, kept for context |
| `broken` | Link is dead, needs attention |
| `deprecated` | No longer recommended, hidden from lists; slug kept forever |

## Tag vocabulary

The tag filter on the site shows these in groups on wide screens. When you add a new tag here, add it to `GROUPS` in [tag-filter.html](../site/layouts/_partials/tag-filter.html) too, or it shows under Topic.

- **Platform:** `windows` `macos` `linux` `ios` `ipados` `android` `chromeos` `web` `cli`
- **Kind (tools):** `tool` (always) `editor` `notes` `wiki` (runs or builds a wiki, like Docmost; use it in place of `notes`) `converter` `linter` `renderer` `static-site` `diagram` `slides` `library` (code you build into your own app) `parser` (reads Markdown so other code can render or change it; usually goes with `library`)
- **Resource type:** `spec` `guide` `course` (a set of lessons you work through, not a single video or article; also listed on the [Courses](https://markdown.here/courses/) page) `tutorial` `cheatsheet` `video` `book` `article` `ai` `service` (a hosted site you use, like JotBird)
- **People:** `founder` (started a company or organization) `developer` (builds software) `writer` (writes, teaches, or makes videos, beyond a personal blog on the side) `maintainer` (keeps a project running, their own or one they took over, or is on its core team) `researcher` (works in research or at a university) `designer`. Use every one that the entry backs up, and leave `tags` empty when none fits.
- **Organizations:** what it is: `indie` (a small or independent software maker, down to one person) `company` (any other business) `nonprofit` `community` (people who build something together, like CommonMark) `education` (universities, research labs, teaching) `publisher` (magazines, sites, and channels). Add `open-source` when that is a main part of what it does, and a platform tag when its entry says it makes apps mainly for that platform.
- **Language (tools):** what it's written in, like `javascript` `python` `rust`. Use `typescript` when GitHub shows its repository as more than 55% TypeScript.
- **Cost:** `free` `paid` `freemium` `open-source`
- **Use:** `offline` (works without an internet connection)
- **Status:** `eol` (end of life: its own site or repository says it's discontinued, archived, or no longer maintained). The site shows it in red, and lists tools with it under Graveyard at the bottom of the Tools page.
  `stale` (no release, commit, or site update in 2 years or more, with no word that it's ended). Goes with `state: stale`. The site shows it in yellow, and lists tools with it under Stale, just above Graveyard. Use `eol` instead when the maker says it's over, not both. Whichever it is goes first in `tags`, so it shows first on the card.

## Adding an entry

1. Copy the template from [`templates/`](../templates/) into the right folder as `<slug>.md`.
2. Fill in the frontmatter and body.
3. Run the build script, which checks every entry and regenerates the lists and JSON:

   ```bash
   python scripts/build_references.py
   ```

A GitHub Action runs `--check` on every push, so broken entries and out-of-date lists fail the build. Another Action checks every link on each push to `main` and weekly, so dead links show up as a failed run; mark those entries `state: broken`.

## Books

Books use `type: Book` and the `book` tag, using [Book.md](../templates/Book.md):

- `people` lists the authors' slugs, `organizations` the publisher's. (In a HAL_md vault, book notes put the author in `slug`; here `slug` is always the entry's own ID.)
- `read` is the date you finished it (`YYYY-MM-DD`), `rating` is 1–5, `format` is `ebook`, `print`, or `audio`.
- Your notes go in the body: **Summary**, **Quotes**, and **Notes** at the bottom.

## Editing in Obsidian

This repo works as an Obsidian vault, or as a folder inside your vault.

- **Settings → Files and links:** turn off **Use [[Wikilinks]]**, and set **New link format** to **Relative path to file**. Links then work on GitHub and on the site too.
- **Settings → Templates:** point the template folder at `templates/`.
- Run the build script before committing, or let the GitHub Action tell you what to fix.

## Style

- Left-align table columns (`|:---|`). Center a column only when its content is centered.
