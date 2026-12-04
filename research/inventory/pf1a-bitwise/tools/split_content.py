"""Split each condensed summary into a short summary plus located `content` statements.

Paragraph i of a record's condensation becomes one content entry; its kind comes from its
leading word (KIND_BY_LEAD) or, for the first paragraph, from the record type; `at` is the first
page the paragraph cites (else the record's first cited page); evidence lists every page cited.
OVERRIDES fixes kinds by (id, paragraph index) where the lead word misleads.
"""
import re

KIND_BY_LEAD = [
    (r"^(Contract|Problem)\b", "contract"), (r"^Statement\b", "theorem"),
    (r"^(Proof|Reason|Why)\b", "proof"), (r"^(Steps|Mechanism|Method|Computation|Routing|Navigation|Rule|Gillies|Bytewise|Eight bytes|Delta-shift|Single swap|Subcube|Exact flags|Simulation|Store|Use|Uses|Operative|Payoff|Preprocessed|Merge|Fewer|MMIX|Digitize|Work with|Treat|Search space|Vectors|Answer|Code|Codes|Splitting|With|Divide|Behaviour)\b", "method"),
    (r"^(Algebra|Recurrence|Bridges|Containment|Shifts|Key law|Key facts|Mathematical consequence)\b", "formula"),
    (r"^(Cost|Costs|Running)\b", "cost"), (r"^(Example|Worked|Examples)\b", "example"),
    (r"^(Lower bound|Lower bounds)\b", "theorem"), (r"^(Open|Caveat|Practicality|Special cases)\b", "limitation"),
    (r"^(Known solutions|Credited|Earlier)\b", "history"), (r"^(Assumption|Assumptions)\b", "assumption"), (r"^Invariant\b", "invariant"),
    (r"^(Model|Fact|Statement)\b", "theorem"),
]
FIRST_KIND = {"algorithm": "contract", "theorem": "theorem", "problem": "definition", "machine": "definition"}
# Equation number -> printed page where the display's number is printed (from the -raw text;
# re-read for 36 cited equations by accuracy_check.py). Multi-line displays carry the page of
# their number.
EQ_PAGE = {int(a): b for a, b in (x.split(":") for x in """1:2 2:2 3:2 4:3 5:3 6:3 7:3 8:3 9:3 10:3 11:3 12:3 13:3 14:3 15:3 16:3 17:3 18:3 19:3 20:3 21:3 22:4 23:4 24:4 25:5 26:5 27:5 28:5 29:6 30:6 31:6 32:8 33:8 34:8 35:8 36:8 37:8 38:8 39:8 40:8 41:8 42:8 43:8 44:8 45:8 46:9 47:9 48:9 49:9 50:9 51:9 52:10 53:10 54:10 55:10 56:10 57:11 58:11 59:11 60:11 61:11 62:11 63:12 64:12 65:12 66:12 67:12 68:13 69:13 70:13 71:13 72:14 73:14 74:14 75:15 76:16 77:16 78:16 79:16 80:16 81:17 82:17 83:17 84:18 85:18 86:19 87:19 88:19 89:19 90:20 91:20 92:20 93:21 94:21 95:22 96:22 97:22 98:23 99:23 100:24 101:24 102:24 103:25 104:26 105:26 106:27 107:27 108:27 109:27 110:28 111:29 112:29 113:29 114:29 115:29 116:29 117:29 118:29 119:29 120:30 121:30 122:30 123:30 124:30 125:30 126:30 127:31 128:31 129:31 130:31 131:31 132:32 133:32 134:32 135:33 136:33 137:33 138:33 139:33 140:33 141:34 142:34 143:34 144:35 145:36 146:36 147:36 148:37 149:37 150:38 151:38 152:38 153:39 154:39 155:40 156:40 157:40 158:40 159:41 160:41 161:42 162:43 163:43 164:44 165:44 166:45 167:45 168:45 169:45 170:45 171:46 172:47 173:48 174:49 175:50 176:50 177:50 178:50 179:51 180:51 181:51 182:51 183:51""".split())}
OVERRIDES = {
    ("two-adic-integers", 1): "definition", ("two-adic-integers", 2): "example",
    ("packing-and-unpacking", 2): "example", ("packing-and-unpacking", 3): "cost",
    ("endianness", 2): "example", ("rightmost-bit-operations", 1): "formula",
    ("rightmost-bit-operations", 2): "formula", ("rightmost-bit-operations", 3): "assumption",
    ("magic-masks", 1): "formula", ("perfect-shuffle", 2): "formula",
    ("broadword-chain", 1): "definition", ("basic-ram", 0): "definition",
    ("theorem-7-1-3p-prime", 1): "history", ("algorithm-7-1-3b", 2): "invariant",
    ("sideways-heap", 1): "formula", ("sideways-heap", 2): "formula",
    ("algorithm-7-1-3v", 1): "construction", ("negafibonacci-number-system", 1): "definition",
    ("negafibonacci-number-system", 2): "formula", ("pentagrid", 2): "definition",
    ("pixel-algebra", 1): "formula", ("levialdi-shrinking", 0): "method",
    ("levialdi-shrinking", 1): "theorem", ("edge-parity-filling", 1): "formula",
    ("bitwise-boolean-operations", 4): "formula",
}


def pages(text):
    out = []
    for m in re.finditer(r"pp?\.(\d+)(?:-(\d+))?", text):
        out.append(m.group(1) if not m.group(2) else f"{m.group(1)}-{m.group(2)}")
    if not out:  # fall back on cited equation numbers: "eq. (k)", "eqs. (j)-(k)", "(k)"
        for m in re.finditer(r"\((\d{1,3})\)", text):
            k = int(m.group(1))
            if k in EQ_PAGE:
                out.append(EQ_PAGE[k])
    return out


def split(c, src):
    paras = [p.strip() for p in c["summary"].split("\n") if p.strip()]
    first_pages = pages(c["summary"])
    default = first_pages[0].split("-")[0] if first_pages else None
    content = []
    for i, p in enumerate(paras):
        kind = None
        if i == 0:
            kind = FIRST_KIND.get(c["type"], "definition")
            for pat, k in KIND_BY_LEAD:
                if re.match(pat, p) and k in ("contract", "theorem"):
                    kind = k
        else:
            for pat, k in KIND_BY_LEAD:
                if re.match(pat, p):
                    kind = k
                    break
            kind = kind or "method"
        kind = OVERRIDES.get((c["id"], i), kind)
        ps = pages(p)
        at = (ps[0].split("-")[0] if ps else default)
        ev = f"{src} " + (", ".join("p." + x for x in dict.fromkeys(ps)) if ps else f"p.{default}")
        content.append(dict(kind=kind, text=p, at=f"pf1a:p{at}", standing="observed", evidence=ev))
    first = paras[0]
    m = re.match(r"(.{60,320}?[.;])\s", first + " ")
    summary = first if len(first) <= 340 or not m else m.group(1)
    return summary, content
