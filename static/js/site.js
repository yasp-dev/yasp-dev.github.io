// Copy buttons, the small-screen menu and docs search. The site works without it.
(() => {
  "use strict";

  // copy buttons: on install commands (.cmd) and code blocks in long-form text
  const copy = async (text, btn) => {
    try {
      await navigator.clipboard.writeText(text);
      btn.textContent = "Copied";
      btn.classList.add("done");
    } catch {
      btn.textContent = "Select it";
    }
    setTimeout(() => { btn.textContent = "Copy"; btn.classList.remove("done"); }, 1600);
  };
  for (const box of document.querySelectorAll(".cmd")) {
    const btn = box.querySelector(".copy");
    const code = box.querySelector("code");
    if (!btn || !code) continue;
    btn.hidden = false;
    btn.addEventListener("click", () => copy(code.dataset.copy || code.innerText.replace(/^\$\s*/gm, ""), btn));
  }
  // the button sits on a wrapper, so it stays put while a long line scrolls
  for (const pre of document.querySelectorAll(".prose pre")) {
    const box = document.createElement("div");
    box.className = "codebox";
    pre.replaceWith(box);
    box.append(pre);
    const btn = document.createElement("button");
    btn.type = "button"; btn.className = "copy"; btn.textContent = "Copy";
    btn.addEventListener("click", () => copy(pre.querySelector("code")?.innerText ?? pre.innerText, btn));
    box.append(btn);
  }

  // the docs sidebar keeps its scroll position from page to page
  const side = document.querySelector(".side");
  if (side) {
    const saved = sessionStorage.getItem("yasp-side");
    if (saved !== null) side.scrollTop = +saved;
    else side.querySelector("[aria-current]")?.scrollIntoView({ block: "center" });
    addEventListener("pagehide", () => sessionStorage.setItem("yasp-side", String(side.scrollTop)));
  }

  // a hairline under the header once the page scrolls
  const top = document.querySelector(".top");
  const onScroll = () => top?.classList.toggle("scrolled", window.scrollY > 4);
  addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  // menu on small screens
  const menu = document.querySelector("[data-menu]");
  const nav = document.getElementById("nav");
  menu?.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    menu.setAttribute("aria-expanded", String(open));
  });

  // docs search over Zola's JSON index (title, body, url): every word must appear
  const input = document.querySelector("[data-search]");
  if (!input) return;
  const list = document.querySelector("[data-results]");
  let index = null;
  const load = async () => {
    if (index) return index;
    const res = await fetch(input.dataset.search);
    index = (await res.json()).filter((d) => d.url.includes("/docs/"));
    return index;
  };
  const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const run = async () => {
    const q = input.value.trim().toLowerCase();
    if (q.length < 2) { list.innerHTML = ""; return; }
    const words = q.split(/\s+/);
    const hits = [];
    for (const d of await load()) {
      const title = (d.title || "").toLowerCase();
      const body = (d.body || "").toLowerCase();
      if (!words.every((w) => title.includes(w) || body.includes(w))) continue;
      const score = words.reduce((n, w) => n + (title.includes(w) ? 10 : 0) + (body.split(w).length - 1), 0);
      const at = body.indexOf(words[0]);
      const snip = (d.body || "").slice(Math.max(0, at - 40), at + 100).replace(/\s+/g, " ").trim();
      hits.push({ score, d, snip });
    }
    hits.sort((a, b) => b.score - a.score);
    list.innerHTML = hits.slice(0, 8).map(({ d, snip }) =>
      `<li><a href="${esc(d.url)}"><b>${esc(d.title)}</b><span>…${esc(snip)}…</span></a></li>`).join("")
      || `<li><a href="#" aria-disabled="true"><b>Nothing found</b><span>Try another word.</span></a></li>`;
  };
  let t;
  input.addEventListener("input", () => { clearTimeout(t); t = setTimeout(run, 120); });
  input.addEventListener("focus", load, { once: true });
  input.addEventListener("keydown", (e) => {
    if (e.key === "Escape") { input.value = ""; list.innerHTML = ""; }
    if (e.key === "ArrowDown") { list.querySelector("a")?.focus(); e.preventDefault(); }
  });
  document.addEventListener("keydown", (e) => {
    if (e.key === "/" && document.activeElement?.tagName !== "INPUT") { input.focus(); e.preventDefault(); }
  });
})();
