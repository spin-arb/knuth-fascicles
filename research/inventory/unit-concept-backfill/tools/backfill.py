"""Make units' defines/uses and concepts' defined_in/occurs_in mutual.

Usage (from the repository root):
    python3 -I research/inventory/unit-concept-backfill/tools/backfill.py --check
    python3 -I research/inventory/unit-concept-backfill/tools/backfill.py --write [--base SHA]

--check prints every mismatch under the rule frozen in ../LOG.md and exits 1 if there is any.
--write repairs them: concept locators missing from a unit are added to the unit's defines/uses;
unit entries a concept does not back are mirrored into the concept (defines -> defined_in,
uses -> occurs_in) with the unit record's standing, logged in ../data/mirrored.tsv; a uses entry
whose concept is defined in the unit moves to defines. Nothing is deleted. Entries naming no
concept record are dangling (validator rule concept-ref) and are only counted.
Standard library only.
"""
import argparse, csv, glob, os, re, subprocess, sys, tomllib

ROOT = os.getcwd()
INV = os.path.join(ROOT, 'inventory')
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MIRRORED = os.path.join(HERE, 'data', 'mirrored.tsv')
REL_HERE = os.path.relpath(HERE, ROOT)
UNIT_NOTE = f'# derived from and checked against the concept records ({REL_HERE}/)'
CONCEPT_NOTE = (f'# locators mirrored 2026-12-08 from unit records\' defines/uses lists, not a new reading; '
                f'standing and basis per locator: {REL_HERE}/data/mirrored.tsv')


def unit_of(loc):
    parts = loc.split(':')
    if len(parts) < 2 or re.fullmatch(r'p[^:]*', parts[1]):
        return None  # a work or page locator names no unit
    return ':'.join(parts[:2])


def load():
    concepts, units = {}, {}
    for f in sorted(glob.glob(INV + '/concepts/*.toml')):
        with open(f, 'rb') as fh:
            d = tomllib.load(fh)
        concepts[d['id']] = (f, d)
    for f in sorted(glob.glob(INV + '/units/*/*.toml')):
        if f.endswith('/_work.toml'):
            continue
        with open(f, 'rb') as fh:
            d = tomllib.load(fh)
        units[d['id']] = (f, d)
    return concepts, units


def expected(concepts, units):
    """Per unit, the concepts that belong in defines and in uses."""
    D = {u: set() for u in units}
    S = {u: set() for u in units}
    for k, (_, c) in concepts.items():
        di = {unit_of(x) for x in c.get('defined_in', []) or []} - {None}
        oi = {unit_of(x) for x in c.get('occurs_in', []) or []} - {None}
        for u in di & set(units):
            D[u].add(k)
        for u in (oi - di) & set(units):
            S[u].add(k)
    return D, S


def mismatches(concepts, units):
    D, S = expected(concepts, units)
    out, dangling = [], []
    for u, (f, d) in sorted(units.items()):
        de, us = list(d.get('defines', []) or []), list(d.get('uses', []) or [])
        for k in de + us:
            if k not in concepts:
                dangling.append((u, k))
        for k in sorted(D[u] - set(de)):
            kind = 'defined-listed-as-uses' if k in us else 'missing-defines'
            out.append((kind, u, k))
        for k in sorted(S[u] - set(us) - set(de)):
            out.append(('missing-uses', u, k))
        for k in de:
            if k in concepts and k not in D[u]:
                out.append(('unbacked-defines' if k not in S[u] else 'defines-but-only-occurs', u, k))
        for k in us:
            if k in concepts and k not in S[u] and k not in D[u]:
                out.append(('unbacked-uses', u, k))
    return out, dangling


LIST_RE = r'^({key}) = \[(.*?)\][ \t]*(#[^\n]*)?$'


def get_list(text, key):
    m = re.search(LIST_RE.format(key=key), text, re.M | re.S)
    if not m:
        raise SystemExit(f'no {key} list')
    return m


def set_list(text, key, values, note=None):
    m = get_list(text, key)
    multiline = '\n' in m.group(2)
    if multiline:
        body = '[\n' + ''.join(f'  "{v}",\n' for v in values) + ']'
    else:
        body = '[' + ', '.join(f'"{v}"' for v in values) + ']'
    comment = m.group(3)
    if note is not None and (comment is None or 'not restated here' in comment):
        comment = note
    line = f'{key} = {body}' + (f'  {comment}' if comment else '')
    return text[:m.start()] + line + text[m.end():]


def write(concepts, units, base):
    D, S = expected(concepts, units)
    mirrored = []
    # 1. mirror unbacked unit entries into the concepts (before deriving the unit side)
    add = {}  # concept -> {field: [locators]}
    for u, (f, d) in sorted(units.items()):
        for lst, field in (('defines', 'defined_in'), ('uses', 'occurs_in')):
            for k in d.get(lst, []) or []:
                if k not in concepts or k in D[u] or k in S[u]:
                    continue
                add.setdefault(k, {}).setdefault(field, []).append(u)
                rel = os.path.relpath(f, ROOT)
                mirrored.append([k, field, u, lst, d.get('standing', 'unknown'), f'{rel}@{base}'])
    for k, fields in add.items():
        f, c = concepts[k]
        text = open(f, encoding='utf-8').read()
        for field, locs in fields.items():
            cur = list(c.get(field, []) or [])
            text = set_list(text, field, cur + [x for x in sorted(set(locs)) if x not in cur])
        if CONCEPT_NOTE not in text:
            text = text.rstrip('\n') + '\n' + CONCEPT_NOTE + '\n'
        open(f, 'w', encoding='utf-8').write(text)
    concepts, units = load()
    D, S = expected(concepts, units)
    # 2. derive the unit side
    changed = 0
    for u, (f, d) in sorted(units.items()):
        de, us = list(d.get('defines', []) or []), list(d.get('uses', []) or [])
        new_de = de + sorted(D[u] - set(de))
        new_us = [k for k in us if k not in D[u]]  # defined here: belongs in defines
        new_us += sorted(S[u] - set(new_us) - set(new_de))
        if (new_de, new_us) == (de, us):
            continue
        text = open(f, encoding='utf-8').read()
        if new_de != de:
            text = set_list(text, 'defines', new_de, UNIT_NOTE)
        if new_us != us:
            text = set_list(text, 'uses', new_us, UNIT_NOTE)
        open(f, 'w', encoding='utf-8').write(text)
        changed += 1
    if mirrored:
        new = not os.path.exists(MIRRORED)
        with open(MIRRORED, 'a', newline='') as fh:
            w = csv.writer(fh, delimiter='\t', lineterminator='\n')
            if new:
                w.writerow(['concept', 'field', 'locator', 'from_unit_list', 'standing', 'basis'])
            w.writerows(mirrored)
    print(f'mirrored {len(mirrored)} unit entries into {len(add)} concepts; rewrote {changed} units')


def main():
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--check', action='store_true')
    g.add_argument('--write', action='store_true')
    ap.add_argument('--base', help='commit the unit records were read at (default: HEAD)')
    a = ap.parse_args()
    concepts, units = load()
    if a.write:
        base = a.base or subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True,
                                        check=True).stdout.strip()
        write(concepts, units, base)
        concepts, units = load()
    out, dangling = mismatches(concepts, units)
    for row in out:
        print('\t'.join(row))
    print(f'{len(out)} mismatch(es); {len(dangling)} dangling unit entr(y/ies) left to concept-ref: '
          + ', '.join(f'{u} {k}' for u, k in dangling), file=sys.stderr)
    return 1 if out else 0


if __name__ == '__main__':
    sys.exit(main())
