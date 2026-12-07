"""Normalise TeX or extracted page text to lower-case word tokens for reading comparisons.

Control sequences, math shifts and braces are dropped; accents and ligatures fold to letters;
what remains is split into runs of letters and digits. Used in memory only: callers record
verdicts, never the tokens.
"""
import re
import unicodedata

DROP = r"\\(?:ninepoint|tenpoint|it|bf|sl|tt|rm|sc|kern\S*|hskip\S*|hbox|vbox|eqno|leqno|qquad|quad|" \
       r"thinspace|enspace|null|strut|noindent|par|medskip|smallskip|bigskip|break|nobreak|" \
       r"looseness=-?\d+|cr|displaystyle|textstyle|scriptstyle|left|right|big+l?|Big+l?|" \
       r"openup-?\S*|eqalign|eqalignno|halign|item|itemitem|ex|exx|ans|answer|\w+)"


def tokens(text):
    t = re.sub(r"%.*", "", text)
    for name, body in re.findall(r"\\def\\(\w+)/\{\{\\\w+\s+(\w+)\}\}", t):
        t = t.replace("\\%s/" % name, " %s " % body)  # \def\X/{{\eightss X}}: a one-letter macro
    t = re.sub(r"\\(?:def|font|newdimen|edef|gdef)\b.*", " ", t)
    t = re.sub(r"\\\w+=\S+", " ", t)
    t = re.sub(r"\\(?:dots|ldots|cdots|nl)\b", " ", t)
    t = re.sub(r"\\[`'^\"~=.]\{?(\w)\}?", r"\1", t)  # symbol accents
    t = re.sub(r"\\[uvHtcdb](?:\{(\w)\}|\s+(\w))", r"\1\2", t)  # letter accents
    t = re.sub(DROP, " ", t)
    t = unicodedata.normalize("NFKD", t)
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = t.replace("ﬁ", "fi").replace("ﬂ", "fl").replace("ﬀ", "ff").replace("ﬃ", "ffi")
    return re.findall(r"[a-z0-9]+", t.lower())
