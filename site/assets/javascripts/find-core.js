// Locator search: query parsing and ranking, with no DOM, so that site/tests/find.test.mjs
// runs the same code in Node against the generated index. The index (data/locators.json,
// written by site/kfsite/machine.py) keeps original identifiers; normalisation here is a
// search aid only, never a change of identifier.
(function (root, factory) {
  if (typeof module === "object" && module.exports) module.exports = factory();
  else root.KFFind = factory();
})(typeof self !== "undefined" ? self : this, function () {
  "use strict";

  var KIND_WORDS = {
    algorithm: "alg", algorithms: "alg", alg: "alg", algo: "alg",
    program: "prog", programs: "prog", prog: "prog",
    theorem: "thm", theorems: "thm", thm: "thm", th: "thm",
    lemma: "lemma", lem: "lemma", corollary: "cor", cor: "cor", coroll: "cor",
    exercise: "ex", exercises: "ex", ex: "ex", exer: "ex", exc: "ex",
    figure: "fig", fig: "fig", figs: "fig", table: "table", tab: "table",
    section: "sec", sec: "sec", "§": "sec",
    page: "page", pages: "page", p: "page", pp: "page",
  };
  var ITEM_KIND = { alg: ["alg"], prog: ["prog"], thm: ["thm", "lemma", "cor"], lemma: ["lemma"], cor: ["cor"], fig: ["fig"], table: ["table"] };

  function primes(s) { return s.replace(/[´′’`']/g, "'"); }
  function norm(s) { return primes(String(s || "")).toLowerCase().replace(/\s+/g, " ").trim(); }
  function normSec(s) { return norm(s).replace(/^§\s*/, ""); }
  function normWork(w) {
    w = w.toLowerCase();
    var m;
    if ((m = /^fasc(\d+[a-z]?)$/.exec(w))) return "pf" + m[1];
    if ((m = /^(\d+)f(\d+)$/.exec(w))) return "v" + m[1] + "f" + m[2];
    if ((m = /^(?:vol(?:ume)?\.?\s*)?(\d+[ab]?)$/.exec(w))) return "v" + m[1];
    return w;
  }

  // "33-34", "329-330,570", "viii-ix", "unknown" -> does the span contain page p?
  var ROMAN = { i: 1, v: 5, x: 10, l: 50, c: 100, d: 500, m: 1000 };
  function roman(s) {
    var t = 0;
    for (var i = 0; i < s.length; i++) {
      var a = ROMAN[s[i]], b = ROMAN[s[i + 1]] || 0;
      if (!a) return NaN;
      t += a < b ? -a : a;
    }
    return t;
  }
  function pageVal(s) {
    s = String(s).trim().toLowerCase();
    if (/^\d+$/.test(s)) return { n: +s, r: false };
    if (/^[ivxlcdm]+$/.test(s)) return { n: roman(s), r: true };
    return null;
  }
  function pageIn(span, p) {
    if (!span) return false;
    var q = pageVal(p);
    if (!q) return false;
    return String(span).split(/[,;]/).some(function (part) {
      var ab = part.split(/[-–]/), a = pageVal(ab[0]), b = pageVal(ab[1] || ab[0]);
      return a && b && a.r === q.r && q.n >= a.n && q.n <= b.n;
    });
  }

  // Parse a query into the parts of a locator. Returns {work, kind, sec, letter, num,
  // page, words, id, raw}.
  function parse(q) {
    var raw = String(q || "").trim();
    var s = primes(raw).replace(/§/g, " § ").trim();
    var out = { raw: raw, work: null, kind: null, sec: null, letter: null, num: null, page: null, words: [], id: null };
    if (!s) return out;
    // a record id: pf5c:7.2.2.1:alg-X, v4f5:7.2.2.1, err4f2.textxt:31
    if (/^[a-z0-9]+[:][^\s]+$/i.test(s) || /^err[\w.-]+:\d+$/i.test(s)) out.id = norm(s);
    // Knuth's errata notation: 4f2.28, 4a.65, 1f1.ii (page of a printed work)
    var m = /^(\d+(?:[ab]|f\d+))\.([ivxlc]+|\d+)\b/i.exec(s);
    if (m) {
      out.work = normWork(m[1].toLowerCase());
      out.page = m[2].toLowerCase();
      s = s.slice(m[0].length);
    }
    // a work: v4f5, pf5c, fasc5c, 4f5, "volume 4 fascicle 5", "pre-fascicle 5c"
    var w = /\b(?:volume|vol\.?)\s*(\d+)\s*,?\s*(?:fascicle|fasc\.?)\s*(\d+)\b/i.exec(s);
    if (w) { out.work = "v" + w[1] + "f" + w[2]; s = s.replace(w[0], " "); }
    w = /\b(?:pre-?fascicle|prefasc\.?)\s*(\d+[a-z])\b/i.exec(s);
    if (w) { out.work = "pf" + w[1].toLowerCase(); s = s.replace(w[0], " "); }
    w = /(?:^|[\s,(])((?:v\d+[ab]?(?:f\d+)?)|(?:pf\d+[a-z]?)|(?:fasc\d+[a-z]?)|(?:\d+f\d+))(?=$|[\s,:)])/i.exec(s);
    if (w) { out.work = normWork(w[1]); s = s.replace(w[1], " "); }
    w = /\bvol(?:ume)?\.?\s*(\d+[ab]?)\b/i.exec(s);
    if (w && !out.work) { out.work = "v" + w[1].toLowerCase(); s = s.replace(w[0], " "); }
    // a page: p.36, p 36, page 36, pp. 33
    m = /(?:^|\s)(?:pp?\.?|pages?)\s*([ivxlc]+|\d+)\b/i.exec(s);
    if (m) { out.page = m[1].toLowerCase(); s = s.replace(m[0], " "); }
    // the main locator: section number with an optional letter or exercise number
    m = /(?:^|[\s(])(\d+(?:\.\d+)*'?)(?:([-:]|\s*ex(?:ercise)?\.?\s*|\s*\.\s*)?(\d+)|\s*([A-Z](?:[$+*]|')?)|([a-z](?:[$+*]|')?))?(?=$|[\s,;.)])/.exec(s);
    var kindWord = null;
    var rest = s;
    var kw = /\b(algorithms?|alg|algo|programs?|prog|theorems?|thm|lemma|lem|corollary|cor|exercises?|ex|exer|figure|figs?|table|tab|section|sec)\b\.?|§/i.exec(rest);
    if (kw) { kindWord = KIND_WORDS[kw[0].replace(/\.$/, "").toLowerCase()] || null; }
    if (m) {
      out.sec = m[1];
      if (m[3] !== undefined) {
        // 7.2.2-11 (exercise), or 7.2.2.1.12 meaning exercise 12 only when asked for one
        if (m[2] && /[-:]|ex/.test(m[2])) { out.num = m[3]; out.kind = "ex"; }
        else if (kindWord === "ex") { out.num = m[3]; out.kind = "ex"; }
        else out.sec = m[1] + "." + m[3];
      } else if (m[4] || m[5]) {
        out.letter = (m[4] || m[5]).toUpperCase().replace("'", "'");
      }
      rest = rest.replace(m[0], " ");
    }
    if (kindWord && !out.kind) out.kind = kindWord === "page" ? null : kindWord;
    if (kw) rest = rest.replace(kw[0], " ");
    // "Algorithm X", "Theorem E", "exercise 12" (with or without a section elsewhere)
    if (!out.letter && out.kind && out.kind !== "ex" && out.kind !== "sec") {
      var l = /(?:^|\s)([A-Za-z](?:[$+*]|')?)(?=$|\s)/.exec(primes(rest));
      if (l) { out.letter = l[1].toUpperCase(); rest = rest.replace(l[0], " "); }
    }
    if (out.kind === "ex" && !out.num) {
      var n = /(?:^|\s)(\d+)(?=$|\s)/.exec(rest);
      if (n) { out.num = n[1]; rest = rest.replace(n[0], " "); }
    }
    if (out.sec && /^\d+$/.test(out.sec) && !out.letter && !out.num && !out.kind && rest.trim()) {
      // a lone number among words is a word, not a section
      out.words.push(out.sec); out.sec = null;
    }
    out.words = out.words.concat(norm(rest).split(/[^a-z0-9$+'-]+/).filter(function (t) { return t && t.length > 0 && !/^[-'.]+$/.test(t); }));
    if (out.letter) out.letter = primes(out.letter);
    return out;
  }

  function describe(p) {
    var bits = [];
    if (p.id && !p.sec) return "record id " + p.id;
    if (p.sec) bits.push("§" + p.sec);
    var kn = { alg: "Algorithm", prog: "Program", thm: "Theorem", lemma: "Lemma", cor: "Corollary", fig: "Figure", table: "Table", ex: "Exercise", sec: "Section" };
    if (p.letter) bits.push((kn[p.kind] || "item") + " " + p.letter);
    if (p.num) bits.push("Exercise " + p.num);
    if (p.page) bits.push("page " + p.page);
    if (p.work) bits.push("in " + p.work); else if (p.sec || p.letter || p.num) bits.push("in every work");
    if (p.words.length) bits.push("“" + p.words.join(" ") + "”");
    return bits.join(" · ");
  }

  function letterOf(rec) { return primes(String(rec.n || "")); }

  // A concept's statements (records of type "statement", carrying the concept id in `cid`) extend
  // the words that find the concept itself; computed once per index.
  function bodies(index) {
    if (index.__kfBodies) return index.__kfBodies;
    var b = {};
    for (var i = 0; i < index.length; i++) {
      var r = index[i];
      if (r.t === "statement" && r.cid) b[r.cid] = (b[r.cid] || "") + " " + r.x;
    }
    Object.defineProperty(index, "__kfBodies", { value: b, enumerable: false });
    return b;
  }

  function score(rec, p, qn, body) {
    var s = 0;
    var t = rec.t;
    if (p.id && (norm(rec.id) === p.id || (rec.k || []).some(function (k) { return norm(k) === p.id; }))) return 1000;
    if (p.work && rec.w && rec.w !== p.work && t !== "concept") {
      if (p.sec || p.letter || p.num || p.page) return 0;
    }
    var secMatch = p.sec && rec.s && normSec(rec.s) === normSec(p.sec);
    if (p.sec && !p.letter && !p.num && !p.page) {
      if (t === "section" && secMatch) s = 800;
    } else if (p.sec && p.letter) {
      if (secMatch && (t === "algorithm" || t === "program" || t === "theorem" || t === "figure" || t === "table") && letterOf(rec).toUpperCase() === p.letter.toUpperCase()) {
        s = 900;
        if (p.kind && ITEM_KIND[p.kind] && ITEM_KIND[p.kind].indexOf(rec.c) < 0) s = 0;
        if (!p.kind && rec.c !== "alg") s -= 40; // a bare 7.2.2.1X most often means the algorithm
      }
    } else if (p.sec && p.num) {
      if (secMatch && t === "exercise" && String(rec.n) === String(p.num)) s = 900;
    } else if (!p.sec && p.letter && p.kind) {
      if ((t === "algorithm" || t === "program" || t === "theorem" || t === "figure" || t === "table") && ITEM_KIND[p.kind] && ITEM_KIND[p.kind].indexOf(rec.c) >= 0 && letterOf(rec).toUpperCase() === p.letter.toUpperCase()) s = 600;
    } else if (!p.sec && p.num && p.kind === "ex" && p.work) {
      if (t === "exercise" && String(rec.n) === String(p.num)) s = 600;
    }
    if (p.page && p.work && !p.sec && !p.letter && !p.num) {
      if (rec.w === p.work && t !== "work" && t !== "section" && pageIn(rec.p, p.page)) s = Math.max(s, t === "erratum" ? 720 : 700);
      if (rec.w === p.work && t === "section" && pageIn(rec.p, p.page)) s = Math.max(s, 650);
    }
    if (!p.sec && !p.letter && !p.num && !p.page && p.work && !p.words.length) {
      if (t === "work" && rec.id === p.work) s = 900;
      else if (t === "section" && rec.w === p.work) s = 500;
    }
    if (p.words.length) {
      var hay = norm([rec.l, (rec.k || []).join(" "), rec.x || "", rec.id, (rec.t === "concept" && body && body[rec.id]) || ""].join(" "));
      var all = p.words.every(function (w) { return hay.indexOf(w) >= 0; });
      if (all) {
        var lab = norm(rec.l);
        var ws = 100;
        if ((rec.k || []).some(function (k) { return norm(k) === qn; }) || lab === qn) ws = 850;
        else if (lab.indexOf(p.words.join(" ")) >= 0) ws = 300;
        else if (p.words.every(function (w) { return lab.indexOf(w) >= 0; })) ws = 200;
        if (t === "concept") ws += 30;
        if (t === "work") ws += 20;
        if (t === "exercise" || t === "subsection") ws -= 40;
        if (t === "statement") ws -= 20;
        if (s > 0) s += 30; else if (!p.sec && !p.letter && !p.num && !p.page) s = ws;
      } else if (s > 0 && !p.sec && !p.letter) {
        s = 0;
      }
    }
    if (s > 0 && p.work && rec.w === p.work) s += 50;
    return s;
  }

  var TYPE_ORDER = { work: 0, section: 1, algorithm: 2, program: 3, theorem: 4, exercise: 5, figure: 6, table: 7, subsection: 8, concept: 9, statement: 10, erratum: 11, finding: 12 };

  function search(index, q, limit) {
    var p = parse(q);
    var qn = norm(q);
    if (!p.raw) return { parsed: p, results: [] };
    // "exercise 7.2.2.1.12": the last component may be the exercise number
    var alt = null;
    if (p.kind === "ex" && !p.num && p.sec && p.sec.indexOf(".") > 0) {
      alt = Object.assign({}, p, { sec: p.sec.slice(0, p.sec.lastIndexOf(".")), num: p.sec.slice(p.sec.lastIndexOf(".") + 1) });
    }
    var res = [];
    var body = p.words.length ? bodies(index) : null;
    for (var i = 0; i < index.length; i++) {
      var s = score(index[i], p, qn, body);
      if (alt) s = Math.max(s, score(index[i], alt, qn, body));
      if (s > 0) res.push({ rec: index[i], score: s, i: i });
    }
    if (alt && res.some(function (x) { return x.rec.t === "exercise"; })) p = alt;
    res.sort(function (a, b) { return b.score - a.score || (TYPE_ORDER[a.rec.t] - TYPE_ORDER[b.rec.t]) || a.i - b.i; });
    return { parsed: p, results: res.slice(0, limit || 80) };
  }

  return { parse: parse, search: search, describe: describe, pageIn: pageIn, norm: norm };
});
