/* "Try it" on the Markdown 101 lessons. The button sits above an example. Tap it
   and the example becomes a text box, and "You get" follows what you type. "Reset"
   puts the lesson back. Nothing is sent or saved. Without JavaScript the lesson
   stays as it is. Loaded by _partials/custom/content-end.html, styles in custom.css
   (.mdh-try). The parser (vendor/markdown-it.min.js) is only fetched on the first tap. */
(() => {
  const src = document.currentScript.dataset.parser;
  let parser;
  const load = () => (parser ??= new Promise((done, fail) => {
    const s = document.createElement("script");
    s.src = src;
    s.onload = () => done(setup(window.markdownit({ linkify: true }))); // html is off, so typed HTML shows as text
    s.onerror = () => { parser = undefined; s.remove(); fail(); };
    document.head.append(s);
  }));
  // markdown-it has no task lists, so turn "- [ ] text" into a checkbox
  const setup = (md) => {
    md.core.ruler.after("inline", "tasks", ({ tokens, Token }) => {
      tokens.forEach((t, i) => {
        const mark = t.type === "inline" && tokens[i - 2]?.type === "list_item_open" && /^\[([ xX])\] /.exec(t.content);
        if (!mark) return;
        t.children[0].content = t.children[0].content.slice(4);
        const box = new Token("html_inline", "", 0);
        box.content = `<input type="checkbox" disabled${mark[1] === " " ? "" : " checked"}> `;
        t.children.unshift(box);
        tokens[i - 2].attrJoin("class", "mdh-task");
      });
    });
    return md;
  };

  document.querySelectorAll(".content .hextra-code-block").forEach((block) => {
    const code = block.querySelector("code.language-markdown, code[data-lang='markdown']");
    if (!code) return;
    const text = code.textContent.replace(/\n$/, "");
    if (/\]\(images\//.test(text)) return; // a picture in a folder we don't have

    // The pane that follows, if the lesson has one before its next example
    let pane = block.nextElementSibling;
    while (pane && !pane.matches(".you-get, .hextra-code-block")) pane = pane.nextElementSibling;
    if (pane && !pane.matches(".you-get")) pane = null;

    const button = Object.assign(document.createElement("button"), { type: "button", className: "mdh-try-btn", textContent: "Try it" });
    const row = Object.assign(document.createElement("div"), { className: "mdh-try" });
    const label = block.previousElementSibling;
    block.before(row);
    if (label?.matches("p") && /^You type:?$/.test(label.textContent.trim())) row.append(label);
    row.append(button);

    let box, made, before;
    const reset = () => {
      box.remove();
      block.hidden = false;
      if (made) { pane.remove(); pane = null; } else pane.replaceChildren(...before);
      box = null;
      button.textContent = "Try it";
    };
    button.addEventListener("click", async () => {
      if (box) return reset();
      button.disabled = true;
      let md;
      try { md = await load(); } catch { button.textContent = "Couldn't load. Try again"; return; } finally { button.disabled = false; }
      box = Object.assign(document.createElement("textarea"), { className: "mdh-try-box", value: text, spellcheck: false });
      box.setAttribute("aria-label", "Type Markdown here");
      box.setAttribute("autocapitalize", "off");
      block.hidden = true;
      block.after(box);
      made = !pane;
      if (made) {
        pane = Object.assign(document.createElement("div"), { className: "you-get" });
        box.after(pane);
      }
      before = [...pane.childNodes];
      const live = Object.assign(document.createElement("div"), { className: "mdh-try-live" });
      const show = () => {
        live.innerHTML = md.render(box.value);
        live.querySelectorAll("a").forEach((a) => { a.target = "_blank"; a.rel = "noopener"; });
        if (!live.parentElement) pane.replaceChildren(live);
        box.style.height = "auto";
        box.style.height = `${box.scrollHeight + 2}px`;
      };
      box.addEventListener("input", show);
      show();
      button.textContent = "Reset";
      box.focus();
      box.setSelectionRange(text.length, text.length);
    });
  });
})();
