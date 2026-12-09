# 📚 RAG shelf (embeddings · vector search · chunking · reranking · evaluation)
*Librarian · checked 2026-12-09*

## 1. Official documentation
| What | Local copy | Online | License |
|---|---|---|---|
| Chroma docs (commit de23e66, 2026-11-28) | `official-chroma-docs/` | https://docs.trychroma.com/ | Apache-2.0 |
| pgvector README (the official docs, commit 5ffa949) | `official-pgvector-docs/README.md` | https://github.com/pgvector/pgvector | PostgreSQL License |
| PostgreSQL 19 manual (for pgvector) | `../backend/official-postgresql-19-A4.pdf` | https://www.postgresql.org/docs/current/ | PostgreSQL License |
| Sentence Transformers docs (embeddings, rerankers) | (online) | https://sbert.net/ | Apache-2.0 |
| NumPy docs (cosine similarity by hand) | `../ml/official-numpy-docs-html.zip` | https://numpy.org/doc/stable/ | BSD-3 |

## 2. Primary sources: papers (local PDFs from arXiv)
| Paper | Local copy | Lesson topic |
|---|---|---|
| Reimers & Gurevych 2019, Sentence-BERT | `paper-1908.10084-sentence-bert.pdf` | Embeddings |
| Karpukhin et al. 2020, Dense Passage Retrieval | `paper-2004.04906-dense-passage-retrieval.pdf` | Vector search |
| Lewis et al. 2020, Retrieval-Augmented Generation | `paper-2005.11401-rag-lewis-2020.pdf` | RAG architecture |
| Liu et al. 2023, *Lost in the Middle* | `paper-2307.03172-lost-in-the-middle.pdf` | Context placement, chunk ordering |
| Es et al. 2023, RAGAS | `paper-2309.15217-ragas-eval.pdf` | Faithfulness, RAG evaluation |

## 3. Supplementary (link only)
| What | Link | Why |
|---|---|---|
| Pinecone Learn: chunking strategies | https://www.pinecone.io/learn/chunking-strategies/ | Practical chunking trade-offs |
| Anthropic: Contextual Retrieval | https://www.anthropic.com/news/contextual-retrieval | Hybrid search + reranking, with measured gains |
