// Quadratic points on X_0(N): client side of a static site.  All data comes from data/*.json, which
// pipeline/build.py writes from data/points/*.json, data/levels/*.json and pipeline/knowledge.py.
(function () {
  "use strict";
  const REPO = "https://github.com/quadraticx0/quadraticx0.github.io";

  function el(tag, attrs, children) {
    const e = document.createElement(tag);
    if (attrs) for (const [k, v] of Object.entries(attrs)) {
      if (v === null || v === undefined || v === false) continue;
      if (k === "html") e.innerHTML = v; else if (k === "text") e.textContent = v; else e.setAttribute(k, v);
    }
    for (const c of [].concat(children || [])) {
      if (c === null || c === undefined) continue;
      e.append(c instanceof Node ? c : document.createTextNode(String(c)));
    }
    return e;
  }
  async function load(name) {
    const r = await fetch("data/" + name + ".json", { cache: "no-cache" });
    if (!r.ok) throw new Error("could not load data/" + name + ".json");
    return r.json();
  }
  const minus = (s) => String(s).replace(/-/g, "−");
  const X0 = (N) => el("span", { class: "m" }, ["X", el("sub", null, "0"), "(" + N + ")"]);
  // a square root with a vinculum over the radicand
  const sqrt = (r) => el("span", { class: "sqrt" }, ["√", el("span", { class: "rad" }, minus(r))]);
  // plain text from the data (notes, sources, j-invariants) -> nodes: √33 and √−3 get a vinculum,
  // X_0(N), P_13, w_91, Φ_3 get subscripts, X_0^+ and 2^15 superscripts, Q(√d) and Q(i) become ℚ(√d) and ℚ(i),
  // and TeX dollars are dropped
  function rich(s) {
    const out = [];
    const re = /√([−-]?\d+|[a-zA-Z])|(?<![A-Za-z0-9])([A-Za-zΑ-Ωα-ω])_\{?(\d+|[A-Za-z])\}?(?:\^\{?([+*])\}?(\([^()\s]*\))?)?|\^\{?([+*]|\d+)\}?|\bQ(?=\((?:√|i\)))/g;
    const t = String(s).replace(/\$/g, "");
    let last = 0, m;
    while ((m = re.exec(t))) {
      if (m.index > last) out.push(t.slice(last, m.index));
      if (m[1] !== undefined) out.push(sqrt(m[1]));
      else if (m[2] !== undefined && m[4] !== undefined)   // X_0^+(91): scripts stacked, no line break inside
        out.push(el("span", { class: "nb" }, [m[2], el("span", { class: "ss" }, [el("span", null, m[4]), el("span", null, m[3])]), m[5] || ""]));
      else if (m[2] !== undefined) out.push(m[2], el("sub", null, m[3]));
      else if (m[6] !== undefined) out.push(el("sup", null, m[6]));
      else out.push("ℚ");
      last = re.lastIndex;
    }
    if (last < t.length) out.push(t.slice(last));
    return out;
  }
  // the same for title attributes, which cannot hold markup: X_0(22) -> X₀(22), X_0^+ -> X₀⁺
  const plain = (s) => String(s).replace(/\$/g, "").replace(/_\{?(\d+)\}?/g, (m, d) => d.split("").map((c) => "₀₁₂₃₄₅₆₇₈₉"[+c]).join(""))
    .replace(/\^\{?\+\}?/g, "⁺");
  const fieldText = (d) => "ℚ(√" + minus(d) + ")";   // plain text, for <option> and title attributes
  const fieldNode = (d) => el("span", { class: "m" }, ["ℚ(", sqrt(d), ")"]);
  function fieldCell(f) {
    return el("span", null, [fieldNode(f.d),
      el("a", { class: "lmfdb", href: "https://beta.lmfdb.org/NumberField/" + f.lmfdb, title: "LMFDB " + f.lmfdb }, "LMFDB")]);
  }
  function jText(p) { return rich(minus(p.j.display)); }
  const cmText = (cm) => (cm === null || cm === undefined) ? "no" : minus(cm);
  function reference(S, N) {
    return ["proofs/najman-2026.html", "proofs/najman-2026-300.html", "proofs/najman-2026-400.html"].includes(S.url) ? S.url + "#N" + N : (S.url || "#");
  }
  function sourceLinks(srcs, sources, N) {
    return el("span", null, srcs.map((s, i) => {
      const S = sources[s.key] || {};
      return el("span", null, [i ? "; " : "", el("a", { href: reference(S, N), title: plain(S.cite || s.key) }, S.short || s.key),
        s.where ? el("span", { class: "muted" }, [" (", ...rich(s.where), ")"]) : null]);
    }));
  }
  // compact form for tables: "Adžaga et al. 2024, P₃"
  const SUB = "₀₁₂₃₄₅₆₇₈₉";
  function pointName(where) {
    const m = /\$P_\{?(\d+)\}?\$/.exec(where || "");
    return m ? "P" + m[1].split("").map((c) => SUB[+c]).join("") : null;
  }
  function shortSources(srcs, sources, N) {
    return el("span", null, srcs.map((s, i) => {
      const S = sources[s.key] || {};
      const pn = pointName(s.where);
      return el("span", null, [i ? "; " : "", el("a", { href: reference(S, N), title: plain((S.cite || s.key) + (s.where ? " — " + s.where : "")) }, S.tag || S.short || s.key),
        pn ? ", " + pn : null]);
    }));
  }
  function statusChip(v) {
    if (!v) return el("span", { class: "chip warn", title: "not yet rechecked by the pipeline" }, "not rechecked");
    if (v.status === "verified") return el("span", { class: "chip ok", title: "the number of points above (K, j) was recomputed with Magma and agrees with the source" }, "rechecked");
    return el("span", { class: "chip bad", title: v.note || "" }, v.status);
  }

  // why the listed points of a level are isolated (data/levels.json: isolation, families_text, genus)
  function isolationText(lv) {
    const C = X0(lv.N);
    if (lv.isolation === "finite") return ["The source proves that ", C, " has only finitely many quadratic points, so every quadratic point on it is isolated (", el("a", { href: "about.html#isolated" }, "why"), ")."];
    if (lv.isolation === "families") return [C, " has infinitely many quadratic points: ", ...rich(lv.families_text || ""), ". The isolated quadratic points are the ones outside these families (", el("a", { href: "about.html#isolated" }, "why"), ")."];
    if (lv.isolation === "genus") return [C, " has genus " + lv.genus + ", so every quadratic point moves in a pencil (Riemann–Roch) and none is isolated."];
    if (lv.isolation === "rank") return [C, " has genus 2 and its Jacobian has positive rank over ℚ, so every quadratic point is AV-parametrized and none is isolated (", el("a", { href: "about.html#isolated" }, "why"), ")."];
    return [lv.isolation];
  }

  // ---------------------------------------------------------------- header / footer
  function chrome() {
    const page = document.body.dataset.page;
    const nav = [["index.html", "levels", "levels"], ["points.html", "points", "points"], ["about.html", "about & sources", "about"],
      ["submit.html", "submit a point", "submit"], [REPO, "GitHub", "gh"]];
    document.body.prepend(el("header", { class: "site" }, el("div", { class: "inner" }, [
      el("h1", null, el("a", { href: "index.html" }, ["Isolated quadratic points on ", el("span", null, ["X", el("sub", null, "0"), "(N)"])])),
      el("nav", null, nav.map(([href, label, key]) => el("a", { href, "aria-current": key === page ? "page" : null }, label)))])));
    document.body.append(el("footer", { class: "site" }, [
      el("div", { class: "links" }, [
        el("a", { href: "index.html" }, "levels"), el("span", { class: "sep" }, "·"),
        el("a", { href: "points.html" }, "points"), el("span", { class: "sep" }, "·"),
        el("a", { href: "about.html" }, "about & sources"), el("span", { class: "sep" }, "·"),
        el("a", { href: "submit.html" }, "submit"), el("span", { class: "sep" }, "·"),
        el("a", { href: "data/points.json" }, "all points (JSON)"), el("span", { class: "sep" }, "·"),
        el("a", { href: REPO }, "source & data on GitHub")]),
      el("div", null, "The points are rechecked with Magma on the Mordell workstation of the Department of Mathematics, University of Zagreb, " +
        "and stored with the logs of the rechecks in the GitHub repository. Please cite the original references of the points you use.")]));
  }

  function makeSortable(table, rows, cols, draw) {
    let key = null, asc = true;
    table.querySelectorAll("th").forEach((th, i) => {
      if (!cols[i]) return;
      th.classList.add("sortable");
      th.addEventListener("click", () => {
        asc = key === i ? !asc : true; key = i;
        table.querySelectorAll("th").forEach((t) => t.classList.remove("sorted", "asc"));
        th.classList.add("sorted"); if (asc) th.classList.add("asc");
        rows.sort((a, b) => { const x = cols[i](a), y = cols[i](b); return (x < y ? -1 : x > y ? 1 : 0) * (asc ? 1 : -1); });
        draw();
      });
    });
  }

  function pointRow(p, sources, showLevel) {
    const tr = el("tr", { class: "row-link" }, [
      el("td", null, el("a", { class: "id", href: "point.html?label=" + encodeURIComponent(p.label) }, p.label)),
      showLevel ? el("td", { class: "num" }, el("a", { href: "level.html?N=" + p.N }, String(p.N))) : null,
      showLevel ? el("td", { class: "num" }, String(p.genus)) : null,
      el("td", null, fieldCell(p.field)),
      el("td", { class: "poly" }, jText(p)),
      el("td", { class: "num" }, cmText(p.cm)),
      el("td", { class: "num", title: "closed points on this X₀(N) with the same field and j-invariant (up to conjugation)" }, String(p.points_with_this_j)),
      el("td", null, [shortSources(p.sources, sources, p.N), p.corrections ? el("span", { class: "chip warn", title: plain(p.corrections.map((c) => c.note).join(" ")) }, "corrected") : null]),
    ]);
    tr.addEventListener("click", (ev) => { if (!ev.target.closest("a")) location.href = "point.html?label=" + encodeURIComponent(p.label); });
    return tr;
  }

  // the counts on the front page and the points page (only the elements a page has)
  function fillStats(P, L) {
    const set = (id, v) => { const e = document.getElementById(id); if (e) e.textContent = v; };
    set("stat-points", P.points.length);
    set("stat-levels", L.levels.length);
    set("stat-cm", P.points.filter((p) => p.cm !== null).length);
    set("stat-noncm", P.points.filter((p) => p.cm === null).length);
    set("stat-generated", P.generated.slice(0, 10));
  }

  // ---------------------------------------------------------------- points page: all points
  async function renderPoints() {
    const [P, L, S] = await Promise.all([load("points"), load("levels"), load("sources")]);
    const pts = P.points, sources = S.sources;
    fillStats(P, L);
    const selN = document.getElementById("f-level"), selF = document.getElementById("f-field"), selC = document.getElementById("f-cm");
    for (const N of [...new Set(pts.map((p) => p.N))].sort((a, b) => a - b)) selN.append(el("option", { value: N }, "N = " + N));
    for (const d of [...new Set(pts.map((p) => p.field.d))].sort((a, b) => a - b)) selF.append(el("option", { value: d }, fieldText(d)));
    const tbody = document.querySelector("#points tbody");
    const rows = pts.slice();
    function draw() {
      const n = selN.value, d = selF.value, c = selC.value;
      tbody.replaceChildren(...rows.filter((p) => (!n || p.N == n) && (!d || p.field.d == d) &&
        (!c || (c === "cm") === (p.cm !== null))).map((p) => pointRow(p, sources, true)));
      document.getElementById("shown").textContent = tbody.children.length;
    }
    [selN, selF, selC].forEach((s) => s.addEventListener("change", draw));
    makeSortable(document.getElementById("points"), rows,
      [(p) => p.label, (p) => p.N, (p) => p.genus, (p) => p.field.d, null, (p) => (p.cm === null ? 1 : 0), (p) => p.points_with_this_j, null], draw);
    draw();
  }

    // ---------------------------------------------------------------- front page: the levels
  async function renderLevels() {
    const [P, L, S] = await Promise.all([load("points"), load("levels"), load("sources")]);
    fillStats(P, L);
    const tbody = document.querySelector("#levels tbody");
    const hide = document.getElementById("hide-low");
    function draw() {
    tbody.replaceChildren();
    for (const lv of L.levels.filter((x) => !hide.checked || x.isolation !== "genus")) {
      const S0 = S.sources[lv.source] || {};
      const tr = el("tr", { class: "row-link" }, [
        el("td", { class: "num" }, el("a", { href: "level.html?N=" + lv.N }, [X0(lv.N)])),
        el("td", { class: "num" }, String(lv.genus)),
        el("td", { class: "num" }, ["N26", "N26b", "N26c"].includes(lv.source) && !lv.n_points
          ? el("a", { href: reference(S0, lv.N), title: "Proof that there are no non-cuspidal quadratic points at level " + lv.N }, "0")
          : String(lv.n_points)),
        el("td", { class: "num" }, String(lv.n_noncm)),
        el("td", { title: plain(lv.families_text || "") }, { finite: "finite", families: "families", genus: "genus ≤ 1", rank: "genus 2, rank > 0" }[lv.isolation] || lv.isolation),
        el("td", null, lv.fields.length ? lv.fields.map((d, i) => [i ? ", " : "", fieldNode(d)]).flat() : "—"),
        el("td", null, el("a", { href: reference(S0, lv.N), title: plain(S0.cite || "") }, S0.tag || S0.short || lv.source)),
        el("td", null, lv.n_points ? statusChip(lv.verification) : el("span", { class: "muted" }, "—")),
      ]);
      tr.addEventListener("click", (ev) => { if (!ev.target.closest("a")) location.href = "level.html?N=" + lv.N; });
      tbody.append(tr);
    }
  }
    hide.addEventListener("change", draw);
    draw();
  }

  async function renderLevel() {
    const N = Number(new URLSearchParams(location.search).get("N"));
    const [P, L, S] = await Promise.all([load("points"), load("levels"), load("sources")]);
    const lv = L.levels.find((x) => x.N === N);
    const main = document.querySelector("main");
    if (!lv) { main.append(el("p", null, "No data for this level.")); return; }
    document.title = "X₀(" + N + ") · isolated quadratic points";
    const S0 = S.sources[lv.source] || {};
    const pts = P.points.filter((p) => p.N === N);
    main.append(el("p", { class: "page-nav" }, [el("a", { href: "index.html" }, "← all levels")]),
      el("h2", null, ["Isolated quadratic points on ", X0(N)]),
      el("dl", { class: "facts" }, [
        el("dt", null, "genus"), el("dd", null, String(lv.genus)),
        el("dt", null, "isolated quadratic points"), el("dd", null, lv.n_points ? (lv.n_points + " (up to Galois conjugation), " + lv.n_noncm + " of them non-CM") : (lv.isolation === "finite" ? "none (no non-cuspidal quadratic points at all)" : "none")),
        el("dt", null, "source"), el("dd", null, [el("a", { href: reference(S0, N) }, rich(["N26", "N26b", "N26c"].includes(lv.source) ? S0.short : (S0.cite || lv.source))), S0.code ? el("span", null, [" Code: ", el("a", { href: S0.code }, S0.code.endsWith(".zip") ? "computations and logs (ZIP)" : S0.code.replace("https://", ""))]) : null]),
        el("dt", null, "isolation"), el("dd", null, isolationText(lv)),
        lv.note ? el("dt", null, "note") : null, lv.note ? el("dd", null, rich(lv.note)) : null,
        el("dt", null, "recheck"), el("dd", null, lv.n_points ? [statusChip(lv.verification), " ", lv.verification ? el("span", { class: "muted" }, rich(lv.verification.note || "")) : null] : "—"),
      ]));
    if (["N26", "N26b", "N26c"].includes(lv.source)) main.append(el("p", { class: "page-nav" }, [
      el("a", { href: reference(S0, N) }, "Read the proof for level " + N + " →")]));
    if (!pts.length) return;
    const table = el("table", { class: "data" }, [el("thead", null, el("tr", null, ["label", "field", "j-invariant", "CM", "same j", "source"].map((h) => el("th", null, h)))),
      el("tbody", null, pts.map((p) => pointRow(p, S.sources, false)))]);
    main.append(el("div", { class: "table-wrap" }, table));
  }

  // ---------------------------------------------------------------- one point
  async function renderPoint() {
    const label = new URLSearchParams(location.search).get("label");
    const [P, L, S] = await Promise.all([load("points"), load("levels"), load("sources")]);
    const p = P.points.find((x) => x.label === label);
    const lv = p ? L.levels.find((x) => x.N === p.N) : null;
    const main = document.querySelector("main");
    if (!p) { main.append(el("p", null, "No point with label " + label + ".")); return; }
    document.title = p.label + " · isolated quadratic points on X₀(N)";
    const same = P.points.filter((q) => q.N === p.N && q.field.d === p.field.d && q.j.a === p.j.a && q.j.b.replace(/^-/, "") === p.j.b.replace(/^-/, ""));
    main.append(el("p", { class: "page-nav" }, [el("a", { href: "points.html" }, "← all points"), el("span", { class: "sep" }, "·"),
      el("a", { href: "level.html?N=" + p.N }, ["all points on ", X0(p.N)])]),
      el("h2", null, ["Point ", el("code", null, p.label), " on ", X0(p.N)]),
      el("dl", { class: "facts" }, [
        el("dt", null, "curve"), el("dd", null, [X0(p.N), ", genus " + p.genus]),
        el("dt", null, "field of definition"), el("dd", null, fieldCell(p.field)),
        el("dt", null, "j-invariant"), el("dd", { class: "poly" }, [...jText(p), p.j.b !== "0" ? el("span", { class: "muted" }, " (the Galois conjugate point has the conjugate j-invariant)") : null]),
        el("dt", null, "CM"), el("dd", null, p.cm === null ? "no" : ["yes, by the order of discriminant ", minus(p.cm)]),
        el("dt", null, "isolated"), el("dd", null, ["yes. ", ...isolationText(lv)]),
        el("dt", null, "same j-invariant"), el("dd", null, same.length > 1
          ? [String(same.length) + " closed points of ", X0(p.N), " over this field have this j-invariant: ",
             ...same.map((q, i) => [i ? ", " : "", el("a", { href: "point.html?label=" + q.label }, q.label)]).flat(),
             ". They differ in the cyclic subgroup of order " + p.N + "."]
          : "this is the only such point"),
        el("dt", null, "source"), el("dd", null, sourceLinks(p.sources, S.sources, p.N)),
        p.corrections ? el("dt", null, "correction") : null,
        p.corrections ? el("dd", null, rich(p.corrections.map((c) => c.note).join(" "))) : null,
        el("dt", null, "recheck"), el("dd", null, [statusChip(p.verification), p.verification ? el("span", { class: "muted" }, [" ", ...rich(p.verification.note || "")]) : null]),
      ]));
  }

  // ---------------------------------------------------------------- about: sources list
  // 1, 2, ..., 100, 101, 103 -> "1–100, 101, 103" (runs of three or more become ranges)
  function ranges(ns) {
    const out = [];
    for (let i = 0; i < ns.length; ) {
      let j = i;
      while (j + 1 < ns.length && ns[j + 1] === ns[j] + 1) j++;
      if (j - i >= 2) out.push(ns[i] + "–" + ns[j]); else for (let k = i; k <= j; k++) out.push(String(ns[k]));
      i = j + 1;
    }
    return out.join(", ");
  }

  async function renderAbout() {
    const [P, S, L] = await Promise.all([load("points"), load("sources"), load("levels")]);
    const done = L.levels.filter((l) => l.complete);
    document.getElementById("complete-count").textContent = done.length;
    document.getElementById("complete-with").textContent = done.filter((l) => l.n_points > 0).length;
    document.getElementById("complete-list").textContent = "N = " + ranges(done.map((l) => l.N).sort((a, b) => a - b)) + ".";
    const ul = document.getElementById("sources");
    for (const [k, s] of Object.entries(S.sources)) ul.append(el("li", { id: "src-" + k }, ["[" + k + "] ", ...rich(s.cite), " ", s.url ? el("a", { href: s.url }, s.url.replace("https://", "")) : null]));
    const cl = document.getElementById("corrections");
    const byNote = new Map();
    for (const p of P.points) for (const c of (p.corrections || [])) {
      if (!byNote.has(c.note)) byNote.set(c.note, []);
      byNote.get(c.note).push(p.label);
    }
    if (!byNote.size) cl.append(el("li", null, "none"));
    for (const [note, labels] of byNote)
      cl.append(el("li", null, [...labels.map((l, i) => [i ? ", " : "", el("a", { href: "point.html?label=" + l }, l)]).flat(), ": ", ...rich(note)]));
  }

  chrome();
  const page = document.body.dataset.page;
  const fn = { points: renderPoints, levels: renderLevels, level: renderLevel, point: renderPoint, about: renderAbout }[page];
  if (fn) fn().catch((e) => document.querySelector("main").append(el("p", { class: "bad" }, String(e))));
})();
