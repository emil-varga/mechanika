(() => {
  "use strict";

  const KATEX_MACROS = {
    "\\vect": "\\boldsymbol{#1}",
    "\\dif": "\\,\\mathrm{d}",
    "\\odv": "\\frac{\\mathrm{d}#1}{\\mathrm{d}#2}",
    "\\dodv": "\\frac{\\mathrm{d}^2 #1}{\\mathrm{d}#2^2}",
    "\\pdv": "\\frac{\\partial #1}{\\partial #2}",
    "\\dpdv": "\\frac{\\partial^2 #1}{\\partial #2^2}",
    "\\dotprod": "\\boldsymbol{\\cdot}",
    "\\crossprod": "\\boldsymbol{\\times}",
    "\\Lagr": "\\mathcal{L}",
    "\\Ham": "\\mathcal{H}"
  };

  function renderMath() {
    if (typeof window.katex === "undefined") {
      return;
    }
    const mathNodes = document.querySelectorAll("span.math.inline, span.math.display");
    mathNodes.forEach((node) => {
      if (node.dataset.katexRendered === "1" || node.querySelector(".katex")) {
        return;
      }
      const displayMode = node.classList.contains("display");
      let tex = node.textContent || "";
      if (!displayMode && tex.startsWith("\\(") && tex.endsWith("\\)")) {
        tex = tex.slice(2, -2);
      } else if (displayMode && tex.startsWith("\\[") && tex.endsWith("\\]")) {
        tex = tex.slice(2, -2);
      }
      try {
        window.katex.render(tex, node, {
          displayMode,
          throwOnError: false,
          strict: "ignore",
          trust: false,
          macros: KATEX_MACROS
        });
        node.dataset.katexRendered = "1";
      } catch (err) {
        console.error("KaTeX render error:", tex, err);
      }
    });
  }

  function initTheme() {
    const root = document.documentElement;
    const btn = document.getElementById("theme-toggle");
    const saved = localStorage.getItem("mechanika-theme");
    const prefersDark = window.matchMedia && window.matchMedia("(prefers-color-scheme: dark)").matches;
    const initial = saved || (prefersDark ? "dark" : "light");
    root.setAttribute("data-theme", initial);
    updateThemeBtn(btn, initial);

    if (btn) {
      btn.addEventListener("click", () => {
        const next = root.getAttribute("data-theme") === "dark" ? "light" : "dark";
        root.setAttribute("data-theme", next);
        localStorage.setItem("mechanika-theme", next);
        updateThemeBtn(btn, next);
      });
    }
  }

  function updateThemeBtn(btn, theme) {
    if (!btn) return;
    btn.textContent = theme === "dark" ? "☀ Světlý" : "☾ Tmavý";
    btn.setAttribute("aria-label", theme === "dark" ? "Přepnout na světlý režim" : "Přepnout na tmavý režim");
  }

  function initSidebar() {
    const menuBtn = document.getElementById("menu-toggle");
    const sidebar = document.getElementById("sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    if (!menuBtn || !sidebar || !backdrop) return;

    const close = () => {
      sidebar.classList.remove("open");
      backdrop.classList.remove("open");
    };
    const toggle = () => {
      sidebar.classList.toggle("open");
      backdrop.classList.toggle("open");
    };
    menuBtn.addEventListener("click", toggle);
    backdrop.addEventListener("click", close);
    sidebar.querySelectorAll("a").forEach((a) => a.addEventListener("click", close));
  }

  function initToc() {
    const tocList = document.getElementById("toc-list");
    const article = document.querySelector("article.content");
    if (!tocList || !article) return;

    const headings = Array.from(article.querySelectorAll("h2[id], h3[id]"));
    if (headings.length === 0) return;

    headings.forEach((h) => {
      const li = document.createElement("li");
      li.className = h.tagName === "H3" ? "toc-h3" : "toc-h2";
      const a = document.createElement("a");
      a.href = "#" + h.id;
      h.childNodes.forEach((child) => {
        if (child.nodeType === Node.ELEMENT_NODE && child.classList.contains("page-ref")) {
          return;
        }
        a.appendChild(child.cloneNode(true));
      });
      while (a.lastChild && a.lastChild.nodeType === Node.TEXT_NODE) {
        const trimmed = a.lastChild.textContent.replace(/\s+$/, "");
        if (trimmed) {
          a.lastChild.textContent = trimmed;
          break;
        }
        a.removeChild(a.lastChild);
      }
      li.appendChild(a);
      tocList.appendChild(li);
    });

    const links = Array.from(tocList.querySelectorAll("a"));
    const onScroll = () => {
      const pos = window.scrollY + 110;
      let activeIdx = 0;
      for (let i = 0; i < headings.length; i++) {
        if (headings[i].offsetTop <= pos) {
          activeIdx = i;
        }
      }
      links.forEach((l, i) => l.classList.toggle("active", i === activeIdx));
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  function normalizeText(s) {
    return (s || "")
      .toLowerCase()
      .normalize("NFD")
      .replace(/[\u0300-\u036f]/g, "");
  }

  function initSearch() {
    const input = document.getElementById("search-input");
    const box = document.getElementById("search-results");
    if (!input || !box) return;

    let indexPromise = null;
    const loadIndex = () => {
      if (!indexPromise) {
        const url = input.getAttribute("data-index") || "assets/search-index.json";
        indexPromise = fetch(url).then((r) => (r.ok ? r.json() : [])).catch(() => []);
      }
      return indexPromise;
    };

    input.addEventListener("focus", loadIndex);
    input.addEventListener("input", async () => {
      const q = normalizeText(input.value.trim());
      if (q.length < 2) {
        box.hidden = true;
        box.innerHTML = "";
        return;
      }
      const items = await loadIndex();
      const matches = [];
      for (const item of items) {
        const hay = normalizeText(item.title + " " + item.chapter + " " + (item.snippet || ""));
        if (hay.includes(q)) {
          matches.push(item);
          if (matches.length >= 14) break;
        }
      }
      box.innerHTML = "";
      if (matches.length === 0) {
        const empty = document.createElement("div");
        empty.className = "search-result-item";
        empty.textContent = "Nic nenalezeno.";
        box.appendChild(empty);
      } else {
        for (const m of matches) {
          const a = document.createElement("a");
          a.className = "search-result-item";
          a.href = m.url;
          const title = document.createElement("span");
          title.textContent = m.title;
          const meta = document.createElement("span");
          meta.className = "search-result-meta";
          meta.textContent = m.chapter + (m.pages ? " · " + m.pages : "");
          a.appendChild(title);
          a.appendChild(meta);
          box.appendChild(a);
        }
      }
      box.hidden = false;
    });

    document.addEventListener("click", (e) => {
      if (!box.contains(e.target) && e.target !== input) {
        box.hidden = true;
      }
    });
  }

  initTheme();
  document.addEventListener("DOMContentLoaded", () => {
    initSidebar();
    initToc();
    initSearch();
    renderMath();
  });
  window.addEventListener("load", renderMath);
})();
