#!/usr/bin/env python3
"""Importierte Modal-Doku (nur /docs/guide und /docs/examples) als Markdown.

Quelle: https://modal.com/sitemap.xml + serverseitig gerendertes HTML auf
modal.com. Ergebnis landet in modal/documentation/ (GitBook-Space),
inkl. generierter SUMMARY.md in Sidebar-/Landing-Reihenfolge.

Aufruf (ohne pip, via uv):
  uv run --no-project --with beautifulsoup4 --with markdownify \
      python3 scripts/import-modal-docs.py
"""
import re
import sys
import time
import urllib.request
from pathlib import Path
from urllib.parse import urlparse

from bs4 import BeautifulSoup
from markdownify import markdownify

BASE = "https://modal.com"
OUT = Path(__file__).resolve().parent.parent / "modal" / "documentation"
UA = {"User-Agent": "golden-apple-research-docs-import/1.0"}

# Token-Formate, die GitHub Push Protection als Secret blockt (auch wenn
# es nur Beispielwerte in fremden Docs sind) -> beim Import maskieren.
# Die Muster defensiv zusammensetzen, damit sie selbst keine Treffer liefern.
SECRET_RE = re.compile(
    "dckr" + r"_pat_[A-Za-z0-9_\-]+"  # kein Literal im Code, sonst triggert der Scanner hier
    r"|\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}\b"
    r"|\bgithub_pat_[A-Za-z0-9_]{20,}\b"
    r"|\bAKIA[0-9A-Z]{16}\b"
    r"|\bsk-(?:proj-)?[A-Za-z0-9\-_]{20,}"
    r"|\bxox[baprs]-[A-Za-z0-9\-]{10,}"
)


def fetch(url: str) -> str:
    req = urllib.request.Request(url, headers=UA)
    return urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "replace")


def sitemap_urls() -> list[str]:
    xml = fetch(f"{BASE}/sitemap.xml")
    return re.findall(r"<loc>(https://modal\.com/docs[^<]*)</loc>", xml)


def ordered_links(url: str, prefix: str) -> list[str]:
    """Eindeutige /docs/...-Links einer Seite in Dokumentreihenfolge."""
    soup = BeautifulSoup(fetch(url), "html.parser")
    seen, out = set(), []
    for a in soup.find_all("a", href=True):
        href = a["href"].split("#")[0]
        if href.startswith(prefix):
            href = BASE + href  # relative Sidebar-Links absolut machen
        if href.startswith(BASE + prefix) and href not in seen:
            seen.add(href)
            out.append(href)
    return out


def rewrite_link(href: str, section: str) -> str:
    """Modal-interne /docs/...-Links auf relative .md-Pfade umbiegen."""
    if href.startswith(("http://", "https://", "mailto:", "#")):
        return href
    path, _, frag = href.partition("#")
    suffix = f"#{frag}" if frag else ""
    for sec in ("guide", "examples"):
        if path in (f"/docs/{sec}", f"/docs/{sec}/"):
            target = "intro.md" if sec == "guide" else "README.md"
            return (target if section == sec else f"../{sec}/{target}") + suffix
        m = re.match(rf"^/docs/{sec}/(.+?)/?$", path)
        if m:
            target = f"{m.group(1)}.md"
            return (target if section == sec else f"../{sec}/{target}") + suffix
    if path.startswith("/"):
        return BASE + href
    return href


def classify_code(block: str) -> str:
    """Modal liefert keine Sprachklasse (nur Tab-Buttons) -> heuristisch raten."""
    lines = [l for l in block.splitlines() if l.strip()]
    if not lines:
        return ""
    first = lines[0].strip()
    if first[0] in "{[":
        return "json"
    if re.match(r"^\[\w+\]\s*$", first) or (
        re.match(r"^[\w.-]+\s*=", first) and "def " not in block and "import " not in block
    ):
        return "toml"
    shell_re = (
        r"^(modal|pip\d*|uv|uvx|curl|wget|cd|export|source|docker|kubectl|git|npm|npx|"
        r"node|python\d*\s+-m|python\d*\s+\S+\.py|chmod|mkdir|ls|echo|cat|ssh|tailscale)\b"
    )
    if re.match(shell_re, first) or first.startswith("$"):
        return "bash"
    py_re = r"^(import |from \S+ import|def |class |@\w|async def)"
    if any(re.match(py_re, l.strip()) for l in lines) or "modal." in block:
        return "python"
    if re.search(r"\b(const|let|var|function|require\()\b", block):
        return "javascript"
    return "python"  # Guide/Examples sind python-dominiert


