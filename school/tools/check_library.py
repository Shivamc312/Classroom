"""Librarian: verify every link in book/*/README.md resolves and every local file it names exists."""
import re, subprocess
from pathlib import Path
BOOK = Path(__file__).resolve().parents[2] / "book"
bad = []
urls = {}
for readme in sorted(BOOK.glob("*/README.md")):
    text = readme.read_text()
    for u in re.findall(r'https?://[^\s|)`]+', text):
        urls.setdefault(u.rstrip('.,'), readme.parent.name)
    for f in re.findall(r'`((?:\.\./)?[\w./-]+\.(?:pdf|zip|md))`', text):
        if not (readme.parent / f).exists() and '<' not in f:
            bad.append(f"MISSING FILE {readme.parent.name}: {f}")
    for d in re.findall(r'`((?:official|paper)-[\w.-]+/)', text):
        if not (readme.parent / d).is_dir():
            bad.append(f"MISSING DIR {readme.parent.name}: {d}")
for u, shelf in urls.items():
    p = subprocess.run(["curl", "-sS", "-o", "/dev/null", "-L", "-m", "25", "-A", "Mozilla/5.0",
                        "-w", "%{http_code}", u], capture_output=True, text=True)
    code = p.stdout.strip()
    if not code.startswith(("2", "3")):
        bad.append(f"LINK {code or p.stderr.strip()[:60]} [{shelf}] {u}")
print(f"checked {len(urls)} links")
print("\n".join(bad) or "all links resolve and all local files exist")
