"""Page assembly: one content model, rendered twice.

Every generated page is a list of blocks. Each block renders to the HTML-in-Markdown that
Zensical builds (`site` form) and to plain Markdown for llms.txt and the per-page Markdown
copies (`machine` form), so the two always say the same thing.

Inline text uses a small notation, written only by the generator:

- `[text](@path/)` links to a page of this site by its directory path from the site root
  (`@works/pf5c/7.2.2.1/#alg-X`); `[text](https://...)` is an external link.
- `` `code` `` is code; `\\( ... \\)` is inline mathematics (KaTeX).
- `{st:provisional}` is a standing badge, `{w:pf5c}` a work's typeset identifier chip,
  `{k:algorithm}` a record-type marker.
"""

from __future__ import annotations

import html
import os
import re

# the production URL; a pull request's preview build sets KF_SITE_URL to its own path, so that
# citations, llms.txt and the exports name the pages actually served there
SITE_URL = os.environ.get("KF_SITE_URL") or "https://spin-arb.github.io/knuth-fascicles/"
REPO_URL = "https://github.com/spin-arb/knuth-fascicles"

STANDINGS = {
    "observed": "read in a pinned primary source",
    "provisional": "a judgement or secondary source not yet checked by a second reader",
    "conjecture": "plausible, unverified",
    "unknown": "explicitly not established",
}

LINK = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)")
CODE = re.compile(r"`([^`]+)`")
MATH = re.compile(r"\\\((.+?)\\\)")
TOKEN = re.compile(r"\{(st|w|k):([^}]+)\}")


def esc(s) -> str:
    return html.escape("" if s is None else str(s), quote=True)


def rel(from_dir: str, target: str) -> str:
    """Relative URL from a page directory (`works/pf5c/`) to a site path (`concepts/x/#a`)."""
    path, _, frag = target.partition("#")
    if path == "" and frag:
        return "#" + frag
    r = os.path.relpath("/" + path, "/" + from_dir) if path else os.path.relpath("/", "/" + from_dir)
    r = r.replace(os.sep, "/")
    if r == ".":
        r = "./"
    elif path.endswith("/") or path == "":
        r = r.rstrip("/") + "/"
    return r + ("#" + frag if frag else "")


class Inline:
    """Render the generator's inline notation for one page."""

    def __init__(self, page_dir: str, works=None):
        self.page_dir = page_dir
        self.works = works or {}

    def _token_html(self, kind, val):
        if kind == "st":
            return f'<span class="kf-st kf-st--{esc(val)}" title="{esc(STANDINGS.get(val, val))}">{esc(val)}</span>'
        if kind == "w":
            w = self.works.get(val)
            fam = work_family(val)
            return f'<span class="kf-wid kf-fam-{fam}{" kf-wid--draft" if val.startswith("pf") else ""}">{esc(val)}</span>'
        if kind == "k":
            return f'<span class="kf-k kf-k--{esc(val)}">{esc(val)}</span>'
        return esc(val)

    def html(self, text) -> str:
        if text is None:
            return ""
        text = str(text)
        out, pos = [], 0
        pattern = re.compile(r"\[([^\]]+)\]\(([^)\s]+)\)|`([^`]+)`|\\\((.+?)\\\)|\{(st|w|k):([^}]+)\}")
        for m in pattern.finditer(text):
            out.append(esc(text[pos : m.start()]))
            if m.group(1) is not None:
                label, href = m.group(1), m.group(2)
                inner = self.html(label)
                if href.startswith("@"):
                    out.append(f'<a href="{esc(rel(self.page_dir, href[1:]))}">{inner}</a>')
                else:
                    out.append(f'<a href="{esc(href)}" rel="noopener">{inner}</a>')
            elif m.group(3) is not None:
                out.append(f"<code>{esc(m.group(3))}</code>")
            elif m.group(4) is not None:
                out.append(f'<span class="arithmatex">\\({esc(m.group(4))}\\)</span>')
            else:
                out.append(self._token_html(m.group(5), m.group(6)))
            pos = m.end()
        out.append(esc(text[pos:]))
        return "".join(out)

    @staticmethod
    def md(text) -> str:
        if text is None:
            return ""
        text = str(text)

        def link(m):
            href = m.group(2)
            if href.startswith("@"):
                href = SITE_URL + href[1:]
            return f"[{Inline.md(m.group(1))}]({href})"

        text = LINK.sub(link, text)
        text = TOKEN.sub(lambda m: f"({m.group(2)})" if m.group(1) == "st" else m.group(2), text)
        return text


def work_family(wid: str) -> str:
    """The colour family a work belongs to: its volume (v1f1 keeps its own navy numeral)."""
    if wid == "v1f1":
        return "v1f1"
    m = re.match(r"v(\d)", wid)
    if m:
        return "v" + m.group(1)
    if wid.startswith("pf"):
        return "v4"
    return "none"


def md_cell(s: str) -> str:
    return Inline.md(s).replace("|", "\\|").replace("\n", " ")


