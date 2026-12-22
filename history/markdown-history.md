---
type: Reference
width: full
---

# Markdown history

> **Work in progress.**

![Subway map of Markdown's history: the original Perl script in 2004, the implementations that branched from it, and the CommonMark line from 2014](../media/markdown-subway.svg "expand")

## CommonMark history

### Before 2004: email, atx, and Textile

Plain-text email had no bold or italics, so people wrapped words in asterisks and underscores, started lists with dashes, and quoted replies with `>`. Gruber told [Matthew Guay](../references/people/matthew-guay.md) that `*this*` and `_this_` were "extremely common" in 1990s email. Markdown made those habits a format. [18]

- In 2002 [Aaron Swartz](../references/people/aaron-swartz.md) wrote atx: a blank line started a paragraph, hashes made headings, underscores made italics, and asterisks made bold. It had no way to write links yet. [18] [19]
- Also in 2002, Dean Allen released [Textile](../references/resources/textile.md), which aimed for correct typography in HTML. Basecamp used it for formatting. [18]
- Gruber kept asking Allen to change Textile's syntax. Allen told him to put his ideas in his own format, and Gruber and Swartz worked through Markdown's syntax together. [18]

### 2004: Markdown

[John Gruber](../references/people/john-gruber.md) released Markdown on 15 March 2004, with [Aaron Swartz](../references/people/aaron-swartz.md) as his collaborator. It came as a [syntax description](../references/resources/daring-fireball-markdown.md) plus a Perl script, Markdown.pl, that turned Markdown into HTML. [1] [2] Markdown.pl was last updated on 17 December 2004. [2]

### 2004 to 2013: everyone writes their own

The syntax page didn't settle every case, so people who wrote new parsers checked what Markdown.pl did. Markdown.pl had bugs, and the parsers drifted apart. A document could render one way on [GitHub](../references/organizations/github.md) and another way in [Pandoc](../references/tools/pandoc.md), and nobody would notice, because nothing in Markdown is a syntax error. [2]

- [Michel Fortin](../references/people/michel-fortin.md) ported Markdown.pl to PHP as [PHP Markdown](../references/tools/php-markdown.md) in 2004, and added PHP Markdown Extra. [3]
- [Fletcher Penney](../references/people/fletcher-penney.md) started [MultiMarkdown](../references/tools/multimarkdown.md) in 2005 as a change to Markdown.pl. [4]
- [John MacFarlane](../references/people/john-macfarlane.md) released [Pandoc](../references/tools/pandoc.md) 0.1 in August 2006. [5]
- [Vicent Martí](../references/people/vicent-marti.md) built [Sundown](../references/tools/sundown.md) at [GitHub](../references/organizations/github.md) from Natacha Porté's Upskirt parser, and wrapped it for Ruby as [Redcarpet](../references/tools/redcarpet.md) 2.0 in 2011. [6] [7]
- Reddit forked [Sundown](../references/tools/sundown.md) as Snudown. [Vicent Martí](../references/people/vicent-marti.md) wrote its first version, and [Neil Williams](../references/people/neil-williams.md) maintained it. [8]
- In October 2012 [Jeff Atwood](../references/people/jeff-atwood.md)'s essay "The Future of Markdown" warned that sites were "accidentally fragmenting Markdown while popularizing it" and called for a shared spec. [17]

By 2014 there were dozens of implementations, and no test suite to judge them by. [Babelmark](../references/tools/babelmark.md) compares their output side by side. [2]

### 2014: Standard Markdown becomes CommonMark

[David Greenspan](../references/people/david-greenspan.md) of Meteor proposed that Stack Exchange, [GitHub](../references/organizations/github.md), Meteor, Reddit and other busy sites write a Markdown spec together. [9] On 3 September 2014, [Jeff Atwood](../references/people/jeff-atwood.md) announced the result, a spec and test suite called Standard Markdown, mostly written by [John MacFarlane](../references/people/john-macfarlane.md). [9]

[Gruber](../references/people/john-gruber.md) objected to the name and asked for a new one, an apology, and the standardmarkdown.com domain shut down. The next day, 4 September, Atwood apologized and renamed it Common Markdown. When Gruber said no form of "Markdown" in the name was acceptable, it became **[CommonMark](../references/organizations/commonmark.md)**. [10]

The 2014 group came from companies running Markdown at large scale and from people who had written parsers: [2]

- [John MacFarlane](../references/people/john-macfarlane.md), from [Pandoc](../references/tools/pandoc.md)
- [David Greenspan](../references/people/david-greenspan.md), from Meteor
- [Vicent Martí](../references/people/vicent-marti.md), from [GitHub](../references/organizations/github.md)
- [Neil Williams](../references/people/neil-williams.md), from Reddit
- [Benjamin Dumke-von der Ehe](../references/people/benjamin-dumke-von-der-ehe.md), from Stack Overflow and Stack Exchange
- [Jeff Atwood](../references/people/jeff-atwood.md), from Discourse

### The spec and its reference code

- The [CommonMark spec](../references/resources/commonmark-spec.md) comes with two reference implementations: [cmark](../references/tools/cmark.md) in C and commonmark.js in JavaScript. [2] commonmark.js was first published to npm in November 2014. [11]
- The current spec is version 0.31.2, dated 28 January 2024. [12]

### Adoption

- In March 2017 [GitHub](../references/organizations/github.md) published a formal spec for [GitHub Flavored Markdown](../references/resources/gfm-spec.md): [CommonMark](../references/organizations/commonmark.md) plus [GitHub](../references/organizations/github.md)'s extensions, with a C implementation based on [cmark](../references/tools/cmark.md). [Vicent Martí](../references/people/vicent-marti.md) wrote the announcement. [13]
- commonmark.org lists Discourse, [GitHub](../references/organizations/github.md), [GitLab](../references/organizations/gitlab.md), Reddit, Qt, Stack Overflow / Stack Exchange and Swift as adopters. [2]

### Today

[CommonMark](../references/organizations/commonmark.md)'s group is now [John MacFarlane](../references/people/john-macfarlane.md), [Martin Woodward](../references/people/martin-woodward.md) and [Jeff Atwood](../references/people/jeff-atwood.md). [2]

## Markdown implementations

Not all of these follow CommonMark. Each one supports its own dialect.

| Implementation | Who | Language | First release | Dialect | Extras | Status |
|---|---|---|---|---|---|---|
| Markdown.pl | [John Gruber](../references/people/john-gruber.md) | Perl | March 2004 [1] | Original Markdown | None | Last updated December 2004 [2] |
| [PHP Markdown](../references/tools/php-markdown.md) | [Michel Fortin](../references/people/michel-fortin.md) | PHP | 2004 [3] | Markdown, Markdown Extra | Tables, footnotes, special attributes | Version 2.0.0, September 2022 [14] |
| [MultiMarkdown](../references/tools/multimarkdown.md) | [Fletcher Penney](../references/people/fletcher-penney.md) | Perl, then C from version 3 | 2005 [4] | [MultiMarkdown](../references/tools/multimarkdown.md) | Tables, footnotes, citations, metadata | Version 6 updated in 2025, version 7 in progress [4] |
| [Pandoc](../references/tools/pandoc.md) | [John MacFarlane](../references/people/john-macfarlane.md) | Haskell | August 2006 [5] | [Pandoc](../references/tools/pandoc.md) Markdown, [CommonMark](../references/organizations/commonmark.md), GFM and more | Converts to and from dozens of formats | Version 3.14, November 2026 [5] |
| [Sundown](../references/tools/sundown.md) | [Vicent Martí](../references/people/vicent-marti.md), from Natacha Porté's Upskirt | C | 2011, not checked yet | Markdown with extensions | Fenced code, tables, autolinks, strikethrough | Last commit November 2012 [6] |
| [Redcarpet](../references/tools/redcarpet.md) | [Vicent Martí](../references/people/vicent-marti.md); maintained by Robin Dupret and Matt Rogers | Ruby over C | Gem 1.0, March 2011; 2.0 on Sundown, December 2011 [15] | Markdown with extensions | Sundown's extensions | Version 3.6.1, February 2025 [15] |
| Snudown | Reddit; first version by [Vicent Martí](../references/people/vicent-marti.md), maintained by [Neil Williams](../references/people/neil-williams.md) | C, for Python | Not checked yet | Reddit's Markdown | Subreddit and user links | Last commit May 2025 [8] |
| [cmark](../references/tools/cmark.md) | [John MacFarlane](../references/people/john-macfarlane.md), [CommonMark](../references/organizations/commonmark.md) | C | Not checked yet | [CommonMark](../references/organizations/commonmark.md) | None | Version 0.31.2 [16] |
| commonmark.js | [CommonMark](../references/organizations/commonmark.md) | JavaScript | November 2014 [11] | [CommonMark](../references/organizations/commonmark.md) | None | Version 0.31.2 [11] |

## References

1. [Introducing Markdown](https://daringfireball.net/2004/03/introducing_markdown) - Post, Daring Fireball, 2004-03-15
2. <https://commonmark.org/>
3. [PHP Markdown readme](https://github.com/michelf/php-markdown)
4. [A Brief History of MultiMarkdown](https://fletcher.github.io/MultiMarkdown-7/docs/history.html) - Fletcher Penney
5. [Pandoc changelog](https://github.com/jgm/pandoc/blob/main/changelog.md)
6. <https://github.com/vmg/sundown>
7. [Rolling out the Redcarpet](https://github.blog/news-insights/the-library/rolling-out-the-redcarpet/) - Post, GitHub Blog, 2011
8. <https://github.com/reddit/snudown>
9. [Standard Flavored Markdown](https://blog.codinghorror.com/standard-flavored-markdown/) - Post, Coding Horror, 2014-09-03
10. [Standard Markdown is now Common Markdown](https://blog.codinghorror.com/standard-markdown-is-now-common-markdown/) - Post, Coding Horror, 2014-09-04
11. [commonmark on npm](https://www.npmjs.com/package/commonmark)
12. [CommonMark Spec 0.31.2](https://spec.commonmark.org/0.31.2/)
13. [A formal spec for GitHub Flavored Markdown](https://github.blog/news-insights/product-news/a-formal-spec-for-github-flavored-markdown/) - Post, GitHub Blog, 2017-03-14
14. [michelf/php-markdown on Packagist](https://packagist.org/packages/michelf/php-markdown)
15. [redcarpet on RubyGems](https://rubygems.org/gems/redcarpet)
16. <https://github.com/commonmark/cmark>
17. [The Future of Markdown](https://blog.codinghorror.com/the-future-of-markdown/) - Article, Coding Horror, 2012-10-25
18. [The story behind Markdown](https://techinch.com/blog/markdown-history) - Post by [Matthew Guay](../references/people/matthew-guay.md), Techinch, 2026-03-27 (first published on the Capiche blog, 2020-10-22)
19. [atx, the true structured text format](http://www.aaronsw.com/2002/atx/intro) - Aaron Swartz, 2002
