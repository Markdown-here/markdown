---
type: Readme
---

# Tool logos

The icons on the site's cards: tools, resources, people, and organizations. Each section has its own folder, and the file name is the entry's slug, like `tools/bear.png`.

- **Where they come from:** only the icon the entry's own website declares (its `apple-touch-icon` or `icon` link), or for a person with a `github_id`, their GitHub profile picture. Nothing from search results or logo sites.
- **None for:** entries hosted on big platforms (GitHub, app stores, Wikipedia, Amazon), sites with no usable icon, and icons that aren't the entry's own (a maker's icon on a tool, a generic WordPress icon). Those cards show no logo.
- **Size:** PNGs are scaled to 128 x 128. SVGs are kept as the site serves them.
- **Trademarks:** the logos belong to their owners. We use them only to identify each entry. If an owner asks, remove the file.

To add one, save it in its section's folder as `<slug>.svg`, `<slug>.png`, or `<slug>.jpg` and note the source below.

- **Background:** logos sit on a white tile so dark marks stay readable. A full app icon (rounded or round, with see-through corners) skips the tile. After adding or replacing a PNG, run `python scripts/logo_shapes.py` to update the list of those icons in `icons.json`, and the list of square logos with their own background color in `filled.json` (used by the preview images). For an SVG app icon, add it to `SVG_ICONS` in that script first. A white logo on a see-through background needs a dark background of its own (the site's `#001e2b`), or it disappears on the tile.
- **Our own pages:** pages pinned to a list, like What works where, show the markdown.here M↓ from `site/markdown-here.svg`.

## Sources

### Tools

| Slug | Source |
|---|---|
| abricotine | <https://avatars.githubusercontent.com/u/7335302?v=4> |
| abyss | <https://abyss.md/apple-touch-icon.png> |
| acreom |  |
| affine |  |
| amplenote |  |
| annexedit | <https://annexedit.com/assets/images/products/annexedit-appicon-basic.png?v=1792064512> |
| anql |  |
| antalogy |  |
| anyslate | <https://AnySlate.io/apple-touch-icon.png> |
| anytype |  |
| apex |  |
| apostrophe |  |
| appflowy | <https://raw.githubusercontent.com/AppFlowy-IO/AppFlowy/main/frontend/resources/flowy_icons/40x/app_logo.svg> |
| apple-notes |  |
| aster |  |
| astro |  |
| atom |  |
| autype | <https://autype.com/apple-touch-icon.png> |
| babelmark |  |
| backstage | <https://github.com/backstage/backstage/blob/master/microsite/static/img/favicon.svg> |
| bbedit |  |
| bear | <https://bear.app/images/website-icons/apple-touch-icon.png> |
| bear-blog |  |
| binderus | <https://www.binderus.com/apple-touch-icon.png> |
| blackbear |  |
| blogbook |  |
| bokuchi | <https://bokuchi.com/favicon.svg> |
| bookstack | <https://raw.githubusercontent.com/BookStackApp/BookStack/HEAD/public/icon.png> |
| breveto |  |
| bundled-notes |  |
| byword |  |
| caliu | <https://caliuapp.com/apple-icon.png?apple-icon.557b9dd5.png> |
| caret |  |
| cirrus | <https://trycirrus.app/apple-icon.png?apple-icon.0pxfvy52dme03.png> |
| clearly | <https://clearly.md/apple-touch-icon.png> |
| cloudconvert |  |
| coffee |  |
| cogito | <https://cogito.md/apple-icon-light.png> |
| collabmd |  |
| composer-md | <https://usecomposer.md/favicon.svg> |
| cordelia |  |
| coteditor | <https://avatars.githubusercontent.com/u/4069840?v=4> |
| criticmarkup |  |
| csv-to-markdown | <https://csvtomarkdown.com/apple-touch-icon.png> |
| curio |  |
| cyberwriter | <https://cyberwriter.app/images/icon.png> |
| dackel | <https://dackelapp.com/assets/dackel-apple-touch-icon-c06fd930.png> |
| daino-notes | <https://www.get-notes.com/favicon.ico> |
| daracms |  |
| daux-io |  |
| deckless | <https://deckless.app/apple-touch-icon.png> |
| deckset |  |
| defuddle | <https://github.com/kepano.png> (Steph Ango's GitHub avatar) |
| devonthink |  |
| devot | <https://github.com/devot-notes/devot/blob/main/src-tauri/icons/128x128@2x.png> |
| diary-bill-farmer |  |
| dillinger | <https://dillinger.io/apple-touch-icon.png> |
| dinkus | <https://dinkus.textualize.io/assets/img/apple-touch-icon.png> |
| divan | <https://divan.lumaform.xyz/apple-touch-icon.png> |
| docmd |  |
| docmost |  |
| docsify |  |
| docusaurus | <https://docusaurus.io/img/docusaurus.png> |
| dodeca | <https://dodeca.bearcove.eu/favicon.634o024e1e41.svg> |
| downright | <https://downright.cc/apple-touch-icon.png> |
| drafting |  |
| drafts |  |
| dumbnote |  |
| dynalist | <https://dynalist.io/assets/icon/android-chrome-192x192.png> |
| echo | <https://github.com/JOYCEQL/Echo/blob/HEAD/docs/images/echo-icon.png> |
| edgeever | <https://github.com/tianma-if/edgeever/blob/main/apps/site/public/favicon.svg> |
| edgemark |  |
| editor-md |  |
| editorial |  |
| editorio | <https://github.com/crnc3vic/editorio/blob/HEAD/docs/assets/icon.png> |
| editxr | <https://editxr.org/editxr.png> |
| edmund | <https://edmund.md/apple-touch-icon.png> |
| effie |  |
| ekphos |  |
| eleventy |  |
| enso |  |
| enwrite |  |
| ephe | <https://github.com/unvalley/ephe/blob/main/public/ephe-192.png> |
| eziwiki |  |
| ferrite |  |
| finis |  |
| flatnotes |  |
| flowershow |  |
| flutter-markdown-editor |  |
| flywrite |  |
| foam | <https://raw.githubusercontent.com/foambubble/foam/main/packages/foam-vscode/assets/icon/FOAM_ICON_256.png> |
| foldnotes |  |
| folra |  |
| formatarc | <https://formatarc.com/apple-icon.png> |
| fountain | <https://fountain.io/wp-content/uploads/2023/05/fountain-sign-164.png> |
| fsnotes |  |
| fullbleed | <https://raw.githubusercontent.com/afomera/fullbleed/HEAD/fullbleed-icon.png> |
| futo-notes | <https://notes.futo.tech/screenshots/icon.svg> |
| ghost | <https://avatars.githubusercontent.com/u/2178663?v=4> |
| gitbook | <https://framerusercontent.com/images/RixubGcwFjRRIx4k36fKy7kV8Y.png> |
| ghostwriter |  |
| github-pages |  |
| gitjournal |  |
| gitwriter |  |
| glance | <https://glance.md/app-icon.png> |
| glimpse |  |
| glow |  |
| glyph |  |
| gnu-emacs |  |
| gollum | <https://avatars.githubusercontent.com/u/3840027?v=4> |
| gramax |  |
| grav | <https://avatars.githubusercontent.com/u/8237355?v=4> |
| hackmd | <https://avatars.githubusercontent.com/u/13574138?v=4> |
| haptic |  |
| header | <https://headernotes.com/assets/header-mark.png> |
| hedgedoc |  |
| helixnotes |  |
| hermesmarkdown | <https://hermesmarkdown.com/apple-icon.png?apple-icon.0j3urgrjkk0jg.png> |
| hexo | <https://hexo.io/icon/apple-touch-icon-152x152.png> |
| hotdog-cms | <https://hotdogcms.org/favicon.svg> |
| hugo |  |
| hydephp |  |
| hyperdeck |  |
| hypermarkdown | <https://hypermarkdown.org/wiki/assets/favicon.svg> |
| ia-writer | <https://static.ia.net/favicon-192.png> |
| inkdrop |  |
| inkio |  |
| inkwell |  |
| interactive-markdown-editor-wds |  |
| jade | <https://raw.githubusercontent.com/ianchitdas/Jade/main/icon.png> |
| jekyll |  |
| joplin |  |
| jotterpad |  |
| kanwas |  |
| karu | <https://karu.day/karu-icon.png> |
| keenwrite | <https://keenwrite.com/images/logo/title.svg> |
| kept | <https://kept.work/static/logo.png> |
| khi |  |
| kiri |  |
| kolada | <https://kolada.app/logo.svg> |
| kosshi | <https://kosshi.app/apple-touch-icon.png> |
| kova | <https://kova.md/assets/apple-touch-icon.png> |
| kuku |  |
| leif |  |
| lembar | <https://github.com/zidniryi/lembar/blob/main/src-tauri/icons/icon.png> |
| lettera |  |
| libreoffice |  |
| librepaper | <https://github.com/LibrePaper/librepaper/blob/main/desktop/icons/icon.png> |
| lobster-js |  |
| localeditor | <https://localeditor.app/assets/localeditor-icon-256.png> |
| locus |  |
| logseq | <https://asset.logseq.com/static/img/logo.png> |
| lumen | <https://lumentodo.com/assets/app-icon.png> |
| lumina | <https://www.luminaeditor.com/apple-icon.png> |
| lydie | <https://lydie.co/apple-touch-icon.png> |
| macdown |  |
| macdown-3000 |  |
| macmd-viewer | <https://macmdviewer.com/apple-icon.png?apple-icon.1k_o43dvpxi3y.png> |
| mailmate |  |
| mardo |  |
| margin | <https://gomargin.app/icon.png> |
| mark-us-down |  |
| marka | <https://marka.webcms.lu/icon.png> |
| marka-md | <https://markamd.vercel.app/mascot/logo.png> |
| markd | <https://github.com/starc007/markd/blob/main/src-tauri/icons/icon.png> |
| markdific |  |
| markdoc |  |
| markdown-all-in-one | <https://raw.githubusercontent.com/yzhang-gh/vscode-markdown/master/images/Markdown-mark.png> |
| markdown-link-assistant |  |
| markdown-mermaid-viewer | <https://mdmermaid.fenglife.xyz/img/apple-touch-icon.png> |
| markdown-mirror | <https://thymer.com/assets/thymer128.png> |
| markdown-monster | <https://markdownmonster.west-wind.com/favicon-192x192.png> |
| markdown-preview | <https://raw.githubusercontent.com/pluk-inc/markdown-preview/HEAD/docs/markdown-logo.svg> |
| markdown-preview-enhanced | <https://raw.githubusercontent.com/shd101wyy/vscode-markdown-preview-enhanced/develop/media/mpe.png> |
| markdowndb |  |
| markdownlint |  |
| markdownmate | <https://markdownmate.homielab.com/assets/app-icon.png?v=2> |
| markdownpaper | <https://markdownpaper.app/icon-180.png> |
| markdownviewer | <https://markdownviewer.ca/apple-icon.png> |
| markjason | <https://markjason.sh/favicon.svg> |
| marked |  |
| marked-ql |  |
| markedit |  |
| markmap |  |
| markmello |  |
| marknote |  |
| markor |  |
| markpad | <https://markpad.sftwr.dev/icon.png> |
| markschrift |  |
| marsedit |  |
| markset | The mark in the <https://www.markset.app/> header, in white |
| marktext | <https://github.com/marktext/marktext/blob/b35418715b83cc1f83b66014a1d12c52886966fb/packages/desktop/build/icons/512x512/marktext.png> |
| markup-editor | <https://storage.ghost.io/c/2f/c4/2fc40fad-901f-42f0-af44-0b89a10cdbe0/content/images/size/w256h256/2026/10/favicon-padded-512.png> |
| markview |  |
| marp | <https://marp.app/apple-touch-icon-180x180.png> |
| marxico | <https://chromewebstore.google.com/detail/marxico/kidnkfckhbdkfgbicccmdggmpgogehop> |
| masscode | <https://github.com/massCodeIO/massCode/blob/main/.github/assets/logo.png> |
| md-studio |  |
| mdash |  |
| mdbook | <https://github.com/rust-lang/mdBook/blob/main/crates/mdbook-html/front-end/images/favicon.svg> |
| mdedit-ai |  |
| mdvedit |  |
| mdviewer | <https://getmd.ma/icon.png> |
| mdx |  |
| memos | <https://usememos.com/brand/apple-touch-icon.png?v=celadon> |
| merge2md |  |
| mentis |  |
| mermaid | <https://mermaid.js.org/favicon.svg> |
| metn |  |
| micromark | <https://github.com/micromark.png> (micromark's GitHub organization) |
| miaoyan | <https://github.com/tw93/MiaoYan/blob/main/Resources/app.icon/Assets/43.png> |
| milkdown | <https://milkdown.dev/apple-touch-icon.png> |
| mote | <https://www.getmote.md/icon.png> |
| mud |  |
| mweb | <https://www.mweb.im/asset/icon_192.png> |
| nextcloud-notes | <https://github.com/nextcloud/android/blob/master/app/src/main/ic_launcher-web.png> |
| nextra |  |
| nimbalyst | <https://nimbalyst.com/apple-touch-icon.png> |
| neon-vision-editor |  |
| nodes | <https://nodes-web.com/favicon.svg> |
| nomo | <https://github.com/nomo-md/nomo/blob/main/assets/128x128.png> |
| nota | <https://nota.md/assets/icon-safari.png> |
| notanic | <https://notanic.com/logoOnWhite.svg> |
| notchpad | <https://notchpad.cashewcrate.com/favicon.svg> |
| noteapps |  |
| notebooks | <https://www.notebooksapp.com/apple-touch-icon.png> |
| notelane | <https://notelane.app/assets/images/apple-touch-icon.png?v=0f4753f7> |
| notemall | <https://github.com/IndieGoodies/Notemall/blob/main/icon.png> |
| notenik |  |
| notepad-plus-plus | <https://notepad-plus-plus.org/apple-touch-icon.png> |
| notepadmd | <https://notepadmd.com/images/NotepadMDIconSmall.p939xj2ajt.png> |
| noteplan | |
| noteshub |  |
| notesme | <https://notesme.cloud/logo.svg> |
| notesnook |  |
| notion |  |
| nuclino |  |
| nvultra | <https://nvultra.com/favicon/apple-icon-180x180.png?ckcachebust=327F396DADDF7E5951B1F9033DD237DC> |
| obsidian | <https://obsidian.md/apple-touch-icon.png> |
| obsidian-web-clipper |  |
| octarine | <https://octarine.app/img/meta/apple-touch-icon.png> |
| openknowledge | <https://openknowledge.ai/marketing-assets/ok-logo.png> |
| openmarkdown | <https://openmarkdown.dev/assets/apple-touch-icon.png> |
| oryx |  |
| otterwiki | <https://otterwiki.com/static/img/otterhead-up-180.png> |
| outl | <https://outl.app/apple-touch-icon.png> |
| outerline |  |
| outline | <https://raw.githubusercontent.com/outline/outline/main/public/images/icon-512.png> |
| pandoc | <https://pandoc.org/pandoc-icon.svg?v=20261007184000> |
| paper | <https://paper.pro/favicon-1024.png> |
| paperling |  |
| pdf-markdown | <https://pdfmarkdown.app/favicon.svg> |
| pelican | <https://github.com/getpelican/pelican/blob/main/docs/_static/pelican-logo.svg> |
| pellet | <https://getpellet.app/favicon.svg> |
| php-markdown |  |
| pilcrowmd |  |
| plainva |  |
| pocket |  |
| pocketmark |  |
| poe | <https://poemd.dev/apple-touch-icon.png> |
| portable-markdown |  |
| pronotes |  |
| python-markdown |  |
| qownnotes | <https://www.qownnotes.org/favicon.png> |
| quarkdown | <https://quarkdown.com/apple-touch-icon.png> |
| quarto |  |
| read-the-docs | <https://about.readthedocs.com/theme/img/apple-touch-icon.png> |
| readdown | <https://heya.studio/readdown/icon.png> |
| recipes | <https://recipesapp.dev/assets/app-icon-256.png> |
| reflect-open | <https://github.com/team-reflect/reflect-open/blob/master/design-system/assets/reflect-app-icon.png> |
| remark-unified | <https://github.com/remarkjs.png> |
| rendermd | <https://www.rendermd.link/icon.png?icon.2qujp74ymy0r1.png> |
| renotes |  |
| reproof |  |
| reveal-js | <https://revealjs.com/images/favicon.svg> |
| rich-markdown-diff |  |
| roam-research |  |
| sarala | <https://sarala.solancer.com/assets/icon-180.png> |
| scratch |  |
| scrivener | <https://www.literatureandlatte.com/wp-content/uploads/2023/05/favicon.svg> |
| shoin |  |
| showdown | <https://avatars.githubusercontent.com/u/2754978?v=4> |
| sidenotes | <https://www.apptorium.com/public/products/sidenotes/icon-700.png> |
| silentnotes | <https://github.com/martinstoeckli/SilentNotes/blob/HEAD/fastlane/metadata/android/en-US/images/icon.png> |
| silverbullet | <https://silverbullet.md/apple-touch-icon.png> |
| silica-editor | <https://github.com/dqhieu/Silica/blob/main/Silica/AppIcon.icon/Assets/flower.png> |
| simple-markdown |  |
| simple-markdown-editor |  |
| simple-markdown-editor-mazze | <https://www.mazzestudios.com/_astro/simple-markdown-editor.B_RzKfqd_NyTfv.webp> |
| simplenote |  |
| siyuan |  |
| skein | <https://www.skeinnotes.app/apple-touch-icon.png> |
| slidev | <https://sli.dev/favicon.png> |
| smolpad | <https://www.smolpad.com/assets/apple-touch-icon.png> |
| solomd | <https://solomd.app/favicon.svg?v=4.11.4> |
| soot | <https://sootsync.com/apple-touch-icon.png> |
| standard-notes |  |
| steelnote |  |
| subethaedit |  |
| sublime-text | <https://www.sublimetext.com/images/icon.png> |
| sumi | <https://apps.apple.com/us/app/sumi-markdown-outliner-notes/id6820425374> |
| supernotes | <https://supernotes.app/icons/icon-512x512.png?v=550124671f228f529f9a4ac5da88675b> |
| swift-markdown-engine | <https://github.com/werk-42/swift-markdown-engine/blob/main/media/logo.png> |
| tablacognita | <https://www.tablacognita.com/favicon.svg> |
| tagspaces |  |
| taio |  |
| tangent-notes | <https://www.tangentnotes.com/favicon.svg> |
| tape | <https://tape.a2n.dev/favicons/apple-touch-icon.png> |
| telescopo | <https://www.telescopo.app/images/apple-touch-icon.png> |
| tevli | <https://tevli.app/art/logo.png> |
| textexpander | <https://textexpander.com/wp-content/themes/textexpander-web/images/icons/apple-touch-icon-180x180.png> |
| texts |  |
| the-markdown-editor | <https://themarkdowneditor.app/> |
| things | <https://culturedcode.com/things/2024-01-20/images/hero-logo-things-io90.png> |
| tine | <https://tine.page/favicon.svg> |
| tiptap | <https://cdn.prod.website-files.com/645a9acecda2e0594fac6126/657b06d9fe0642a8d7efeabc_tiptap_webclip.png> |
| tokyo-notes |  |
| tolaria | <https://tolaria.md/apple-touch-icon.png> |
| traverse |  |
| trilium-notes | <https://github.com/TriliumNext/Trilium/blob/65e74b02b5182a1e76122594ea7f816b903560a7/apps/client/src/assets/icon-color.svg> |
| turndown |  |
| typed | <https://www.mazzestudios.com/_astro/typed.DGG4UOJs_cPl4e.webp> |
| typemill | <https://typemill.net/media/custom/favicon-180x180.png> |
| typen | <https://typen.ink/apple-icon.png> |
| typora | <https://typora.io/img/favicon-128.png> |
| typst | <https://typst.app/assets/apple-touch-icon.png> |
| ufocus |  |
| ulysses | <https://ulysses.app/assets/images/favicon/apple-touch-icon.png?v1> |
| upnote |  |
| valutorio | <https://valutorio.com/img/icon-480.png> |
| vb-notes |  |
| vaultbook | <https://www.vaultbook.app/site-img/icon-512.png> |
| verso-writer |  |
| vitepress | <https://raw.githubusercontent.com/vuejs/vitepress/main/art/vitepress-logo.svg> |
| vnote | <https://raw.githubusercontent.com/vnotex/vnote/master/src/data/core/logo/256x256/vnote.png> |
| voiden | <https://voiden.md/icon-192.png> |
| vs-code | <https://code.visualstudio.com/assets/apple-touch-icon.png> |
| vscodium | <https://github.com/VSCodium/vscodium/blob/master/icons/stable/codium_cnl.svg> |
| vuepress | <https://vuepress.vuejs.org/images/icons/apple-touch-icon.png> |
| wander | <https://wander.md/apple-touch-icon.png> |
| webgen | <https://github.com/gettalong/webgen/blob/master/misc/logo.svg> |
| wiki-js | <https://raw.githubusercontent.com/requarks/wiki/scarlett/frontend/public/_assets/logo-wikijs.svg> |
| windows-notepad |  |
| word-to-markdown | <https://word2md.com/apple-touch-icon.png> |
| workflowy | <https://workflowy.com/apple-touch-icon.png> |
| wrangle | <https://www.wrangleapp.dev/images/wrangle-logo-13.png> |
| writefreely | <https://avatars.githubusercontent.com/u/45876560?v=4> |
| writermd | <https://writermd.vercel.app/logo.png> |
| writeroom | <https://www.hogbaysoftware.com/apple-touch-icon.png> |
| writez |  |
| yay | <https://yay.myanmars.app/logo-1024x1024@1x.png> |
| yiana-writer | <https://yiana.dev/icon_512x512.png> |
| zennotes | <https://zennotes.org/apple-touch-icon.png?v=2> |
| zensical |  |
| zettlr | <https://zettlr.com/themes/zettlr/assets/img/256x256.png> |
| zola | <https://raw.githubusercontent.com/getzola/zola/master/docs/static/favicon.ico> |

### Resources

| Slug | Source |
|---|---|
| a-book-called-markdown | <http://www.practicallyefficient.com/img/logo.svg> |
| apple-notes-markdown-appleinsider | <https://media.appleinsider.com/v11/icon-512.png> |
| apple-notes-markdown-export-gruber | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| asciidoc | <https://asciidoc.org/assets/img/asciidoc-horizontal-color.svg> (mark only) |
| awesome-markdown-editors | mundimark GitHub avatar |
| backstage-techdocs-documentation-culture |  |
| best-markdown-editors-linux-itsfoss | <https://itsfoss.com/content/images/size/w256h256/2025/11/android-chrome-512x512.png> |
| commonmark-ready-reference |  |
| commonmark-reference | <https://commonmark.org/images/markdown-mark-apple-touch.png> |
| commonmark-spec |  |
| commonmark-tutorial | <https://commonmark.org/images/markdown-mark-apple-touch.png> |
| commonmark-vs-gfm-formatarc | <https://formatarc.com/apple-icon.png> |
| custom-css-mermaid-flow-charts-jenks |  |
| daring-fireball-markdown | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| dive-into-markdown | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| epic-story-of-markdown-vergecast | The Verge YouTube channel avatar |
| flywrite-markdown-glossary |  |
| fossil-markdown-overview |  |
| getting-started-with-markdown | <https://itsfoss.com/content/images/size/w256h256/2025/11/android-chrome-512x512.png> |
| gfm-spec |  |
| github-basic-writing-syntax |  |
| github-for-beginners-markdown |  |
| how-markdown-took-over-the-world | <https://www.anildash.com/images/apple-touch-icon.png> |
| how-to-use-markdown |  |
| import-markdown-into-apple-notes-video | Think Tutorial YouTube channel avatar |
| introducing-markdown | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| jotbird | <https://www.jotbird.com/apple-touch-icon.png> |
| learn-markdown-in-y-minutes | <https://learnxinyminutes.com/favicon.ico> |
| learn-markdown-reference | <https://github.com/microsoft.png> (Microsoft's GitHub organization) |
| learning-markdown | <https://www.makeuseof.com/public/build/images/favicon-240x240.png> |
| lemonize | <https://www.getlemonize.com/assets/apple-touch-icon.png> |
| llms-txt |  |
| macsparky-markdown-field-guide | <https://www.macsparky.com/wp-content/uploads/2026/05/cropped-MacSparky-Bolt-1-180x180.png> |
| marcia-marcia-markdown | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| markdown-1-0 | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| markdown-101-ramsl |  |
| markdown-best-practices-microsoft | <https://github.com/microsoft.png> (Microsoft's GitHub organization) |
| markdown-cheat-sheet-wds |  |
| markdown-course | The # tile in the <https://markdowncourse.com/> header, drawn in CSS and rendered at 128 x 128 |
| markdown-crash-course-jenks |  |
| markdown-crash-course-wds |  |
| markdown-crash-course-wds-video |  |
| markdown-documentation-best-practices-ibm | IBM 8-bar logo from the <https://www.ibm.com/> masthead |
| markdown-dreams |  |
| markdown-guide | <https://www.markdownguide.org/assets/favicons/apple-touch-icon.png> |
| markdown-heaven | <https://markdownheaven.com/apple-touch-icon.png> |
| markdown-in-onedrive-and-sharepoint |  |
| markdown-licensing | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| markdown-manual-zapier | <https://cdn.zapier.com/zapier/images/favicon.ico> |
| markdown-mark | <https://github.com/dcurtis/markdown-mark/blob/master/svg/markdown-mark.svg> |
| markdown-mode-book | <https://leanpub.com/apple-touch-icon.png> |
| markdown-org | <https://markdown.org/icon.svg> |
| markdown-yaml-cheat-sheet | <https://learn-the-web.algonquindesign.ca/favicon-cheat-sheet.png> |
| markdownlist | <https://markdownlist.com/apple-icon> |
| md-handbook |  |
| open-knowledge-format | <https://github.com/google.png> (Google's GitHub organization) |
| opening-md-files-on-android |  |
| org-mode | <https://orgmode.org/resources/img/favicons/apple-touch-icon.png> |
| power-automate-markdown-to-html | <https://github.com/microsoft.png> (Microsoft's GitHub organization) |
| prettier |  |
| professional-markdown |  |
| prosemirror |  |
| quarto-markdown-basics | <https://github.com/quarto-dev/quarto-web/blob/main/assets/images/favicon.png> |
| r-markdown |  |
| roam-markdown-cheatsheet |  |
| say-yes-to-markdown-no-to-ms-word |  |
| slidev-vs-marp-vs-revealjs | <https://www.pkgpulse.com/apple-icon.png?apple-icon.0ztm5k_6njirf.png> |
| textile | <https://textile-lang.com/icon.svg> |
| the-eternal-truth-of-markdown |  |
| the-markdown-guide-book | <https://www.markdownguide.org/assets/favicons/apple-touch-icon.png> |
| tiny-markdown-course |  |
| unordered-lists-in-markdown | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| using-markdown |  |
| what-is-markdown-markdownpaper | <https://markdownpaper.app/icon-180.png> |
| what-is-markdown-vivaldi | <https://vivaldi.com/wp-content/uploads/cropped-favicon-180x180.png> |
| whats-up-with-markdown |  |
| writing-in-markdown | <https://mattgemmell.com/images/favicon-192.png> |
| yaml | <https://yaml.org/assets/favicon.svg> |

### People

| Slug | Source |
|---|---|
| abhishek-prakash | <https://itsfoss.com/content/images/size/w256h256/2025/11/android-chrome-512x512.png> |
| ben-balter | <https://ben.balter.com/apple-touch-icon.png> |
| brett-terpstra | <https://github.com/ttscoff.png> |
| brian-casel |  |
| dave-pearson | <https://github.com/davep.png> |
| david-sparks | <https://www.macsparky.com/wp-content/uploads/2026/05/cropped-MacSparky-Bolt-1-180x180.png> |
| jeff-porter | <https://github.com/Wordius.png> |
| jesse-grosjean | <https://github.com/jessegrosjean.png> |
| john-gruber | <https://daringfireball.net/graphics/apple-touch-icon.png> |
| josias-montag |  |
| justin-pot | <https://justinpot.com/wp-content/uploads/2024/08/cropped-headshot-sunglasses-180x180.jpg> |
| kev-quirk | <https://github.com/kevquirk.png> |
| matt-cone | <https://github.com/mattcone.png> |
| matthew-guay |  |
| renish-bhaskaran |  |
| sindre-sorhus | <https://github.com/sindresorhus.png> |
| william-dyer | <http://www.dyrobooks.com/apple-touch-icon.png> |

### Organizations

| Slug | Source |
|---|---|
| 4worlds-dev |  |
| agile-tortoise |  |
| answer-ai |  |
| apple | <https://github.com/apple.png> (Apple's GitHub organization) |
| appmakes |  |
| arkhost |  |
| automattic |  |
| badkom |  |
| bare-bones-software |  |
| bearcove | |
| bright-light |  |
| caret-io |  |
| charm | |
| comquas | |
| commonmark | <https://commonmark.org/images/markdown-mark-apple-touch.png> |
| cosmovex |  |
| datopian |  |
| devontechnologies |  |
| eco-mobile |  |
| egroup-labs |  |
| eff | |
| faberon-technology |  |
| floof-logic |  |
| freron-software |  |
| fundacja-reborn |  |
| github |  |
| gitlab | <https://about.gitlab.com/images/ico/favicon-192x192.png> |
| hbcse | |
| homielab | <https://github.com/homielab.png> |
| hottest-lab |  |
| ideapunch |  |
| indie-goodies |  |
| information-architects |  |
| its-foss | <https://github.com/itsfoss.png> |
| kde |  |
| learn-the-web | |
| lunaweb |  |
| ma-kom-agentur |  |
| mazze-studios |  |
| mango-app-studio |  |
| meta-platforms |  |
| metaclassy |  |
| microsoft | <https://github.com/microsoft.png> (Microsoft's GitHub organization) |
| mobiway-technology |  |
| morrowfield-labs |  |
| musashino-software |  |
| nextcloud |  |
| noteplan | |
| notion |  |
| nurtured-bits |  |
| peter-producing |  |
| phine-apps |  |
| pierre-computer-company |  |
| ramarya |  |
| red-sweater |  |
| rfrmd-word-labs |  |
| rocketmade-productions |  |
| shaking-the-habitual | |
| shiny-frog |  |
| shirokuma-make |  |
| simperium |  |
| stairways-software |  |
| streetwriters | |
| stripe | <https://images.stripeassets.com/fzn2n1nzq965/1hgcBNd12BfT9VLgbId7By/01d91920114b124fb4cf6d448f9f06eb/favicon.svg> |
| teze |  |
| the-coding-monkeys | <https://codingmonkeys.de/favicon.svg> |
| trendschau-digital |  |
| two-app-studio | |
| ueberdosis |  |
| unified-collective | |
| university-of-waterloo | <https://uwaterloo.ca/profiles/uw_base_profile/themes/uw_fdsu_theme_resp/apple-touch-icon.png> |
| vivaldi-technologies | |
| web-dev-simplified | |
| werk-42 | <https://www.werk-42.eu/favicon.svg> |
| white-magic-software | |
| wired |  |
| xavi-group |  |
| zed-industries |  |
| zengobi | |
| zantific |  |
| zensical-llc |  |
