"""Typesetting the plain mathematical notation of concept content statements.

The records write mathematics in plain text (inventory/README.md, "Content": our own wording plus
notation such as `x_j`, `x_{l-1}`, `2^(2^d)`, `mu_k`, `<=`). This module typesets that notation
for the site without changing what it says. It is a transliteration, not a parser:

- a *script atom* (a letter, Greek letter name, number or closing parenthesis carrying `_` or `^`
  scripts written without spaces) becomes inline KaTeX; every source character survives except the
  script markers themselves, and parentheses in a script are kept (`X^(t)` is a superscript `(t)`,
  not `t`);
- `^` with spaces around it is the bitwise exclusive-or of the broadword sections and stays text;
- Greek letter names standing alone (`lambda x`, `nu x`, `rho`) become the letters, in math italic;
- a lone lower-case letter (other than the article `a`), or one after a coefficient of one or two
  digits (`2q`, `12n`), is set in math italic;
- `<=`, `>=`, `!=`, `<->`, `<-`, `->`, `+-`, a spaced `~` before a number, `n x m`, a spaced
  ` - ` between operands, a hyphen between a lone letter and a digit (`l-1`) and `..`/`...` take
  their typographic forms;
- anything in single quotes (an MMIX instruction, a word in an example) is left exactly as written.

What it cannot read safely it leaves as text: the record's own convention `x1...xl` for
subscripts, step names (`X4`, `C1$`), bitwise expressions. The Markdown copies and the JSON
exports carry the record's text verbatim; only the HTML is typeset.
"""

from __future__ import annotations

import html
import re

GREEK = [
    "alpha", "beta", "gamma", "delta", "epsilon", "zeta", "eta", "theta", "iota", "kappa", "lambda",
    "mu", "nu", "xi", "pi", "rho", "sigma", "tau", "upsilon", "phi", "chi", "psi", "omega",
]
GREEK_UPPER = ["Gamma", "Delta", "Theta", "Lambda", "Xi", "Pi", "Sigma", "Upsilon", "Phi", "Psi", "Omega"]
GREEK_ALL = set(GREEK) | set(GREEK_UPPER)
GREEK_CHAR = dict(zip(GREEK, "αβγδεζηθικλμνξπρστυφχψω")) | dict(zip(GREEK_UPPER, "ΓΔΘΛΞΠΣΥΦΨΩ"))
# operator names that may carry a subscript (`sum_{k>=0}`) and function names inside scripts
BIG_OPS = {"sum": r"\sum", "prod": r"\prod", "min": r"\min", "max": r"\max", "lim": r"\lim"}
FUNCS = {"floor": r"\operatorname{floor}", "ceil": r"\operatorname{ceil}", "ln": r"\ln", "lg": r"\lg", "log": r"\log", "exp": r"\exp", "min": r"\min", "max": r"\max", "sin": r"\sin", "cos": r"\cos"}

# characters a script group may contain; anything else (`$ # % & ~ \\ ' "`) leaves the atom as text
SAFE_GROUP = re.compile(r"[A-Za-z0-9+\-*/,.=<>!()\[\]|: _^{}]*")

_GREEK_RE = "|".join(sorted(GREEK_ALL, key=len, reverse=True))
_OPS_RE = "|".join(BIG_OPS)


def _balanced(s: str, i: int, open_: str, close: str) -> int | None:
    """Index just past the group that opens at s[i], or None if it never closes."""
    depth = 0
    for j in range(i, len(s)):
        if s[j] == open_:
            depth += 1
        elif s[j] == close:
            depth -= 1
            if depth == 0:
                return j + 1
    return None


def _inner_tex(s: str) -> str | None:
    """TeX for the inside of a script group, or None when it is not safely typesettable."""
    if not SAFE_GROUP.fullmatch(s):
        return None
    out, i = [], 0
    while i < len(s):
        m = re.match(r"<->|<=|>=|!=|<-|->|\.\.\.|\.\.|[A-Za-z]+|\d+(?:\.\d+)?|\s+|.", s[i:])
        t = m.group(0)
        if t in ("<=", ">=", "!=", "<-", "->", "<->"):
            out.append({"<=": r"\le ", ">=": r"\ge ", "!=": r"\ne ", "<-": r"\gets ", "->": r"\to ", "<->": r"\leftrightarrow "}[t])
        elif t in ("..", "..."):
            out.append(r"\ldots ")
        elif t[0].isalpha():
            if t in GREEK_ALL:
                out.append("\\" + t + " ")
            elif t == "in":
                out.append(r"\in ")
            elif t in FUNCS:
                out.append(FUNCS[t] + " ")
            elif len(t) > 1 and t.lower() == t and len(t) > 3:
                out.append(r"\mathrm{" + t + "}")  # a word, not a product of variables
            else:
                out.append(t)
        elif t == "^" or t == "_":
            # a nested script: the operand that follows, braced if it is a group
            out.append(t)
            rest = s[i + 1 :]
            if rest and rest[0] in "({":
                end = _balanced(rest, 0, rest[0], ")" if rest[0] == "(" else "}")
                if end is None:
                    return None
                inner = rest[1 : end - 1] if rest[0] == "{" else rest[:end]
                tex = _inner_tex(inner)
                if tex is None:
                    return None
                out.append("{" + tex + "}")
                i += 1 + end
                continue
            m2 = re.match(rf"(?:{_GREEK_RE})(?![A-Za-z])|[A-Za-z0-9]+", rest)
            if not m2:
                return None
            tex = _inner_tex(m2.group(0))
            if tex is None:
                return None
            out.append("{" + tex + "}")
            i += 1 + m2.end()
            continue
        elif t in "{}":
            out.append(t)
        elif t == "|":
            out.append(r"\vert ")
        elif t == "*":
            out.append("*")
        else:
            out.append(t)
        i += m.end()
    tex = "".join(out).strip()
    if tex.count("{") != tex.count("}"):
        return None
    return tex


