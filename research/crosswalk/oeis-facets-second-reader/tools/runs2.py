"""Second reader's run extraction (rule 4), written without reading the first reader's runs.py:
runs of >= 5 integers separated by commas (thousands separators kept inside a number when
grouped in threes) in a concept's summary and content texts, with their locator and context."""
import re, sys, tomllib
NUM = r'\d{1,3}(?:,\d{3})+(?!\d)|\d+'
RUN = re.compile(rf'(?:(?:{NUM})\s*,\s*){{4,}}(?:{NUM})')
for c in sys.argv[1:]:
    d = tomllib.load(open(f'inventory/concepts/{c}.toml', 'rb'))
    texts = [('summary', d.get('summary', ''))] + [(x.get('at', '?'), x.get('text', '')) for x in d.get('content', [])]
    for at, t in texts:
        for m in RUN.finditer(t):
            print(f'{c}\t{at}\t{m.group()}\t{t[max(0, m.start()-110):m.start()].strip()}')
