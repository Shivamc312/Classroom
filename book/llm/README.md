# 📚 LLM shelf
*Librarian · checked 2026-12-09*

## 1. Official / vendor documentation (online; providers don't publish offline copies)
| What | Link | Use for |
|---|---|---|
| Claude API docs (Anthropic) | https://docs.claude.com/ | Messages API, tokens, pricing, prompt caching, tool use |
| OpenAI API docs | https://platform.openai.com/docs | Comparison: structured outputs, tokenization |
| Hugging Face Transformers docs | https://huggingface.co/docs/transformers | Tokenizers, model internals, running open models |
| Hugging Face LLM Course (free) | https://huggingface.co/learn/llm-course | Guided theory + code |

## 2. Primary sources: papers (local PDFs from arXiv)
arXiv distributes these freely. Copies are for personal study.
| Paper | Local copy | Lesson topic |
|---|---|---|
| Sennrich et al. 2015, BPE subword tokenization | `paper-1508.07909-bpe-subword-tokenization.pdf` | Tokens |
| Vaswani et al. 2017, *Attention Is All You Need* | `paper-1706.03762-attention-is-all-you-need.pdf` | Transformers & attention |
| Holtzman et al. 2019, nucleus (top-p) sampling | `paper-1904.09751-nucleus-sampling-top-p.pdf` | Sampling |
| Brown et al. 2020, GPT-3 | `paper-2005.14165-gpt3-few-shot-learners.pdf` | Pretraining, in-context learning |
| Hoffmann et al. 2022, Chinchilla scaling | `paper-2203.15556-chinchilla-scaling.pdf` | Pretraining compute vs data |
| Ouyang et al. 2022, InstructGPT (SFT + RLHF) | `paper-2203.02155-instructgpt-rlhf.pdf` | SFT vs RLHF |
| Rafailov et al. 2023, DPO | `paper-2305.18290-dpo.pdf` | DPO |

## 3. Supplementary (link only)
| What | Link | Why |
|---|---|---|
| Jay Alammar, "The Illustrated Transformer" | https://jalammar.github.io/illustrated-transformer/ | Visual intuition for attention |
| Andrej Karpathy, "Let's build GPT" (video) | https://www.youtube.com/watch?v=kCc8FmEb1nY | Builds a transformer from scratch |