# a script atom: base, then `_`/`^` scripts with no spaces
_BASE = re.compile(
    rf"(?P<op>(?:{_OPS_RE})(?=_))"
    rf"|(?P<greek>(?:{_GREEK_RE}))(?=[_^])"
    r"|(?P<num>\d+(?:\.\d+)?)(?=\^)"
    r"|(?P<letter>[A-Za-z])(?=[_^])"
    r"|(?P<paren>\))(?=[_^][A-Za-z0-9({])"
)


def _script(s: str, i: int) -> tuple[str, int] | None:
    """Parse one `_x` / `^x` script at s[i]; return (TeX, end) or None."""
    mark = s[i]
    rest = s[i + 1 :]
    if not rest:
        return None
    if rest[0] == "{":
        end = _balanced(rest, 0, "{", "}")
        if end is None:
            return None
        tex = _inner_tex(rest[1 : end - 1])
    elif rest[0] == "(" and mark == "^":
        end = _balanced(rest, 0, "(", ")")
        if end is None:
            return None
        tex = _inner_tex(rest[:end])  # parentheses kept: they may be notation
    else:
        m = re.match(rf"(?:{_GREEK_RE})(?![A-Za-z0-9])|[A-Za-z0-9]+(?![A-Za-z0-9])", rest)
        if not m:
            return None
        end = m.end()
        if mark == "^" and re.fullmatch(r"[A-Za-z]{2,}", m.group(0)) and rest[end : end + 1] == "(":
            # a function word takes its argument: `2^floor(n/2)` is 2 to the floor of n/2
            close = _balanced(rest, end, "(", ")")
            if close is None:
                return None
            end = close
        tex = _inner_tex(rest[:end])
    if tex is None or tex == "":
        return None
    return mark + "{" + tex + "}", i + 1 + end


def _atom(s: str, i: int) -> tuple[str, int] | None:
    """A script atom starting at s[i]: (TeX, end) or None."""
    if s[i] != ")" and i > 0 and (s[i - 1].isalpha() or s[i - 1] in "_'\\$^" or (s[i - 1] == "." and not s[i].isalpha())):
        return None
    m = _BASE.match(s, i)
    if not m:
        return None
    if m.group("num") and i > 0 and (s[i - 1].isdigit() or s[i - 1] == ","):
        return None
    if m.group("op"):
        base = BIG_OPS[m.group("op")]
    elif m.group("greek"):
        base = "\\" + m.group("greek")
    elif m.group("paren"):
        base = "{}"  # the parenthesis itself stays in the text before the atom
    else:
        base = m.group(0)
    j = m.end()
    scripts, seen = [], set()
    while j < len(s) and s[j] in "_^" and s[j] not in seen:
        r = _script(s, j)
        if r is None:
            break
        scripts.append(r[0])
        seen.add(s[j])
        j = r[1]
    if not scripts:
        return None
    # a script must not run straight into more word characters (`x_formulas.py` is a file name)
    if j < len(s) and s[j] == "_":
        return None
    return base + "".join(scripts), j


_TEXT_SUBS = [
    (re.compile(r"<->"), "↔"),
    (re.compile(r"<="), "≤"),
    (re.compile(r">="), "≥"),
    (re.compile(r"!="), "≠"),
    (re.compile(r"(?<![<-])<-(?![-<])"), "←"),
    (re.compile(r"(?<![-<])->(?!>)"), "→"),
    (re.compile(r"(?<=[\s(])\+-(?=\s?[\d.])"), "±"),
    (re.compile(r"(?<=\s)~(?=\s+[\d(.])"), "≈"),
    (re.compile(r"(?<=\d) x (?=\d)"), " × "),
    (re.compile(r"(?<=[\w)]) - (?=[\w(.])"), " − "),
    (re.compile(r"(?<![A-Za-z_'])([a-z])-(?=\d)"), r"\1−"),
    (re.compile(r"(?<!\.)\.\.\.?(?!\.)"), "…"),
]

