# 📚 Backend shelf (FastAPI · Pydantic · HTTP · async · pytest · SQL)
*Librarian · checked 2026-12-09*

## 1. Official documentation
| What | Local copy | Online | License |
|---|---|---|---|
| FastAPI docs (markdown source, commit 23f37ae, 2026-12-09) | `official-fastapi-docs/`. Start: `tutorial/` | https://fastapi.tiangolo.com/ | MIT |
| Pydantic docs (commit 84e14d2, 2026-12-08) | `official-pydantic-docs/`. Start: `concepts/models.md` | https://docs.pydantic.dev/latest/ | MIT |
| HTTPX docs (commit e347fb5, 2026-11-26) | `official-httpx-docs/`. Start: `quickstart.md`, `async.md` | https://www.python-httpx.org/ | BSD-3 |
| Requests docs | `official-requests-docs.pdf` | https://requests.readthedocs.io/ | Apache-2.0 |
| pytest docs (stable) | `official-pytest-docs.pdf` | https://docs.pytest.org/ | MIT |
| asyncio (part of Python docs) | `../python/official-python-3.14-docs-pdf/library.pdf` → "asyncio"; `howto-a-conceptual-overview-of-asyncio.pdf` | https://docs.python.org/3.14/library/asyncio.html | PSF |
| PostgreSQL 19 manual (current) | `official-postgresql-19-A4.pdf`. Part II "The SQL Language" | https://www.postgresql.org/docs/current/ | PostgreSQL License |

## 2. Practice / courses (link only)
| What | Link | Why |
|---|---|---|
| SQLBolt (interactive SQL lessons 1–12) | https://sqlbolt.com/ | Plan Day 4 SQL basics |
| MDN: HTTP overview, methods & status codes | https://developer.mozilla.org/en-US/docs/Web/HTTP | Correct HTTP semantics |

To refresh a docs folder: `git clone --depth 1 --filter=blob:none --sparse <repo>`, then `git sparse-checkout set <docs path>`.
