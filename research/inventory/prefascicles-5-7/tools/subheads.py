#!/usr/bin/env python3
"""Run-in subsection headings of a pre-fascicle, located by printed page.

Combines psbold.py's bold runs (cmbx10@10) with the PDF text layer (for word spacing) and the
structure JSON of initial-research-surface/tools/prefascicle.py (for printed folios and regions).
A heading is a bold run that ends with '.', starts a line of the main text, and is not an item
label (Algorithm, step, Theorem, Lemma, Corollary, Program, Fig., Table, exercise number).

Usage: subheads.py FILE.ps FILE.layout.txt STRUCT.json > heads.tsv
"""
import json, re, subprocess, sys, os

ITEM = re.compile(r'^(Algorithm|Theorem|Lemma|Corollary|Program|Fig|Table|[A-Z][+$*′\']?\d+\*?\.|\d|\*?\d)')

def main():
    ps, layout, struct = sys.argv[1:4]
    here = os.path.dirname(os.path.abspath(__file__))
    out = subprocess.run([sys.executable, '-I', os.path.join(here, 'psbold.py'), ps],
                         capture_output=True, text=True, check=True).stdout
    pages = open(layout, encoding='utf-8').read().split('\f')
    st = json.load(open(struct))
    folio = {p['pdf_page']: (p['page'], p['region']) for p in st['pages']}
    print('pdf_page\tpage\tregion\theading\tsection_number')
    for line in out.splitlines():
        pdfp, run, after = (line.split('\t') + ['', ''])[:3]
        pdfp = int(pdfp)
        run = run.strip()
        if not run.endswith('.') or ITEM.match(run) or len(run) < 4:
            continue
        text = pages[pdfp - 1] if pdfp - 1 < len(pages) else ''
        pat = r'\s*'.join(re.escape(ch) for ch in run.replace(' ', ''))
        m = re.search(r'(?m)^\s*(' + pat + ')', text)
        if not m:
            heading, ok = run, False
        else:
            heading, ok = re.sub(r'\s+', ' ', m.group(1)), True
        page, region = folio.get(pdfp, ('unknown', 'unknown'))
        sec = re.match(r'^(\d+(?:\.\d+)+)\.\s*(.*)$', heading)
        print(f"{pdfp}\t{page}\t{region}\t{heading if ok else heading + ' [spacing unrecovered]'}\t{sec.group(1) if sec else ''}")

if __name__ == '__main__':
    main()