# a lone variable or Greek letter name, or a letter after a small coefficient (`2q`, `12n`, `4e`)
_LONE = re.compile(
    rf"(?<![\w'’.\\$#-])(?:(?P<greek>{_GREEK_RE})|(?P<v>[b-z]))(?![\w$#])(?!\.\w)(?!-[A-Za-z])"
    r"|(?<![\w'’.\\$#-])(?P<coef>\d{1,2})(?P<cv>[a-z])(?![\w$#])(?!\.\w)(?!-[A-Za-z])"
)
# KaTeX's \phi and \epsilon are the closed forms; keep lone letters the same shape
LONE_CHAR = GREEK_CHAR | {"phi": "ϕ", "epsilon": "ϵ"}
SENTINEL = "Z"  # stands for a neighbouring typeset atom while operators are substituted


def _text_html(s: str, after_tex: bool = False, before_tex: bool = False) -> str:
    """Escape a stretch of prose, setting operators, Greek names and lone variables. The flags say
    whether a typeset atom precedes or follows it, so that `2^n - 1` gets its minus sign."""
    t = (SENTINEL if after_tex else "") + s + (SENTINEL if before_tex else "")
    for pat, rep in _TEXT_SUBS:
        t = pat.sub(rep, t)
    out, pos = [], 0
    for m in _LONE.finditer(t):
        out.append(html.escape(t[pos : m.start()], quote=False))
        if m.group("greek"):
            out.append(f'<i class="kf-v">{LONE_CHAR[m.group("greek")]}</i>')
        elif m.group("v"):
            out.append(f'<i class="kf-v">{m.group("v")}</i>')
        else:
            out.append(f'{m.group("coef")}<i class="kf-v">{m.group("cv")}</i>')
        pos = m.end()
    out.append(html.escape(t[pos:], quote=False))
    r = "".join(out)
    if after_tex:
        r = r[len(SENTINEL) :]
    if before_tex:
        r = r[: -len(SENTINEL)]
    return r


_QUOTED = re.compile(r"(?<![\w])'[^'\n]{1,60}'(?![\w])")


def segments(text: str) -> list[tuple[str, str, str]]:
    """Split a statement into (kind, source, rendering) segments; kinds: text, tex, quoted.
    The sources concatenate to the original text exactly."""
    segs: list[tuple[str, str, str]] = []
    quoted = {m.start(): m.end() for m in _QUOTED.finditer(text)}
    starts = sorted(quoted)
    buf = i = 0

    def flush(upto):
        if upto > buf:
            segs.append(("text", text[buf:upto], ""))

    while i < len(text):
        if i in quoted:
            flush(i)
            segs.append(("quoted", text[i : quoted[i]], html.escape(text[i : quoted[i]], quote=False)))
            i = buf = quoted[i]
            continue
        r = _atom(text, i)
        nxt = next((q for q in starts if q > i), len(text))
        if r is not None and r[1] <= nxt:
            start = i + 1 if text[i] == ")" else i
            flush(start)
            segs.append(("tex", text[start : r[1]], r[0]))
            i = buf = r[1]
            continue
        i += 1
    flush(len(text))
    for n, (kind, src, _) in enumerate(segs):
        if kind == "text":
            prev = n > 0 and segs[n - 1][0] == "tex"
            nxt = n + 1 < len(segs) and segs[n + 1][0] == "tex"
            segs[n] = ("text", src, _text_html(src, after_tex=prev, before_tex=nxt))
    return segs


def to_html(text: str) -> str:
    """The statement as HTML: prose escaped, notation typeset (KaTeX marks for script atoms)."""
    parts = []
    for kind, src, out in segments(text):
        if kind == "tex":
            parts.append(f'<span class="arithmatex" data-src="{html.escape(src, quote=True)}">\\({html.escape(out, quote=False)}\\)</span>')
        else:
            parts.append(out)
    return "".join(parts)


def detex(tex: str) -> str:
    """Undo the transliteration of one atom, for checking that nothing was changed."""
    s = tex
    for name, cmd in BIG_OPS.items():
        s = s.replace(cmd, name)
    for name, cmd in FUNCS.items():
        s = s.replace(cmd + " ", name).replace(cmd, name)
    for a, b in ((r"\le ", "<="), (r"\ge ", ">="), (r"\ne ", "!="), (r"\gets ", "<-"), (r"\to ", "->"), (r"\leftrightarrow ", "<->"), (r"\ldots ", ".."), (r"\vert ", "|")):
        s = s.replace(a, b)
    s = re.sub(r"\\mathrm\{([a-z]+)\}", r"\1", s)
    s = re.sub(r"\\([A-Za-z]+) ?", r"\1", s)
    return s.replace("{", "").replace("}", "").replace(" ", "")


def same_notation(src: str, tex: str) -> bool:
    """True when the atom's TeX spells the same notation as its source (dots normalised)."""
    a = src.replace("{", "").replace("}", "").replace(" ", "").replace("...", "..")
    return a == detex(tex)
