"""Audit generated section links and external hyperlinks without changing content."""
from concurrent.futures import ThreadPoolExecutor
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, urldefrag
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

ORIGIN = "lguba71.github.io"
external = {}
unnamed = []
section_count = 0

class Links(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
    def handle_starttag(self, tag, attrs):
        global section_count
        if tag != "a":
            return
        a = dict(attrs)
        href = a.get("href") or ""
        if "anchor" in (a.get("class") or "").split():
            section_count += 1
            if not (a.get("aria-label") or "").strip():
                unnamed.append((str(self.path), href))
        if href.startswith(("https://", "http://", "//")):
            url = urldefrag("https:" + href if href.startswith("//") else href)[0]
            p = urlsplit(url)
            # Other GitHub Pages projects on this origin are external to this build.
            if p.hostname == ORIGIN and not p.path.lower().startswith("/travelnotes/"):
                target = Path("_site") / p.path.lstrip("/")
                if target.is_file() or (target / "index.html").is_file():
                    return
            external.setdefault(url, set()).add(str(self.path))

for path in sorted(Path("_site").rglob("*.html")):
    Links(path).feed(path.read_text(encoding="utf-8"))

print(f"Section links checked: {section_count}; unnamed: {len(unnamed)}")
for path, href in unnamed:
    print("UNNAMED", path, href)
assert section_count > 0, "No section links found"
assert not unnamed, "Unnamed section links remain"

def check(url):
    try:
        # GET avoids false failures from servers that do not support HEAD.
        req = Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; GUBA-link-audit/1.0)"})
        with urlopen(req, timeout=12) as res:
            return ("PASS" if 200 <= res.status < 300 else "REVIEW", str(res.status), res.geturl())
    except HTTPError as e:
        return ("BROKEN" if e.code in (404, 410) else "REVIEW", str(e.code), "")
    except (URLError, TimeoutError, OSError, ValueError) as e:
        return ("REVIEW", str(e), "")

print(f"Unique external/absolute unresolved links: {len(external)}")
counts = {"PASS": 0, "BROKEN": 0, "REVIEW": 0}
with ThreadPoolExecutor(max_workers=8) as pool:
    urls = sorted(external)
    for url, (status, detail, final) in zip(urls, pool.map(check, urls)):
        counts[status] += 1
        print(status, url, detail, final, f"({len(external[url])} pages)")
        if status != "PASS":
            print("  Sources:", ", ".join(sorted(external[url])[:5]))
print("External link results:", counts)
# External sites can block automated clients; do not block deployment on them.
