"""Librarian: (re)download the library listed in book/<subject>/README.md.

Downloaded files are git-ignored (size + licensing); the READMEs are the committed catalogue.
Usage:  python3 school/tools/fetch_library.py [subject ...]     e.g.  ... python llm
Uses curl (system certificate store) and git sparse checkouts. Never disables TLS verification.
"""
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

BOOK = Path(__file__).resolve().parents[2] / "book"
GIT = shutil.which("git") or "/opt/homebrew/bin/git"


def py_version() -> str:
    out = subprocess.run([sys.executable, "--version"], capture_output=True, text=True).stdout
    return ".".join(out.split()[1].split(".")[:2])  # e.g. 3.14


PY = py_version()
FILES = {  # subject: [(filename, url)]
    "python": [(f"official-python-{PY}-docs-pdf-a4.zip", f"https://docs.python.org/{PY}/archives/python-{PY}-docs-pdf-a4.zip"),
               (f"official-python-{PY}-docs-html.zip", f"https://docs.python.org/{PY}/archives/python-{PY}-docs-html.zip"),
               ("think-python-2e.pdf", "https://greenteapress.com/thinkpython2/thinkpython2.pdf")],
    "backend": [("official-pytest-docs.pdf", "https://docs.pytest.org/_/downloads/en/stable/pdf/"),
                ("official-requests-docs.pdf", "https://requests.readthedocs.io/_/downloads/en/latest/pdf/")],
    "devops": [("official-pro-git-2e.pdf", "https://github.com/progit/progit2/releases/latest/download/progit.pdf")],
    "ml": [("official-numpy-docs-html.zip", "https://numpy.org/doc/stable/numpy-html.zip")],
    "dsa": [("open-data-structures-python.pdf", "https://opendatastructures.org/ods-python.pdf")],
}
REPOS = {  # subject: [(name, repo, docs path)]
    "backend": [("fastapi", "fastapi/fastapi", "docs/en/docs"), ("pydantic", "pydantic/pydantic", "docs"),
                ("httpx", "encode/httpx", "docs")],
    "devops": [("docker", "docker/docs", "content/manuals")],
    "agents": [("mcp-spec", "modelcontextprotocol/modelcontextprotocol", "docs/specification")],
    "ml": [("scikit-learn", "scikit-learn/scikit-learn", "doc/modules")],
    "rag": [("chroma", "chroma-core/chroma", "docs"), ("pgvector", "pgvector/pgvector", "README.md")],
}


def curl(url: str, dest: Path) -> None:
    subprocess.run(["curl", "-sSfL", "--retry", "3", "--retry-all-errors", "-m", "600", "-o", str(dest), url], check=True)


def fetch_files(subject: str) -> None:
    shelf = BOOK / subject
    # arXiv papers: every `paper-<id>-<slug>.pdf` named in the shelf README
    readme = (shelf / "README.md").read_text() if (shelf / "README.md").exists() else ""
    papers = [(f, f"https://arxiv.org/pdf/{aid}") for f, aid in
              ((m.group(0), m.group(1)) for m in re.finditer(r"paper-(\d{4}\.\d{4,5})-[\w-]+\.pdf", readme))]
    for name, url in FILES.get(subject, []) + sorted(set(papers)):
        dest = shelf / name
        if dest.exists() and dest.stat().st_size > 10_000:
            continue
        try:
            curl(url, dest)
            print("ok  ", dest.relative_to(BOOK.parent))
        except subprocess.CalledProcessError:
            print("FAIL", dest.relative_to(BOOK.parent), url)
    if subject == "python":  # unzip the per-manual PDFs (tutorial.pdf, library.pdf, ...)
        z = shelf / f"official-python-{PY}-docs-pdf-a4.zip"
        out = shelf / f"official-python-{PY}-docs-pdf"
        if z.exists() and not out.exists():
            subprocess.run(["unzip", "-qo", "-j", str(z), "*.pdf", "-d", str(out)], check=True)


def fetch_repos(subject: str) -> None:
    for name, repo, path in REPOS.get(subject, []):
        dest = BOOK / subject / f"official-{name}-docs"
        if dest.exists():
            continue
        with tempfile.TemporaryDirectory() as tmp:
            r = Path(tmp) / "r"
            subprocess.run([GIT, "clone", "-q", "--depth", "1", "--filter=blob:none", "--sparse",
                            f"https://github.com/{repo}", str(r)], check=True)
            subprocess.run([GIT, "sparse-checkout", "set", "--no-cone", f"/{path}", "/LICENSE*", "/COPYING*"],
                           cwd=r, check=True)
            dest.mkdir(parents=True)
            src = r / path
            shutil.copytree(src, dest, dirs_exist_ok=True) if src.is_dir() else shutil.copy2(src, dest)
            for lic in list(r.glob("LICEN[CS]E*")) + list(r.glob("COPYING*")):
                shutil.copy2(lic, dest / lic.name)
            commit = subprocess.run([GIT, "log", "-1", "--format=%h %cs"], cwd=r, capture_output=True, text=True).stdout.strip()
            print("ok  ", dest.relative_to(BOOK.parent), "commit", commit)


if __name__ == "__main__":
    subjects = sys.argv[1:] or sorted(p.name for p in BOOK.iterdir() if p.is_dir())
    for s in subjects:
        fetch_files(s)
        fetch_repos(s)
