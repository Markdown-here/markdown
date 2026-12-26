---
type: Reference
width: full
---

# Markdown history

![Subway map of Markdown's history: the original Perl script in 2004, the implementations that branched from it, GitHub Flavored Markdown from 2009, and the CommonMark line from 2014](../media/markdown-subway.svg "expand")

## CommonMark history

<!-- timeline -->

### Before 2004: email, atx, and Textile

Plain-text email had no bold or italics, so people wrapped words in asterisks and underscores, started lists with dashes, and quoted replies with `>`. Gruber told [Matthew Guay](../references/people/matthew-guay.md) that `*this*` and `_this_` were "extremely common" in 1990s email. Markdown made those habits a format. [18]

- **2002:** [Aaron Swartz](../references/people/aaron-swartz.md) wrote atx: a blank line started a paragraph, hashes made headings, underscores made italics, and asterisks made bold. It had no way to write links yet. [18] [19]
- **2002:** Dean Allen released [Textile](../references/resources/textile.md), which aimed for correct typography in HTML. Basecamp used it for formatting. Gruber kept asking Allen to change Textile's syntax. Allen told him to put his ideas in his own format, and Gruber and Swartz worked through Markdown's syntax together. [18]

### 2004: Markdown

- **Mar 2004:** [John Gruber](../references/people/john-gruber.md) released Markdown on March 15, with [Aaron Swartz](../references/people/aaron-swartz.md) as his collaborator. It came as a [syntax description](../references/resources/daring-fireball-markdown.md) plus a Perl script, Markdown.pl, that turned Markdown into HTML. [1] [2]
- **Dec 2004:** Markdown.pl got its last update on December 17. [2]

### 2004 to 2013: everyone writes their own

The syntax page didn't settle every case, so people who wrote new parsers checked what Markdown.pl did. Markdown.pl had bugs, and the parsers drifted apart. A document could render one way on [GitHub](../references/organizations/github.md) and another way in [Pandoc](../references/tools/pandoc.md), and nobody would notice, because nothing in Markdown is a syntax error. [2]

- **2004:** [Michel Fortin](../references/people/michel-fortin.md) ported Markdown.pl to PHP as [PHP Markdown](../references/tools/php-markdown.md), and later added PHP Markdown Extra. [3]
- **2005:** [Fletcher Penney](../references/people/fletcher-penney.md) started [MultiMarkdown](../references/tools/multimarkdown.md) as a change to Markdown.pl. [4]
- **Aug 2006:** [John MacFarlane](../references/people/john-macfarlane.md) released [Pandoc](../references/tools/pandoc.md) 0.1. [5]
- **Mar 2008:** [GitHub](../references/organizations/github.md) started rendering README files written in Markdown or [Textile](../references/resources/textile.md). [20]
- **Apr 2009:** [GitHub](../references/organizations/github.md) moved every comment and message on the site to its own dialect, [GitHub Flavored Markdown](../references/resources/gfm-spec.md). [21]
- **2011:** [Vicent Martí](../references/people/vicent-marti.md) built [Sundown](../references/tools/sundown.md) at [GitHub](../references/organizations/github.md) from [Upskirt](../references/tools/libsoldout.md), a parser by [Natasha Kerensikova](../references/people/natasha-kerensikova.md), and wrapped it for Ruby as [Redcarpet](../references/tools/redcarpet.md) 2.0. [6] [7]
- **Oct 2011:** Reddit put Snudown, its fork of [Sundown](../references/tools/sundown.md), on GitHub. [Vicent Martí](../references/people/vicent-marti.md) wrote its first version, and [Neil Williams](../references/people/neil-williams.md) maintained it. [8]
- **Oct 2012:** [Jeff Atwood](../references/people/jeff-atwood.md)'s essay [The Future of Markdown](https://blog.codinghorror.com/the-future-of-markdown/) warned that sites were "accidentally fragmenting Markdown while popularizing it" and called for a shared spec. [17]
- **Jan 2013:** [GitHub](../references/organizations/github.md) added task lists, `- [ ]` and `- [x]`, to [GitHub Flavored Markdown](../references/resources/gfm-spec.md). [22]

By 2014 there were dozens of implementations, and no test suite to judge them by. [Babelmark](../references/tools/babelmark.md) compares their output side by side. [2]

### 2014: Standard Markdown becomes CommonMark

[Jeff Atwood](../references/people/jeff-atwood.md), co-founder of Stack Overflow, was the driving force behind CommonMark. He had worked on Stack Overflow's Markdown parser, [MarkdownSharp](https://github.com/StackExchange/MarkdownSharp), and had been writing about Markdown's problems since 2009. [9] [28] In late 2012 [David Greenspan](../references/people/david-greenspan.md) of Meteor approached him and proposed that Stack Exchange, [GitHub](../references/organizations/github.md), Meteor, Reddit and other busy sites write a Markdown spec together. [9]

- **Sep 2014:** On September 3 [Jeff Atwood](../references/people/jeff-atwood.md) announced the result, a spec and test suite called Standard Markdown, mostly written by [John MacFarlane](../references/people/john-macfarlane.md). [9]

  [Gruber](../references/people/john-gruber.md) objected to the name and asked for a new one, an apology, and the standardmarkdown.com domain shut down. The next day, September 4, Atwood apologized and renamed it Common Markdown. When Gruber said no form of "Markdown" in the name was acceptable, it became **[CommonMark](../references/organizations/commonmark.md)**. [10]

The 2014 group came from companies running Markdown at large scale and from people who had written parsers: [2]

- [John MacFarlane](../references/people/john-macfarlane.md), from [Pandoc](../references/tools/pandoc.md)
- [David Greenspan](../references/people/david-greenspan.md), from Meteor
- [Vicent Martí](../references/people/vicent-marti.md), from [GitHub](../references/organizations/github.md)
- [Neil Williams](../references/people/neil-williams.md), from Reddit
- [Benjamin Dumke-von der Ehe](../references/people/benjamin-dumke-von-der-ehe.md), from Stack Overflow and Stack Exchange
- [Jeff Atwood](../references/people/jeff-atwood.md), from Discourse

### The spec and its reference code

The [CommonMark spec](../references/resources/commonmark-spec.md) comes with two reference implementations: [cmark](../references/tools/cmark.md) in C and commonmark.js in JavaScript. [2]

- **Nov 2014:** The first version of commonmark.js was published to npm. [11]

### 2016: an official media type

- **Mar 2016:** The IETF published two documents by Sean Leonard. RFC 7763 registered `text/markdown`, the label that tells software a file or message is Markdown. It has an optional `variant` parameter to say which dialect the author meant. [23] RFC 7764 registered names for eight dialects, including [MultiMarkdown](../references/tools/multimarkdown.md), [GitHub Flavored Markdown](../references/resources/gfm-spec.md), [Pandoc](../references/tools/pandoc.md), [CommonMark](../references/organizations/commonmark.md) and PHP Markdown Extra. [24]

### Adoption

- **Mar 2017:** [GitHub](../references/organizations/github.md) published a formal spec for [GitHub Flavored Markdown](../references/resources/gfm-spec.md), which it had used since 2009, five years before CommonMark. The spec is [CommonMark](../references/organizations/commonmark.md) plus [GitHub](../references/organizations/github.md)'s extensions, with a C implementation based on [cmark](../references/tools/cmark.md). [Vicent Martí](../references/people/vicent-marti.md) wrote the announcement. [13]

commonmark.org lists Discourse, [GitHub](../references/organizations/github.md), [GitLab](../references/organizations/gitlab.md), Reddit, Qt, Stack Overflow / Stack Exchange and Swift as adopters. [2]

### 2018: MDX

[MDX](../references/tools/mdx.md) put JSX components inside Markdown, so a page can mix text with interactive parts like charts. John Otander wrote most of the code for the first alpha and version 1. [26]

- **2018:** MDX was announced at the ZEIT Day conference. [25]
- **Apr 2019:** MDX version 1 came out. [25]

### Today

- **Jan 2024:** The current version of the spec, 0.31.2, came out. [12]

[CommonMark](../references/organizations/commonmark.md)'s group is now [John MacFarlane](../references/people/john-macfarlane.md), [Martin Woodward](../references/people/martin-woodward.md) and [Jeff Atwood](../references/people/jeff-atwood.md). [2]

<!-- /timeline -->

## Markdown implementations

Not all of these follow CommonMark. Each one supports its own dialect.

| Implementation | Who | Language | First release | Dialect | Extras | Status |
|---|---|---|---|---|---|---|
| Markdown.pl | [John Gruber](../references/people/john-gruber.md) | Perl | Mar 2004 [1] | Original Markdown | None | Last updated Dec 2004 [2] |
| [PHP Markdown](../references/tools/php-markdown.md) | [Michel Fortin](../references/people/michel-fortin.md) | PHP | 2004 [3] | Markdown, Markdown Extra | Tables, footnotes, special attributes | Version 2.0.0, Sep 2022 [14] |
| [MultiMarkdown](../references/tools/multimarkdown.md) | [Fletcher Penney](../references/people/fletcher-penney.md) | Perl, then C from version 3 | 2005 [4] | [MultiMarkdown](../references/tools/multimarkdown.md) | Tables, footnotes, citations, metadata | Version 6 updated in 2025, version 7 in progress [4] |
| [Pandoc](../references/tools/pandoc.md) | [John MacFarlane](../references/people/john-macfarlane.md) | Haskell | Aug 2006 [5] | [Pandoc](../references/tools/pandoc.md) Markdown, [CommonMark](../references/organizations/commonmark.md), GFM and more | Converts to and from dozens of formats | Version 3.14, Nov 2026 [5] |
| [Sundown](../references/tools/sundown.md) | [Vicent Martí](../references/people/vicent-marti.md), from [Natasha Kerensikova](../references/people/natasha-kerensikova.md)'s [Upskirt](../references/tools/libsoldout.md) | C | On GitHub from Apr 2011 [6] | Markdown with extensions | Fenced code, tables, autolinks, strikethrough | Last commit Nov 2012 [6] |
| [Redcarpet](../references/tools/redcarpet.md) | [Vicent Martí](../references/people/vicent-marti.md); maintained by Robin Dupret and Matt Rogers | Ruby over C | Gem 1.0, Mar 2011; 2.0 on Sundown, Dec 2011 [15] | Markdown with extensions | Sundown's extensions | Version 3.6.1, Feb 2025 [15] |
| Snudown | Reddit; first version by [Vicent Martí](../references/people/vicent-marti.md), maintained by [Neil Williams](../references/people/neil-williams.md) | C, for Python | On GitHub from Oct 2011 [8] | Reddit's Markdown | Subreddit and user links | Last commit May 2025 [8] |
| [cmark](../references/tools/cmark.md) | [John MacFarlane](../references/people/john-macfarlane.md), [CommonMark](../references/organizations/commonmark.md) | C | First commit Jul 2014 [16] | [CommonMark](../references/organizations/commonmark.md) | None | Version 0.31.2 [16] |
| commonmark.js | [CommonMark](../references/organizations/commonmark.md) | JavaScript | Nov 2014 [11] | [CommonMark](../references/organizations/commonmark.md) | None | Version 0.31.2 [11] |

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
20. [Markdown'd, Textile'd Readmes](https://github.blog/news-insights/the-library/markdown-d-textile-d-readmes/) - Post, GitHub Blog, 2008-03-10
21. [GFM Everywhere!](https://github.blog/news-insights/the-library/gfm-everywhere/) - Post by [Tom Preston-Werner](../references/people/tom-preston-werner.md), GitHub Blog, 2009-04-20
22. [Task Lists in GFM: Issues/Pulls, Comments](https://github.blog/news-insights/product-news/task-lists-in-gfm-issues-pulls-comments/) - Post, GitHub Blog, 2013-01-09
23. [RFC 7763: The text/markdown Media Type](https://www.rfc-editor.org/rfc/rfc7763) - Sean Leonard, IETF, Mar 2016
24. [RFC 7764: Guidance on Markdown](https://www.rfc-editor.org/rfc/rfc7764) - Sean Leonard, IETF, Mar 2016
25. [MDX v1](https://mdxjs.com/blog/v1/) - Post by John Otander, MDX, 2019-04-11
26. [About MDX](https://mdxjs.com/community/about/)
27. [History of Markdown](../references/resources/history-of-markdown-converter.md) - Article, Markdown Converter
28. <https://github.com/StackExchange/MarkdownSharp>
