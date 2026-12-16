# Engineering AI Agents: Resource Library

This list was put together for a 12-week course that starts from zero, and every item is here for a reason. **★ = start with this one.** All links were checked on 8 December 2026. The field moves every week, so be careful with anything described as "the latest".

---

## 1. Starting from zero (Weeks 1–3)

### Python
| | Resource | Why it's here |
|---|---|---|
| ★ | [Harvard CS50P: Introduction to Programming with Python](https://cs50.harvard.edu/python/) | Free, with excellent lectures and problem sets. The best course for going from zero to Python. |
| | [The official Python tutorial](https://docs.python.org/3/tutorial/) | The reference you'll keep coming back to |
| | [Automate the Boring Stuff with Python](https://automatetheboringstuff.com/) | A free book of practical scripts that keeps beginners motivated |
| | [Real Python](https://realpython.com/) | Clear articles on async, typing, testing and packaging |
| | [uv documentation](https://docs.astral.sh/uv/) | The package and project manager we use in every lab |
| | [Pydantic: why use it](https://docs.pydantic.dev/latest/why/) | Validation, your first guardrail |
| | [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/) | The API framework behind Clause |
| | [Pro Git (free book)](https://git-scm.com/book) | Git, explained properly |

### AI foundations (light and intuitive)
| | Resource | Why it's here |
|---|---|---|
| ★ | [Andrej Karpathy: Intro to Large Language Models](https://www.youtube.com/watch?v=zjkBMFhNj_g) | The best one-hour overview of LLMs |
| ★ | [3Blue1Brown: Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M) | A visual feel for how attention works |
| | [3Blue1Brown: Neural networks series](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) | How networks learn, without heavy maths |
| | [Andrej Karpathy: Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI) | From pre-training to RLHF, in depth |
| | [Google Machine Learning Crash Course](https://developers.google.com/machine-learning/crash-course) | The classic ML concepts, for free |
| | [Teachable Machine](https://teachablemachine.withgoogle.com/) · [TensorFlow Playground](https://playground.tensorflow.org/) | Learn ML by playing with it (Day 4) |
| | [Transformer Explainer](https://poloclub.github.io/transformer-explainer/) · [LLM Visualization](https://bbycroft.net/llm) | Watch a model work, one token at a time |
| | [Jay Alammar: The Illustrated Transformer](https://jalammar.github.io/illustrated-transformer/) | The classic visual explanation |
| | [Tiktokenizer](https://tiktokenizer.vercel.app/) | See how text (Urdu too) gets split into tokens |

---

## 2. Agents and the LangChain ecosystem (Weeks 4–8)

### Essays you should read
| | Resource | Why it's here |
|---|---|---|
| ★ | [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents) | Workflows vs agents, and the patterns we build in class |
| ★ | [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents) | Good tool design is half of what makes an agent good |
| ★ | [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents) | What belongs in the context window, and what doesn't |
| | [Manus: Context Engineering for AI Agents](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus) | Lessons from an agent running in production |
| | [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system) | When multi-agent systems work |
| | [Cognition: Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents) | When they don't (read both) |
| | [Lilian Weng: LLM Powered Autonomous Agents](https://lilianweng.github.io/posts/2023-06-23-agent/) | The classic overview of planning, memory and tools |
| | [Eugene Yan: Patterns for Building LLM-based Systems](https://eugeneyan.com/writing/llm-patterns/) | Evals, RAG, guardrails and caching on one map |

### Papers (read the abstract and the figures first)
| Paper | The idea in one line |
|---|---|
| [Attention Is All You Need (2017)](https://arxiv.org/abs/1706.03762) | The Transformer |
| [Chain-of-Thought Prompting (2022)](https://arxiv.org/abs/2201.11903) | Reasoning step by step gives better answers |
| [ReAct (2022)](https://arxiv.org/abs/2210.03629) | Mixing reasoning and acting: the agent loop |
| [Toolformer (2023)](https://arxiv.org/abs/2302.04761) | Models can learn when to call tools |
| [Reflexion (2023)](https://arxiv.org/abs/2303.11366) | Agents get better by reflecting on their failures |
| [Retrieval-Augmented Generation (2020)](https://arxiv.org/abs/2005.11401) | Grounding generated text in retrieved documents |
| [Lost in the Middle (2023)](https://arxiv.org/abs/2307.03172) | Models miss facts buried in the middle of the context |
| [MemGPT (2023)](https://arxiv.org/abs/2310.08560) | Layers of memory for LLM agents |
| [Generative Agents (2023)](https://arxiv.org/abs/2304.03442) | Memory, reflection and planning in simulated people |

### Frameworks and courses
| | Resource | Why it's here |
|---|---|---|
| ★ | [LangChain Academy (free)](https://academy.langchain.com/) | The official courses on LangChain, LangGraph, Deep Agents and LangSmith |
| ★ | [LangChain docs](https://docs.langchain.com/) | `create_agent`, middleware, MCP, memory and evals |
| | [LangChain prebuilt middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in) | Retries, fallbacks, PII, HITL, summarization and more |
| | [Deep Agents overview](https://docs.langchain.com/oss/python/deepagents/overview) | LangChain's agent harness: planning, subagents and files |
| | [Hugging Face Agents Course (free, with a certificate)](https://huggingface.co/learn/agents-course) | A second point of view that isn't tied to one framework |
| | [Hugging Face LLM Course](https://huggingface.co/learn/llm-course) | Hands-on work with transformers and fine-tuning |
| | [DeepLearning.AI short courses](https://www.deeplearning.ai/short-courses/) | One-hour courses on lots of agent topics |

### Data, RAG and memory on Postgres
| | Resource | Why it's here |
|---|---|---|
| ★ | [pgvector](https://github.com/pgvector/pgvector) | Vector search inside Postgres |
| ★ | [Supabase: hybrid search](https://supabase.com/docs/guides/ai/hybrid-search) | tsvector plus pgvector, with SQL you can read |
| | [Neon: BM25 + vector + RRF](https://neon.com/guides/hybrid-search-postgres-bm25-vector-rrf) | Hybrid search in a single query |
| | [Tiger Data: pg_textsearch](https://www.tigerdata.com/blog/introducing-pg_textsearch-true-bm25-ranking-hybrid-retrieval-postgres) | True BM25 ranking inside Postgres |
| | [LangChain: long-term memory](https://docs.langchain.com/oss/python/langchain/long-term-memory) | `PostgresStore` with a vector index |

### Protocols and standards
| Standard | What it is |
|---|---|
| [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) | How agents connect to tools. This version has a stateless core. |
| [Agent Skills](https://agentskills.io/) | Portable `SKILL.md` folders, donated to the Agentic AI Foundation in October 2026 |
| [AGENTS.md](https://agents.md/) | One instructions file that every coding agent can read |

---

## 3. Coding agents (Weeks 9–10)

| | Resource | Why it's here |
|---|---|---|
| ★ | [Claude Code docs](https://code.claude.com/docs) and [What's new](https://code.claude.com/docs/en/whats-new.md) | The product SAI Code learns from |
| ★ | [Anthropic: Claude Code sandboxing](https://anthropic.com/engineering/claude-code-sandboxing) | How filesystem and network isolation work |
| ★ | [sandbox-runtime (srt)](https://github.com/anthropic-experimental/sandbox-runtime) | The open-source sandbox we use on Day 44 |
| | [Mario Zechner: building pi](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/) | The case for a minimal harness with four tools |
| | [DeepSeek Harness](https://deepseek.com/harness/en/) | "Everything is a plugin", and every run can be traced |
| | [Hermes Agent (Nous Research)](https://hermes-agent.nousresearch.com/ai-agent-platform) | Skills that improve themselves, memory, and many channels |
| | [CSA: OpenClaw hardening guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/) | What happens when security falls behind growth |
| | [mini-SWE-agent](https://github.com/SWE-agent/mini-swe-agent) | A tiny agent that still scores on SWE-bench |

---

## 4. Evaluation and benchmarks (Weeks 3, 5, 10, 11)

| | Resource | Why it's here |
|---|---|---|
| ★ | [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/) | The essay that defined eval-driven development |
| ★ | [τ-bench paper (2024)](https://arxiv.org/abs/2406.12045) · [τ²-bench repo](https://github.com/sierra-research/tau2-bench) | Simulated customers and outcomes graded against a policy: the benchmark for Clause |
| | [Judging LLM-as-a-Judge (MT-Bench, 2023)](https://arxiv.org/abs/2306.05685) | The biases judges have, and how to measure them |
| | [SWE-bench paper (2023)](https://arxiv.org/abs/2310.06770) · [swebench.com](https://www.swebench.com/) | Real GitHub issues used as tasks |
| | [Terminal-Bench paper (2026)](https://arxiv.org/abs/2601.11868) | 89 hard terminal tasks that test the harness and the model together |
| | [LangSmith: trajectory evals](https://docs.langchain.com/langsmith/trajectory-evals) · [multi-turn simulation](https://docs.langchain.com/langsmith/multi-turn-simulation) | How-to guides for agent evals |
| | [Langfuse](https://langfuse.com/) | Open-source tracing, datasets and LLM-as-a-judge, and you can host it yourself |
| | [LMArena](https://lmarena.ai/) · [Artificial Analysis](https://artificialanalysis.ai/) | Compare current models before you pick one |

---

## 5. Safety and security (Weeks 4, 9, 11)

| | Resource | Why it's here |
|---|---|---|
| ★ | [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/) | The list of risks every agent engineer should know |
| ★ | [Simon Willison: The lethal trifecta](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/) | Private data, plus untrusted content, plus a way out, equals data theft |
| | [CaMeL: Defeating Prompt Injections by Design (2025)](https://arxiv.org/abs/2503.18813) | Defenses built into the architecture |
| | [promptfoo: OWASP Agentic red-teaming](https://www.promptfoo.dev/docs/red-team/owasp-agentic-ai/) | The tool we use on red-team day |
| | [Simon Willison's blog](https://simonwillison.net/) | The best ongoing commentary on prompt injection |

---

## 6. Production, voice and physical AI (Week 12)

| | Resource | Why it's here |
|---|---|---|
| ★ | [Chip Huyen: AI Engineering (O'Reilly, 2025)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/) | The textbook for this job |
| | [Andrej Karpathy: Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ) | Software 3.0, and where agents fit in |
| | [vLLM](https://github.com/vllm-project/vllm) · [Ollama](https://ollama.com/) | Serving models yourself, from GPU servers down to laptops |
| | [Sebastian Raschka: Build a Large Language Model (From Scratch)](https://www.manning.com/books/build-a-large-language-model-from-scratch) | For students who want to see what's under the hood |
| | [LiveKit Agents](https://docs.livekit.io/agents/) · [Pipecat](https://github.com/pipecat-ai/pipecat) | Frameworks for real-time voice agents |
| | [Hugging Face Microduck ($399)](https://techcrunch.com/2026/08/27/hugging-face-is-selling-a-cute-399-open-source-duck-robot-microduck/) · [Open Duck Mini](https://github.com/apirrone/Open_Duck_Mini) | Physical AI you can afford, trained with reinforcement learning |
| | [LeRobot](https://github.com/huggingface/lerobot) | Open-source robot learning: datasets, policies and simulation |

---

## 7. The products we learn from

| Product | What to read |
|---|---|
| Fin (formerly Intercom, now part of Salesforce) | [fin.ai](https://fin.ai/) · [Fin 3: Procedures, Simulations](https://www.intercom.com/en/blog/whats-new-with-fin-3) · [Fin 4: Customer Agent, Operator, HITL](https://www.intercom.com/blog/fin-4-customer-agent-operator-and-major-upgrades-to-the-intercom-helpdesk) |
| Claude Code (Anthropic) | [Docs](https://code.claude.com/docs) · [Changelog](https://code.claude.com/docs/en/changelog) |

## 8. Keeping up without drowning (pick two)

- [Latent Space](https://www.latent.space/): the AI engineer's podcast and newsletter
- [AI Engineer on YouTube](https://www.youtube.com/@aiDotEngineer): conference talks from people who ship agents
- [Simon Willison's blog](https://simonwillison.net/): daily, practical and skeptical
- One lab blog of your choice (Anthropic Engineering, OpenAI, Google DeepMind, LangChain)

**A good rule:** 30 minutes of reading a day beats 5 hours on a Sunday. Build something small with every big idea you read about.
