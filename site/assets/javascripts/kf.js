// The site's small enhancements; every page works without them. Re-run on each instant
// navigation (document$). Citation copying, row citations, the concept filters and the
// locator search page (ranking in find-core.js).
(function () {
  "use strict";

  function copy(text, btn) {
    function done() {
      var old = btn.textContent;
      btn.textContent = "Copied";
      btn.setAttribute("data-done", "");
      setTimeout(function () { btn.textContent = old; btn.removeAttribute("data-done"); }, 1400);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) navigator.clipboard.writeText(text).then(done, function () { prompt("Copy:", text); });
    else prompt("Copy:", text);
  }

  function citations() {
    document.querySelectorAll(".kf-copy[data-copy]").forEach(function (b) {
      if (b.dataset.kfBound) return;
      b.dataset.kfBound = "1";
      b.addEventListener("click", function () { copy(b.getAttribute("data-copy"), b); });
    });
    document.querySelectorAll("tr[data-cite]").forEach(function (tr) {
      if (tr.dataset.kfBound) return;
      tr.dataset.kfBound = "1";
      var td = tr.querySelector("td");
      if (!td) return;
      var b = document.createElement("button");
      b.type = "button";
      b.className = "kf-copy kf-row-cite";
      b.textContent = "cite";
      b.setAttribute("aria-label", "Copy a citation for " + td.textContent.trim());
      b.addEventListener("click", function () { copy(tr.getAttribute("data-cite"), b); });
      td.appendChild(b);
    });
  }

  function filters() {
    document.querySelectorAll(".kf-filter[data-target]").forEach(function (box) {
      if (box.dataset.kfBound) return;
      box.dataset.kfBound = "1";
      box.hidden = false;
      var target = document.getElementById(box.getAttribute("data-target"));
      if (!target) return;
      var rows = target.querySelectorAll("tbody tr");
      function apply() {
        var on = {};
        box.querySelectorAll("button[aria-pressed=true]").forEach(function (b) {
          (on[b.dataset.k] = on[b.dataset.k] || []).push(b.dataset.v);
        });
        rows.forEach(function (tr) {
          var show = Object.keys(on).every(function (k) {
            var have = (tr.getAttribute("data-" + k) || "").split(" ");
            return on[k].some(function (v) { return have.indexOf(v) >= 0; });
          });
          tr.hidden = !show;
        });
      }
      box.querySelectorAll("button").forEach(function (b) {
        b.addEventListener("click", function () {
          b.setAttribute("aria-pressed", b.getAttribute("aria-pressed") === "true" ? "false" : "true");
          apply();
        });
      });
    });
  }

  var TYPE_LABEL = { work: "work", section: "section", subsection: "heading", algorithm: "algorithm", program: "program", theorem: "theorem", exercise: "exercise", figure: "figure", table: "table", concept: "concept", statement: "statement", erratum: "erratum", finding: "research finding" };

  function finder() {
    var box = document.querySelector(".kf-find");
    if (!box || box.dataset.kfBound || !window.KFFind) return;
    box.dataset.kfBound = "1";
    var input = box.querySelector("input");
    var status = box.querySelector(".kf-find__status");
    var list = box.querySelector(".kf-find__results");
    var indexUrl = new URL(box.getAttribute("data-index"), location.href);
    var siteRoot = new URL("../", indexUrl);
    var index = null;
    status.textContent = "Loading the locator index…";
    fetch(indexUrl).then(function (r) { return r.json(); }).then(function (data) {
      index = data.records;
      status.textContent = index.length + " records indexed. Type a locator or words.";
      var q = new URLSearchParams(location.search).get("q");
      if (q) { input.value = q; run(); }
    }, function () { status.textContent = "The locator index could not be loaded."; });

    function esc(s) { var d = document.createElement("div"); d.textContent = s == null ? "" : String(s); return d.innerHTML; }

    function run() {
      if (!index) return;
      var q = input.value;
      var url = new URL(location.href);
      if (q) url.searchParams.set("q", q); else url.searchParams.delete("q");
      history.replaceState(null, "", url);
      var r = window.KFFind.search(index, q, 80);
      list.innerHTML = "";
      if (!q.trim()) { status.textContent = index.length + " records indexed."; return; }
      var desc = window.KFFind.describe(r.parsed);
      if (!r.results.length) {
        status.innerHTML = "Nothing in the inventory matches <strong>" + esc(desc || q) + "</strong>. The item may not be inventoried yet: see <a href=\"" + siteRoot.href + "coverage/\">coverage</a>.";
        return;
      }
      var top = r.results[0].score;
      var sameRank = r.results.filter(function (x) { return x.score >= 600 && x.score >= top - 60; }).length;
      status.innerHTML = r.results.length + (r.results.length === 80 ? "+" : "") + " result" + (r.results.length === 1 ? "" : "s") + " for <strong>" + esc(desc) + "</strong>" +
        (sameRank > 1 && r.results[0].rec.t !== "concept" ? ". The locator exists in " + sameRank + " records (editions or works); choose the one you mean." : ".");
      var frag = document.createDocumentFragment();
      r.results.forEach(function (x) {
        var rec = x.rec;
        var li = document.createElement("li");
        var fam = rec.w ? (rec.w === "v1f1" ? "v1f1" : (/^v(\d)/.exec(rec.w) ? "v" + /^v(\d)/.exec(rec.w)[1] : "v4")) : "none";
        li.innerHTML = '<div class="kf-res__head"><span class="kf-k">' + esc(TYPE_LABEL[rec.t] || rec.t) + "</span>" +
          (rec.w ? ' <span class="kf-wid kf-fam-' + fam + (/^pf/.test(rec.w) ? " kf-wid--draft" : "") + '">' + esc(rec.w) + "</span>" : "") +
          ' <a class="kf-res__label" href="' + siteRoot.href + rec.u + '">' + esc(rec.l) + "</a>" +
          (rec.s && rec.t !== "section" ? ' <span class="kf-aside">§' + esc(rec.s) + "</span>" : "") +
          (rec.p ? ' <span class="kf-aside">p. ' + esc(rec.p) + "</span>" : "") + "</div>" +
          (rec.x ? '<p class="kf-res__ctx">' + esc(rec.x) + "</p>" : "");
        frag.appendChild(li);
      });
      list.appendChild(frag);
    }
    var t;
    input.addEventListener("input", function () { clearTimeout(t); t = setTimeout(run, 120); });
  }

  function init() { citations(); filters(); finder(); }
  if (window.document$ && typeof window.document$.subscribe === "function") window.document$.subscribe(init);
  else document.addEventListener("DOMContentLoaded", init);
})();
