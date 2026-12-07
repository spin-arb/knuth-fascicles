"""Extract OEIS lines that cite Volume 4A with a page number; parse page(s), section and item.
Usage: python3 -I tools/extract.py RAWDIR > data/citations.tsv
Columns: anum, field, idx (line index within the field), sha256 of the line, section, item_kind,
item_n, pages, parse_note, line (truncated to the citation clause, at most 200 chars).
Nothing is interpreted beyond the regexes below; ambiguous lines are flagged in parse_note."""
import glob, hashlib, json, re, sys
seen = {}
for f in sorted(glob.glob(sys.argv[1] + '/*.json')):
    body = open(f, 'rb').read()
    for e in (json.loads(body) or []) if body.strip() not in (b'', b'null') else []:
        seen.setdefault(e['number'], e)
VOL = re.compile(r'vol(?:ume)?\.?\s*4\s*A\b', re.I)
FASC = re.compile(r'fasc|pre-?fascicle|vol(?:ume)?\.?\s*4\s*,', re.I)
PAGE = re.compile(r'\b(?:pp?\.|pages?)\s*(\d{1,3}(?:\s*[-–]+\s*\d{1,3})?(?:\s*(?:,|and)\s*\d{1,3}(?:\s*[-–]+\s*\d{1,3})?)*)', re.I)
SECT = re.compile(r'(?:Section|Sect\.|§)\s*(7(?:\.\d+)*)', re.I)
ITEM_I = re.compile(r'\b(exercises?|problems?|answers?|solution to (?:problem|exercise)|table|eq\.|equation|figure|fig\.)\s*\(?([A-Z]?-?\d+[a-z]?)', re.I)
ALGO = re.compile(r'\b([Aa]lgorithm|[Tt]heorem)\s+([A-Z])\b')
print('anum\tfield\tidx\tline_sha256\tsection\titem_kind\titem_n\tpages\tparse_note\tline')
for num in sorted(seen):
    e = seen[num]
    for field in ('reference', 'comment', 'formula', 'example'):
        for idx, line in enumerate(e.get(field, []) or []):
            m = VOL.search(line)
            if not m:
                continue
            clause = line[m.start():]
            # stop at the next citation of another work
            cut = re.search(r';\s+(?=[A-Z][a-z]+ [A-Z]\.|See )', clause)
            if cut:
                clause = clause[:cut.start()]
            notes = []
            if FASC.search(clause):
                notes.append('names-fascicle')
            if re.search(r'Vol(?:ume)?\.?\s*4\s*B', clause, re.I):
                notes.append('also-4B')
            pms = list(PAGE.finditer(clause))
            if not pms:
                continue
            sm = SECT.search(clause)
            im = ITEM_I.search(clause) or ALGO.search(clause)
            kind = num_ = ''
            target = None
            if im:
                kind = re.sub(r's$', '', im.group(1).lower().replace('solution to ', 'answer-').rstrip('.'))
                num_ = im.group(2)
                after = [pm for pm in pms if pm.start() > im.end()]
                # "See also exercise 2, p. 471": the item takes the page clause that follows it when the
                # page clause before it is separated by a sentence break; otherwise the first page clause.
                if after and '.' in clause[pms[0].end():im.start()].replace('pp.', '').replace('p.', '') and pms[0].start() < im.start():
                    target = after
                else:
                    target = [pms[0]]
            sha = hashlib.sha256(line.encode()).hexdigest()[:16]
            if re.search(r'\b(?:Integers|J\.|Journal|Proc)\b.*\bp\.', clause):
                notes.append('page-may-belong-to-another-work')
            groups = []
            if target is None:
                groups.append(([pms[0]], '', ''))
            elif target == [pms[0]]:
                groups.append(([pms[0]], kind, num_))
            else:
                groups.append(([pms[0]], '', ''))
                groups.append((target, kind, num_))
            for pmlist, k, n in groups:
                pages = ','.join(re.sub(r'\s+', '', pm.group(1)).replace('\u2013', '-').replace('and', ',') for pm in pmlist)
                print('\t'.join(['A%06d' % num, field, str(idx), sha, sm.group(1) if sm else '', k, n, pages,
                                 ','.join(notes), clause[:200].replace('\t', ' ')]))
