# 📚 School Library: catalogue
*Maintained by the Librarian · last full check 2026-12-09*

Every resource the teachers use is listed on a subject shelf, so you can see exactly where each
lesson comes from and open or download it yourself.

**Shelf rules**
1. **Official documentation comes first.** It matches the version you have installed and is the source of truth.
2. **Primary sources next:** original papers, specs, vendor docs.
3. **Textbooks and courses:** current editions only. Outdated ones are marked ⚠️.
4. **Supplementary:** practitioner articles and videos, link only.
- Files are downloaded only when the license allows redistribution or the publisher distributes them freely.
  Everything else is a link.
- File naming: `official-*` = official docs · `paper-<arXiv id>-*` = paper · anything else = book.
- Docs folders cloned from GitHub record the commit and date, so you can tell how fresh they are.

| Shelf | Official docs on disk | Papers / books on disk |
|---|---|---|
| [python](python/README.md) | Python 3.14 docs (PDF + HTML) | Think Python 2e (⚠️ old; 3e is online) |
| [backend](backend/README.md) | FastAPI, Pydantic, HTTPX, Requests, pytest, PostgreSQL 19 | — |
| [devops](devops/README.md) | Pro Git 2e, Docker manuals | — |
| [llm](llm/README.md) | (vendor docs online only) | 7 papers |
| [rag](rag/README.md) | Chroma, pgvector | 5 papers |
| [ml](ml/README.md) | NumPy (HTML), scikit-learn User Guide | — |
| [agents](agents/README.md) | MCP specification | 2 papers |
| [dsa](dsa/README.md) | — | Open Data Structures (Python) |

**Not downloaded, link only:** Claude/OpenAI API docs (providers publish no offline copy), Think Python 3e
(an online notebook book), LangGraph, Sentence Transformers, SQLBolt, NeetCode, Google ML Crash Course, blogs and videos.