def convert(url: str, section: str) -> tuple[str, str]:
    """Seite -> (Titel, Markdown). Leere Seiten (clientseitig gerendert)
    bekommen eine Platzhalter-Seite mit Link zum Original."""
    soup = BeautifulSoup(fetch(url), "html.parser")
    article = soup.find("article") or soup.find("main")
    title_tag = soup.title.get_text(strip=True) if soup.title else ""
    fallback_title = title_tag.split("|")[0].strip()
    if article is None or len(article.get_text(strip=True)) < 50:
        slug = url.rstrip("/").split("/")[-1]
        md = (
            f"# {fallback_title or slug}\n\n"
            "> **Hinweis:** Diese Seite wird auf modal.com clientseitig "
            "gerendert und konnte beim Import nicht als Text gelesen werden. "
            f"Bitte im Original lesen: <{url}>\n"
        )
        return fallback_title or slug, md

    for tag in article.find_all(["script", "style", "svg", "button", "nav", "form"]):
        tag.decompose()
    for a in article.find_all("a", href=True):
        a["href"] = rewrite_link(a["href"], section)
    for img in article.find_all("img"):
        src = img.get("src", "")
        if src.startswith("/"):
            img["src"] = BASE + src
        img.attrs.pop("srcset", None)
    for iframe in article.find_all("iframe"):
        src = iframe.get("src", "")
        iframe.replace_with(soup.new_tag("p"))
        if src:
            p = article.find("p")
            a = soup.new_tag("a", href=src)
            a.string = f"Video: {src}"
            p.append(a)

    h1 = article.find("h1")
    title = h1.get_text(strip=True) if h1 else fallback_title
    md = markdownify(str(article), heading_style="ATX", bullets="-")
    md = re.sub(
        r"^```\n(.*?)\n```$",
        lambda m: f"```{classify_code(m.group(1))}\n{m.group(1)}\n```",
        md,
        flags=re.M | re.S,
    )
    md = SECRET_RE.sub("<redacted>", md)
    md = re.sub(r"\n{3,}", "\n\n", md)
    md = "\n".join(line.rstrip() for line in md.splitlines()).strip() + "\n"
    if not md.startswith("#"):
        md = f"# {title}\n\n{md}"
    md += f"\n---\n\nImportiert von <{url}> (Modal-Doku, nur Guide/Examples).\n"
    return title, md


def main() -> int:
    urls = sitemap_urls()
    guide_set = [u for u in urls if u.startswith(f"{BASE}/docs/guide/")]
    examples_set = [u for u in urls if u.startswith(f"{BASE}/docs/examples/")]

    guide_order = ordered_links(f"{BASE}/docs/guide/intro", "/docs/guide/")
    guide_order += [u for u in guide_set if u not in guide_order]
    examples_order = ordered_links(f"{BASE}/docs/examples", "/docs/examples/")
    examples_order += [u for u in examples_set if u not in examples_order]

    print(f"guide: {len(guide_order)} pages, examples: {len(examples_order)} pages")
    (OUT / "guide").mkdir(parents=True, exist_ok=True)
    (OUT / "examples").mkdir(parents=True, exist_ok=True)

    summary_guide, summary_examples, failures = [], [], []

    for i, url in enumerate(guide_order, 1):
        slug = url.rstrip("/").split("/")[-1]
        try:
            title, md = convert(url, "guide")
            if "clientseitig gerendert" in md:
                failures.append(url)
        except Exception as e:  # noqa: BLE001 - Import soll pro Seite robust sein
            print(f"FAIL {url}: {e}", file=sys.stderr)
            title, md = slug, f"# {slug}\n\nImport fehlgeschlagen: <{url}>\n"
            failures.append(url)
        (OUT / "guide" / f"{slug}.md").write_text(md)
        summary_guide.append((title, f"guide/{slug}.md"))
        if i % 25 == 0:
            print(f"  guide {i}/{len(guide_order)}")
        time.sleep(0.05)

    example_titles = {}
    for i, url in enumerate(examples_order, 1):
        slug = url.rstrip("/").split("/")[-1]
        try:
            title, md = convert(url, "examples")
            if "clientseitig gerendert" in md:
                failures.append(url)
        except Exception as e:  # noqa: BLE001
            print(f"FAIL {url}: {e}", file=sys.stderr)
            title, md = slug, f"# {slug}\n\nImport fehlgeschlagen: <{url}>\n"
            failures.append(url)
        (OUT / "examples" / f"{slug}.md").write_text(md)
        example_titles[slug] = title
        summary_examples.append((title, f"examples/{slug}.md"))
        if i % 25 == 0:
            print(f"  examples {i}/{len(examples_order)}")
        time.sleep(0.05)

    # Examples-Landingpage aus der Karten-Reihenfolge generieren
    listing = "# Featured examples\n\n"
    for title, rel in summary_examples:
        listing += f"* [{title}]({rel.split('/', 1)[1]})\n"
    listing += (
        "\n---\n\nQuelle: <https://modal.com/docs/examples> "
        "(Modal-Doku, nur Guide/Examples importiert). "
        "Beispiele als Quellcode: <https://github.com/modal-labs/modal-examples>\n"
    )
    (OUT / "examples" / "README.md").write_text(listing)

    (OUT / "README.md").write_text(
        "# Modal\n\n"
        "Importierte Dokumentation von [modal.com/docs](https://modal.com/docs) — "
        "vorerst nur die Bereiche **Guide** und **Examples**.\n\n"
        "* [Guide](guide/intro.md)\n"
        "* [Examples](examples/README.md)\n\n"
        "Automatisch generiert mit `scripts/import-modal-docs.py`. "
        "Maßgeblich ist die Original-Doku auf modal.com.\n"
    )

    lines = ["# Table of contents", "", "* [Modal](README.md)", "", "## Guide"]
    lines += [f"* [{t}]({r})" for t, r in summary_guide]
    lines += ["", "## Examples", "* [Featured examples](examples/README.md)"]
    lines += [f"* [{t}]({r})" for t, r in summary_examples]
    (OUT / "SUMMARY.md").write_text("\n".join(lines) + "\n")

    print(f"\nfertig: {len(summary_guide)} guide + {len(summary_examples)} examples")
    if failures:
        print(f"clientseitig/leer ({len(failures)}):")
        for u in failures:
            print(" ", u)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
