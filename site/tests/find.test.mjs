// Representative locator queries against the generated index (python3 site/build.py first):
//   node site/tests/find.test.mjs
// Each case states what the top results must be. Run by the site workflow.
import { createRequire } from "node:module";
import { readFileSync } from "node:fs";
import { fileURLToPath } from "node:url";
import path from "node:path";

const here = path.dirname(fileURLToPath(import.meta.url));
const require = createRequire(import.meta.url);
const F = require(path.join(here, "../assets/javascripts/find-core.js"));
const index = JSON.parse(readFileSync(path.join(here, "../_build/docs/data/locators.json"), "utf8")).records;

const show = (q) => {
  const r = F.search(index, q, 8);
  console.log(`\n${q}  =>  ${F.describe(r.parsed)}`);
  for (const x of r.results) console.log(`  ${x.score}\t${x.rec.t}\t${x.rec.id}\t${x.rec.l}`);
};

// [query, predicate over the results, description]
const cases = [
  ["7.2.2.1", (r) => r[0]?.rec.id === "v4b:7.2.2.1" && r.some((x) => x.rec.id === "v4f5:7.2.2.1") && r.some((x) => x.rec.id === "pf5c:7.2.2.1"), "section by number (hardcover first in shelf order, printed fascicle and draft also found)"],
  ["7.2.2.1X", (r) => r[0]?.rec.id === "v4b:7.2.2.1:alg-X" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:alg-X") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:alg-X"), "section+letter is the algorithm"],
  ["Algorithm 7.2.2.1X", (r) => r[0]?.rec.id === "v4b:7.2.2.1:alg-X" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:alg-X") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:alg-X"), "spelled out"],
  ["alg 7.2.2.1 x", (r) => r[0]?.rec.id === "v4b:7.2.2.1:alg-X" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:alg-X") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:alg-X"), "lower case, spaced"],
  ["algorithm X", (r) => r.length > 1 && r.every((x) => x.rec.t === "algorithm" && x.rec.n.toUpperCase() === "X"), "every Algorithm X"],
  ["pf5c 7.2.2.1X", (r) => r[0]?.rec.id === "pf5c:7.2.2.1:alg-X", "work-qualified"],
  ["pf5c:7.2.2.1:alg-X", (r) => r[0]?.rec.id === "pf5c:7.2.2.1:alg-X", "record id"],
  ["Theorem 7.2.2.1E", (r) => r[0]?.rec.id === "v4b:7.2.2.1:thm-E" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:thm-E") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:thm-E"), "theorem"],
  ["Lemma 2.3.1P", (r) => r[0]?.rec.id === "v1:2.3.1:lemma-P", "lemma in Volume 1"],
  ["exercise 7.2.2.1-12", (r) => r[0]?.rec.id === "v4b:7.2.2.1:ex-12" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:ex-12") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:ex-12"), "exercise"],
  ["7.2.2.1-12", (r) => r[0]?.rec.id === "v4b:7.2.2.1:ex-12" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:ex-12") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:ex-12"), "exercise, Knuth's dash"],
  ["ex 7.2.2.1.12", (r) => r[0]?.rec.id === "v4b:7.2.2.1:ex-12" && r.some((x) => x.rec.id === "v4f5:7.2.2.1:ex-12") && r.some((x) => x.rec.id === "pf5c:7.2.2.1:ex-12"), "exercise, dotted"],
  ["pf5c p.36", (r) => r.some((x) => x.rec.id === "pf5c:7.2.2.1:thm-E"), "page in a work"],
  ["v1 p. 329", (r) => r.some((x) => x.rec.id === "v1:2.3.1:lemma-P"), "page in Volume 1"],
  ["1.3.1´", (r) => r[0]?.rec.id === "v1f1:1.3.1´", "primed section, acute"],
  ["1.3.1'", (r) => r[0]?.rec.id === "v1f1:1.3.1´", "primed section, apostrophe"],
  ["4f2.28", (r) => r.some((x) => x.rec.t === "erratum" && x.rec.w === "v4f2"), "errata notation"],
  ["DLX", (r) => r[0]?.rec.id === "dancing-links", "concept alias"],
  ["dancing links", (r) => r[0]?.rec.id === "dancing-links", "concept label"],
  ["pf5c", (r) => r[0]?.rec.id === "pf5c", "work id"],
  ["fasc5c", (r) => r[0]?.rec.id === "pf5c", "Knuth's file name"],
  ["volume 4 fascicle 5", (r) => r[0]?.rec.id === "v4f5", "work in words"],
  ["2.3.1", (r) => r[0]?.rec.id === "v1:2.3.1", "Volume 1 section"],
  // the draft (pf6a), the printed fascicle (v4f6) and Volume 4B all carry Algorithm 7.2.2.2D, at equal score
  ["7.2.2.2D", (r) => ["v4b:7.2.2.2:alg-D", "pf6a:7.2.2.2:alg-D", "v4f6:7.2.2.2:alg-D"].includes(r[0]?.rec.id) && ["v4b:7.2.2.2:alg-D", "pf6a:7.2.2.2:alg-D", "v4f6:7.2.2.2:alg-D"].every((id) => r.some((x) => x.rec.id === id)), "SAT algorithm D"],
  ["7.2.2.4B", (r) => r[0]?.rec.id === "pf8a:7.2.2.4:alg-B", "Hamiltonian algorithm B"],
  ["MPR", (r) => r[0]?.rec.id === "v4b:mpr" && r.some((x) => x.rec.id === "v4f5:mpr") && r.some((x) => x.rec.id === "pf5a:mpr"), "unnumbered section"],
  ["satisfiability", (r) => r.slice(0, 5).some((x) => x.rec.id === "satisfiability-problem" || x.rec.id === "pf6a:7.2.2.2"), "words"],
  ["7.2.2.1Q", (r) => r.length === 0, "no such algorithm: nothing invented"],
  // words that occur only in concepts' content statements find the concept and the statement
  ["Gompertz", (r) => r[0]?.rec.id === "algorithm-7-2-2-1x" && r.some((x) => x.rec.id === "algorithm-7-2-2-1x#cost-2"), "statement-only term finds its concept"],
  ["organ-pipe", (r) => ["algorithm-7-2-2-1x", "mrv-heuristic", "primary-and-secondary-items"].every((id) => r.some((x) => x.rec.t === "concept" && x.rec.id === id)), "statement term in several concepts"],
];

let fail = 0;
for (const [q, ok, what] of cases) {
  const r = F.search(index, q, 80).results;
  const pass = ok(r);
  if (!pass) { fail++; console.log(`FAIL ${what}: ${q}`); show(q); }
  else console.log(`ok   ${what}: ${q} -> ${r[0] ? r[0].rec.id : "(none)"}${r.length > 1 ? ` (+${r.length - 1})` : ""}`);
}
if (process.argv[2]) show(process.argv.slice(2).join(" "));
console.log(`\n${cases.length - fail} of ${cases.length} locator queries pass`);
process.exit(fail ? 1 : 0);