class Page:
    def __init__(self, path: str, title: str, description: str, works=None, *, kind="page", hide_toc=False, nav_title=None, family=None, extra_meta=None):
        self.path = path  # directory path from the site root: "" or "works/pf5c/"
        self.title = title
        self.nav_title = nav_title or title
        self.description = description
        self.kind = kind
        self.hide_toc = hide_toc
        self.family = family
        self.extra_meta = extra_meta or {}
        self.inline = Inline(path, works)
        self.site: list[str] = []
        self.machine: list[str] = []

    # -- blocks ----------------------------------------------------------------------

    def h(self, level: int, text: str, anchor: str | None = None, machine: bool = True):
        if level == 1:
            self.site.append(f"<h1>{self.inline.html(text)}</h1>")
            if machine:
                self.machine.append("# " + Inline.md(text))
            return
        attr = f" {{#{anchor}}}" if anchor else ""
        # Markdown heading so the theme builds its table of contents and permalinks
        plain = re.sub(r"\{(st|w|k):([^}]+)\}", r"\2", LINK.sub(r"\1", text))
        self.site.append("#" * level + " " + plain.replace("*", "\\*").replace("_", "\\_") + attr)
        if machine:
            self.machine.append("#" * level + " " + Inline.md(text))

    def p(self, text: str, cls: str | None = None, machine: bool = True):
        c = f' class="{cls}"' if cls else ""
        self.site.append(f"<p{c}>{self.inline.html(text)}</p>")
        if machine:
            self.machine.append(Inline.md(text))

    def raw(self, site_html: str, machine_md: str | None = None):
        self.site.append(site_html)
        if machine_md:
            self.machine.append(machine_md)

    def meta(self, pairs: list[tuple[str, str]], cls="kf-meta"):
        pairs = [(k, v) for k, v in pairs if v not in (None, "", [])]
        if not pairs:
            return
        rows = "".join(f"<dt>{esc(k)}</dt><dd>{self.inline.html(v)}</dd>" for k, v in pairs)
        self.site.append(f'<dl class="{cls}">{rows}</dl>')
        self.machine.append("\n".join(f"- **{k}**: {Inline.md(v)}" for k, v in pairs))

    def table(self, headers: list[str], rows: list[list[str]], *, cls="kf-table", ids: list[str | None] | None = None, caption: str | None = None, col_cls: list[str] | None = None, row_attrs: list[str] | None = None, machine: bool = True, detail_col: int | None = None):
        """A table in both renderings. With `detail_col`, the site moves that (long, prose) column
        out of the grid into a full-width line under each row, labelled by its header, so that it
        neither squeezes nor stretches the numeric columns; the Markdown copy keeps it as a column."""
        if not rows:
            return
        ccls = col_cls or [""] * len(headers)
        keep = [j for j in range(len(headers)) if j != detail_col]
        th = "".join(f'<th scope="col"{f" class={chr(34)}{ccls[j]}{chr(34)}" if ccls[j] else ""}>{esc(headers[j])}</th>' for j in keep)
        body = []
        for i, r in enumerate(rows):
            rid = ids[i] if ids else None
            idattr = f' id="{esc(rid)}"' if rid else ""
            extra = f" {row_attrs[i]}" if row_attrs and row_attrs[i] else ""
            tds = "".join(f'<td{f" class={chr(34)}{ccls[j]}{chr(34)}" if ccls[j] else ""}>{self.inline.html(r[j])}</td>' for j in keep)
            body.append(f"<tr{idattr}{extra}>{tds}</tr>")
            if detail_col is not None:
                # the detail line shares its row's classes (e.g. a not-started work's muted ink)
                m = re.search(r'class="([^"]*)"', extra)
                dcls = "kf-detail" + (f" {m.group(1)}" if m else "")
                label = f'<span class="kf-detail__label">{esc(headers[detail_col])}:</span> '
                body.append(f'<tr class="{dcls}"><td></td><td colspan="{len(keep) - 1}">{label}{self.inline.html(r[detail_col])}</td></tr>')
        cap = f"<caption>{self.inline.html(caption)}</caption>" if caption else ""
        self.site.append(f'<div class="kf-table-wrap" tabindex="0"><table class="{cls}">{cap}<thead><tr>{th}</tr></thead><tbody>{"".join(body)}</tbody></table></div>')
        if machine:
            md = []
            if caption:
                md.append(Inline.md(caption) + "\n")
            md.append("| " + " | ".join(headers) + " |")
            md.append("|" + "---|" * len(headers))
            for r in rows:
                md.append("| " + " | ".join(md_cell(v) for v in r) + " |")
            self.machine.append("\n".join(md))

    def ul(self, items: list[str], cls="kf-list"):
        if not items:
            return
        self.site.append(f'<ul class="{cls}">' + "".join(f"<li>{self.inline.html(i)}</li>" for i in items) + "</ul>")
        self.machine.append("\n".join(f"- {Inline.md(i)}" for i in items))

    # -- output ----------------------------------------------------------------------

    def front_matter(self) -> str:
        lines = ["---", f"title: {json_str(self.title)}", f"description: {json_str(self.description)}"]
        if self.hide_toc:
            lines.append("hide:\n  - toc" + ("\n  - navigation" if self.extra_meta.pop("hide_nav", None) else ""))
        if self.family:
            lines.append(f"kf_family: {self.family}")
        for k, v in self.extra_meta.items():
            lines.append(f"{k}: {json_str(v)}")
        lines.append("---")
        return "\n".join(lines)

    def site_markdown(self) -> str:
        return self.front_matter() + "\n\n" + "\n\n".join(self.site) + "\n"

    def machine_markdown(self) -> str:
        head = f"# {self.title}\n\n> {self.description}\n\nSource page: {SITE_URL}{self.path}\n"
        body = "\n\n".join(b for b in self.machine if not b.startswith("# ") or True)
        # the page's own H1 is the title line above
        if self.machine and self.machine[0].startswith("# "):
            body = "\n\n".join(self.machine[1:])
        return head + "\n" + body + "\n"


def json_str(s) -> str:
    import json

    return json.dumps(str(s), ensure_ascii=False)
