# Day-by-Day Plan: 60 Sessions

> This file is generated from `tools/curriculum.py`, so don't edit it by hand. Change the data there, then run `uv run tools/curriculum.py`.
> Interactive version: [roadmap.html](roadmap.html)

**Every session is 3 hours:** a 15-minute hook (a paper, video or news story) · 60 minutes on the concept, using the interactive page · a 15-minute Python Power-Up · a 75-minute lab · 15 minutes for the knowledge check and career corner.

## Week 1: Hello, AI  ·  *Foundations*

**Outcome:** By Friday you can map out the AI world, write simple Python programs, use Git, and explain how an LLM predicts the next token.  
**Clause:** Run the demo, read the spec · **SAI Code:** Run the demo, read the spec

### Day 1: Meet Your Agents: the AI map, Fin vs Claude Code, and setup

`AI foundations` `Agents` `Python` `Career`

**You will be able to:**
- Explain AI → ML → DL → GenAI → Agents with one example each
- Describe the agent loop (think → act → observe) and point to it in Fin and Claude Code
- Install Python, uv, VS Code and Git, and run your first program

**Concepts:** The AI family tree · Next-token prediction in one picture · Agent = model + tools + loop + memory + guardrails · Fin vs Claude Code teardown · The two course products · The AI Engineer job in 2026  
**Python Power-Up:** print(), variables, if/else: a 10-line rule-based support bot  
**Lab:** Install the toolchain, run hello.py and support_bot_v0.py, and watch the rule-based bot fail on real customer messages  
**Clause:** Live demo + read the spec  
**SAI Code:** Live demo + read the spec  
**Hook (Video):** [Andrej Karpathy: Intro to Large Language Models (1 h)](https://www.youtube.com/watch?v=zjkBMFhNj_g)  
**Knowledge check:** AI vocabulary, agent loop, workflow vs agent, safety basics (15 Qs)  
**Career corner:** Set up your LinkedIn and GitHub profiles and post "Day 1 of 60"

### Day 2: Python 1: values, variables, strings and money

`Python`

**You will be able to:**
- Use int, float, str, bool and Decimal correctly
- Format output with f-strings
- Read input and convert types safely

**Concepts:** Types and variables · Strings and f-strings · Why money is never float (Decimal) · input() and type conversion  
**Python Power-Up:** Variables, arithmetic, strings, Decimal  
**Lab:** Build a refund-window and delivery-fee calculator from the shop handbook rules  
**Hook (Course):** [Harvard CS50P: Introduction to Programming with Python (free)](https://cs50.harvard.edu/python/)  
**Knowledge check:** Types, string methods, Decimal vs float  
**Career corner:** Follow 5 AI engineers whose work you admire

### Day 3: Python 2: decisions, loops and collections

`Python` `Evals`

**You will be able to:**
- Use lists, dicts and sets
- Write for/while loops and comprehensions
- Measure accuracy for the first time

**Concepts:** if/elif/else · for and while · list, dict, set, tuple · Comprehensions · Accuracy = correct / total  
**Python Power-Up:** Collections, loops, comprehensions  
**Lab:** Build a keyword ticket router (refund, delivery, payment or other), score it on 20 labelled messages, and find its blind spots  
**Hook (Docs):** [The official Python tutorial](https://docs.python.org/3/tutorial/)  
**Knowledge check:** Loops, dict lookups, computing accuracy  
**Career corner:** Write your first build-in-public post

### Day 4: Python 3: functions, files, JSON, plus how machines learn

`Python` `AI foundations`

**You will be able to:**
- Write functions with parameters and return values
- Save and load JSON files
- Explain supervised learning, deep learning, CV and NLP in plain words

**Concepts:** Functions and scope · Modules and imports · pathlib, open(), json · ML crash tour: data → model → prediction · Deep learning, computer vision, NLP  
**Python Power-Up:** def, return, modules, pathlib, json  
**Lab:** Build a tickets.json store (add, list, search), then train a Teachable Machine model live in class  
**Hook (Interactive):** [Teachable Machine: train an image model in your browser](https://teachablemachine.withgoogle.com/)  
**Knowledge check:** Functions, JSON, ML vocabulary (training, label, overfitting)  
**Career corner:** What the different AI job titles mean

### Day 5: Terminal, Git and GitHub, plus transformers in 30 minutes

`Python` `AI foundations` `LLMs`

**You will be able to:**
- Use the terminal, Git branches and pull requests
- Explain tokens, embeddings and attention at a high level

**Concepts:** Shell basics · git add/commit/branch/merge · Pull requests and review · Tokens, embeddings, attention, next-token prediction  
**Python Power-Up:** Running scripts, virtual environments with uv  
**Lab:** Create your course repo, open your first PR, and explore Transformer Explainer  
**Clause:** Clone Clause and run it (instructor-supported)  
**SAI Code:** Install SAI Code with uv tool install  
**Hook (Video):** [3Blue1Brown: Transformers, the tech behind LLMs](https://www.youtube.com/watch?v=wjZofJX0v4M)  
**Knowledge check:** Weekly quiz: Week 1 (20 Qs)  
**Career corner:** What makes a great GitHub README

## Week 2: Python for Engineers  ·  *Foundations*

**Outcome:** By Friday you can write typed, tested Python that validates its input, and run a small FastAPI service with CI.  
**Clause:** Ticket API v0 (pre-Clause) · **SAI Code:** —

### Day 6: Errors, debugging and logging

`Python`

**You will be able to:**
- Read a traceback
- Handle errors with try/except
- Use the VS Code debugger and logging

**Concepts:** Exceptions and tracebacks · try/except/else/finally · Custom exceptions · logging levels · Debugger breakpoints  
**Python Power-Up:** Exceptions, logging  
**Lab:** Make the ticket router crash-proof and add useful logs  
**Hook (Docs):** [The official Python tutorial](https://docs.python.org/3/tutorial/)  
**Knowledge check:** Exception flow, logging levels  
**Career corner:** Asking good technical questions

### Day 7: Classes and dataclasses: model the support domain

`Python`

**You will be able to:**
- Write classes with methods
- Use dataclasses and Enum
- Model Customer, Order and Ticket

**Concepts:** Classes, __init__, methods · dataclasses · Enum · Composition over inheritance  
**Python Power-Up:** OOP, dataclasses, Enum  
**Lab:** Write Order.is_refundable() for the 14-day rule and the 7-day electronics rule, including the edge cases  
**Hook (Course):** [Harvard CS50P: Introduction to Programming with Python (free)](https://cs50.harvard.edu/python/)  
**Knowledge check:** Classes vs instances, dataclass fields  
**Career corner:** Pair programming etiquette

### Day 8: Type hints, Pydantic v2 and settings: validation is your first guardrail

`Python` `Safety`

**You will be able to:**
- Add type hints
- Validate data with Pydantic
- Load secrets from .env safely

**Concepts:** Type hints and mypy · Pydantic models, validators, constraints · pydantic-settings and .env · Secret hygiene and .gitignore  
**Python Power-Up:** typing, Pydantic, pydantic-settings  
**Lab:** Write Ticket and Order schemas with an order-ID regex, Decimal for money, and strict extra='forbid'  
**Clause:** Read Clause's schemas/ and core/config.py  
**Hook (Docs):** [Pydantic: why use it](https://docs.pydantic.dev/latest/why/)  
**Knowledge check:** Validation errors, extra='forbid', secrets  
**Career corner:** What happens when someone commits a secret

### Day 9: HTTP, APIs and FastAPI

`Python`

**You will be able to:**
- Explain requests, responses and status codes
- Build REST endpoints with FastAPI
- Call APIs with httpx

**Concepts:** HTTP methods and status codes · JSON APIs · FastAPI routes, path/body params · OpenAPI docs · httpx client  
**Python Power-Up:** Decorators (how @app.get works)  
**Lab:** Build Ticket API v0 with /health, POST /tickets and GET /tickets/{id}  
**Clause:** Read Clause's main.py  
**Hook (Docs):** [FastAPI tutorial](https://fastapi.tiangolo.com/tutorial/)  
**Knowledge check:** Status codes, request validation  
**Career corner:** How to read API docs quickly

### Day 10: Testing and project structure: pytest, uv, ruff, CI

`Python` `LLMOps`

**You will be able to:**
- Write unit tests with pytest
- Structure a uv project
- Run lint and tests in GitHub Actions

**Concepts:** pytest, fixtures, parametrize · uv init/add/sync/run · ruff and mypy · GitHub Actions CI  
**Python Power-Up:** Testing, packaging basics  
**Lab:** Write tests for the refund rules and add a CI badge to your repo  
**SAI Code:** Read SAI Code's CI workflow (pinned actions, least privilege)  
**Hook (Docs):** [uv: the Python package and project manager](https://docs.astral.sh/uv/)  
**Knowledge check:** Weekly quiz: Week 2 (20 Qs)  
**Career corner:** Your first portfolio project page

## Week 3: Async, Data & First LLM Calls  ·  *Foundations*

**Outcome:** By Friday you can use async Python, PostgreSQL and LLM APIs, and you've run your first eval.  
**Clause:** Shop database + ticket classifier · **SAI Code:** —

### Day 11: Async Python: why agents need concurrency

`Python`

**You will be able to:**
- Write async functions
- Run tasks concurrently with gather
- Add timeouts and limits

**Concepts:** Event loop · async/await · asyncio.gather, Semaphore, timeouts · httpx.AsyncClient · Generators (preview of streaming)  
**Python Power-Up:** asyncio, generators  
**Lab:** Fetch 20 URLs one by one, then all at once, and add a semaphore and timeouts  
**Hook (Docs):** [Python asyncio: high-level API](https://docs.python.org/3/library/asyncio.html)  
**Knowledge check:** await, gather, blocking calls  
**Career corner:** Explaining concurrency in interviews

### Day 12: SQL and PostgreSQL for agents

`Python` `RAG & data` `Safety`

**You will be able to:**
- Create tables, keys and joins
- Use psycopg 3 with parameters
- See SQL injection happen and prevent it

**Concepts:** Postgres via Docker or Supabase free tier · Tables, keys, joins, indexes · Parameterized queries · SQL injection demo  
**Python Power-Up:** Context managers (with), psycopg  
**Lab:** Build the shop database (customers, orders with a customer_id, order_items) and a repository module  
**Clause:** New orders schema with ownership (prepares the C-01 fix)  
**Hook (Repo):** [pgvector: vector search for Postgres](https://github.com/pgvector/pgvector)  
**Knowledge check:** JOINs, parameters vs string formatting  
**Career corner:** Why SQL matters so much for AI engineers

### Day 13: LLMs for builders I: tokens, context, cost and latency

`LLMs`

**You will be able to:**
- Call an LLM API and stream output
- Estimate tokens, cost and latency
- Switch providers with one interface

**Concepts:** Tokens and context windows · Sampling (temperature, top-p) · Pricing and rate limits · The model landscape, December 2026 · init_chat_model across Gemini, Ollama and OpenRouter  
**Python Power-Up:** Environment variables, streaming iterators  
**Lab:** Write hello_llm.py: send the same prompt to 3 providers and log the tokens, latency and cost  
**Hook (Video):** [Andrej Karpathy: Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI)  
**Knowledge check:** Tokens, context window, temperature  
**Career corner:** Reading model cards and pricing pages

### Day 14: LLMs for builders II: prompts, structured output and local models

`LLMs` `Safety`

**You will be able to:**
- Write system prompts that hold
- Get typed output with Pydantic
- Run a local model and estimate VRAM

**Concepts:** Messages and roles · Prompt patterns: delimiters, few-shot, thinking · Structured output · Hallucination · Local models: Ollama, quantization, VRAM math  
**Python Power-Up:** Pydantic for LLM output  
**Lab:** Build a ticket classifier with structured output, and improve the prompt from v1 to v3  
**Hook (Interactive):** [Tiktokenizer: see how text becomes tokens](https://tiktokenizer.vercel.app/)  
**Knowledge check:** Structured output, few-shot, quantization  
**Career corner:** Why companies hire for evaluation skills, not "prompt engineering"

### Day 15: Your first eval: measure an LLM feature

`Evals` `LLMs`

**You will be able to:**
- Build a labelled dataset
- Compute accuracy and a confusion matrix
- Compare prompts and models on quality, cost and latency

**Concepts:** Golden datasets · Accuracy, precision, recall · Cost and latency per call · Writing an eval report  
**Python Power-Up:** csv/json, collections.Counter  
**Lab:** Label 30 tickets, compare 2 models with 2 prompts each, and write a 1-page eval report  
**Hook (Blog):** [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)  
**Knowledge check:** Weekly quiz: Week 3 (20 Qs)  
**Career corner:** How AI engineering interviews work in 2026

## Week 4: Agents from First Principles  ·  *Agent Core*

**Outcome:** By Friday you've built an agent loop with raw tool calling, then made it safer with a policy engine.  
**Clause:** — · **SAI Code:** mini-agent from scratch → review SAI Code 0.3

### Day 16: What is an agent? Workflows vs agents

`Agents`

**You will be able to:**
- Tell workflows from agents
- Pick the simplest design that works
- Explain ReAct

**Concepts:** Augmented LLM · Workflows: chain, route, parallelize · Agents: the loop · Autonomy levels · When not to build an agent  
**Python Power-Up:** Functions as values (callables)  
**Lab:** Sort 10 real business requests into workflow, agent or neither, and explain each choice  
**Hook (Blog):** [Anthropic: Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)  
**Knowledge check:** Workflow vs agent, ReAct  
**Career corner:** Scoping a project, the skill clients pay for

### Day 17: Tool calling in depth

`Agents` `LLMs`

**You will be able to:**
- Define tools with JSON Schema
- Write tool descriptions the model understands
- Return errors the model can act on

**Concepts:** Function calling flow · JSON Schema · Agent-computer interface (ACI) · Parallel calls · Errors as observations · Output size limits  
**Python Power-Up:** dicts ↔ JSON Schema, **kwargs  
**Lab:** Write order and calculator tools by hand with the raw SDK, break them with bad descriptions, then fix them  
**Hook (Blog):** [Anthropic: Writing effective tools for agents](https://www.anthropic.com/engineering/writing-tools-for-agents)  
**Knowledge check:** Tool schema design  
**Career corner:** Show your reasoning in code reviews

### Day 18: Build an agent loop from scratch

`Agents` `SAI Code`

**You will be able to:**
- Write a provider-neutral agent loop in ~80 lines
- Add a step limit and token counting

**Concepts:** The loop: model → tool calls → results → model · Stop conditions · Message history · Minimal harness philosophy (pi)  
**Python Power-Up:** while loops, Protocols (provider interface)  
**Lab:** Build mini-agent v0.1, a read-only coding agent with list, read, glob and grep  
**SAI Code:** mini-agent v0.1 (from scratch)  
**Hook (Blog):** [Mario Zechner: What I learned building a minimal coding agent (pi)](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)  
**Knowledge check:** Loop termination, history growth  
**Career corner:** Share your 80-line agent in a build-in-public post

### Day 19: Agent security 101: injection, trifecta and permissions

`Safety` `SAI Code`

**You will be able to:**
- Run a prompt-injection attack on your own agent
- Explain the lethal trifecta
- Implement allow/ask/deny with path confinement

**Concepts:** Direct and indirect prompt injection · Lethal trifecta · Confused deputy · Path traversal and symlinks · Diff approvals  
**Python Power-Up:** pathlib.resolve(), fnmatch  
**Lab:** Build mini-agent v0.2: write and edit tools with diff approval, plus a policy engine  
**SAI Code:** mini-agent v0.2  
**Hook (Blog):** [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)  
**Knowledge check:** Injection types, trifecta, confinement  
**Career corner:** How security thinking sets senior engineers apart

### Day 20: Code review day: SAI Code 0.3 and the policy PoC

`SAI Code` `Safety`

**You will be able to:**
- Read a real codebase top-down
- Reproduce a vulnerability with a PoC
- Write a fix with a test

**Concepts:** Layered config and locked policy · Event bus and audit log · STRIDE-lite threat modeling · Findings S-01…S-15  
**Python Power-Up:** Reading code: entry points, call graphs  
**Lab:** Run tools/saicode_policy_poc.py, then fix S-04, S-05 and S-08 with tests  
**SAI Code:** Review 0.3.0 → first security PRs  
**Hook (Standard):** [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/)  
**Knowledge check:** Weekly quiz: Week 4 (20 Qs)  
**Career corner:** Why reading other people's code matters so much at work

## Week 5: LangChain v1 & Clause 0.2  ·  *Clause*

**Outcome:** By Friday you've rebuilt the agent with create_agent, middleware and tracing, and CI blocks any eval regression.  
**Clause:** 0.2 · **SAI Code:** —

### Day 21: The LangChain v1 ecosystem

`Agents` `Clause`

**You will be able to:**
- Map langchain, langgraph, deepagents and LangSmith
- Rebuild your loop with create_agent
- Decide framework vs custom

**Concepts:** create_agent · init_chat_model · Messages and content blocks · @tool and ToolRuntime · Framework vs custom harness  
**Python Power-Up:** Decorators in depth (@tool)  
**Lab:** Rebuild the Day 18 agent in 20 lines with create_agent and compare the traces  
**Hook (Course):** [LangChain Academy (free): LangChain, LangGraph, Deep Agents, LangSmith](https://academy.langchain.com/)  
**Knowledge check:** create_agent parts, tool decorator  
**Career corner:** Knowing when not to use a framework

### Day 22: Clause architecture tour and first fixes

`Clause`

**You will be able to:**
- Explain every folder of Clause
- Fix C-03 and C-07 with regression tests
- Write an AGENTS.md that coding agents follow

**Concepts:** From Fin teardown to Clause spec · Production project layout · Settings, schemas, versioned prompts · Lifespan and dependency injection  
**Python Power-Up:** Async context managers (lifespan)  
**Lab:** Get Clause running locally, make the per-turn sources test pass, and add safe defaults with fail-fast startup checks  
**Clause:** 0.2: C-03, C-07 fixed  
**Hook (Blog):** [Intercom: What's new with Fin 3 (Procedures, Simulations)](https://www.intercom.com/en/blog/whats-new-with-fin-3)  
**Knowledge check:** Request lifecycle in Clause  
**Career corner:** Writing a design doc

### Day 23: Middleware: extend the agent loop

`Clause` `Safety`

**You will be able to:**
- Explain middleware hooks
- Compose limits, retries, fallback and summarization
- Write custom middleware

**Concepts:** before/after model, wrap model/tool call · ModelCallLimit, ToolCallLimit · ModelRetry, ModelFallback, ToolError · Summarization, ContextEditing  
**Python Power-Up:** Classes with hooks, functools.wraps  
**Lab:** Write custom middleware for timing, tokens and cost, and hand off to a human gracefully when something fails (C-13)  
**Clause:** 0.2: resilient stack  
**Hook (Docs):** [LangChain prebuilt middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in)  
**Knowledge check:** Middleware order and hooks  
**Career corner:** Explaining trade-offs out loud

### Day 24: Observability with Langfuse and OpenTelemetry

`Clause` `LLMOps`

**You will be able to:**
- Trace every model and tool call
- Measure cost per conversation
- Find a slow step from a trace

**Concepts:** Traces and spans · OpenTelemetry · Langfuse self-host vs cloud · Prompt management · p50/p95 latency  
**Python Power-Up:** Structured logging, contextvars  
**Lab:** Trace Clause end to end and build a dashboard of latency, cost and tool usage  
**Clause:** 0.2: tracing on (C-14)  
**Hook (Docs):** [Langfuse: open-source tracing, evals and prompt management](https://langfuse.com/)  
**Knowledge check:** Trace vs log vs metric  
**Career corner:** Building dashboards that managers understand

### Day 25: Eval-driven development and CI gates

`Clause` `Evals`

**You will be able to:**
- Grade with the right method
- Attribute failures correctly
- Block regressions in CI

**Concepts:** Exact, regex, numeric and LLM graders · Use the real trajectory · Effective config recording · Concurrency with semaphores · CI thresholds  
**Python Power-Up:** asyncio.Semaphore, re  
**Lab:** Run Clause eval v2 in GitHub Actions (fixes C-06, C-09a/b)  
**Clause:** 0.2 released  
**Hook (Blog):** [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)  
**Knowledge check:** Weekly quiz: Week 5 (20 Qs)  
**Career corner:** Backing up your claims with measurements

## Week 6: RAG & Data on Postgres  ·  *Clause*

**Outcome:** By Friday Qdrant is gone: Clause searches with pgvector plus full-text search, and you can measure how good its retrieval is.  
**Clause:** 0.4 · **SAI Code:** —

### Day 26: Embeddings and vector search on pgvector

`RAG & data` `Clause`

**You will be able to:**
- Explain embeddings as coordinates of meaning
- Run KNN in SQL
- Choose HNSW vs IVFFlat

**Concepts:** Embeddings · Cosine distance · ANN indexes: HNSW, IVFFlat · Embedding model choice, dims and cost  
**Python Power-Up:** numpy basics, vectors  
**Lab:** Embed the handbook into a pgvector table and query neighbors in SQL  
**Clause:** 0.3: pgvector table  
**Hook (Repo):** [pgvector: vector search for Postgres](https://github.com/pgvector/pgvector)  
**Knowledge check:** Cosine, HNSW  
**Career corner:** Explaining RAG to a non-technical client

### Day 27: Ingestion and data quality: what data agents need

`RAG & data` `Clause` `Safety`

**You will be able to:**
- Parse structure-first (Markdown over PDF)
- Attach audience, section and version metadata
- Enforce access in SQL, not in prompts

**Concepts:** What data agents need · Parsing and cleaning · Structure-aware chunking · Metadata and ACL filters · Deduplication and freshness  
**Python Power-Up:** re, pathlib, generators for pipelines  
**Lab:** Move from Qdrant to pgvector, with audience='public' enforced in the WHERE clause (fixes C-08, C-10)  
**Clause:** 0.3: Postgres-only retrieval  
**Hook (Paper):** [Retrieval-Augmented Generation for Knowledge-Intensive NLP (2020)](https://arxiv.org/abs/2005.11401)  
**Knowledge check:** Chunking strategies, ACL filtering  
**Career corner:** The data-quality work nobody talks about

### Day 28: Hybrid search in Postgres: full-text + vectors + RRF

`RAG & data` `Clause`

**You will be able to:**
- Combine keyword and semantic search in one SQL query
- Add a relevance gate
- Rewrite and rerank queries

**Concepts:** tsvector full-text search · BM25 options (pg_textsearch, ParadeDB) · Reciprocal Rank Fusion · Reranking · Query rewriting  
**Python Power-Up:** SQL from Python, dataclasses for results  
**Lab:** Write a hybrid_search() SQL function and A/B test it against dense-only search on the golden set (C-17)  
**Clause:** 0.3: hybrid SQL retriever  
**Hook (Guide):** [Neon: BM25 + vector + RRF in one SQL query](https://neon.com/guides/hybrid-search-postgres-bm25-vector-rrf)  
**Knowledge check:** RRF formula, why hybrid wins  
**Career corner:** Testing your own claims before you make them

### Day 29: Context engineering

`LLMs` `Clause`

**You will be able to:**
- Design a context window on purpose
- Shape tool results
- Use compaction and caching

**Concepts:** Anatomy of a context window · System prompt structure · Just-in-time retrieval · Context rot, lost in the middle · Prompt caching  
**Python Power-Up:** String templates, token counting  
**Lab:** Write Clause prompt v5 and a token budget report for each turn  
**Clause:** 0.4: prompt v5  
**Hook (Blog):** [Anthropic: Effective context engineering for AI agents](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents)  
**Knowledge check:** What belongs in context and what does not  
**Career corner:** Writing prompts is real writing

### Day 30: RAG evals and dataset curation

`RAG & data` `Evals` `Clause`

**You will be able to:**
- Measure retrieval with hit@k, MRR and nDCG
- Check groundedness and citations
- Build eval data from real tickets

**Concepts:** Retrieval metrics · Faithfulness and groundedness · Citation correctness · Synthetic + human-reviewed data · Data selection and quality  
**Python Power-Up:** pandas basics for eval tables  
**Lab:** Build a retrieval eval dashboard and add 50 new cases, including Urdu and Roman Urdu  
**Clause:** 0.4 released  
**Hook (Paper):** [Lost in the Middle: How Language Models Use Long Contexts (2023)](https://arxiv.org/abs/2307.03172)  
**Knowledge check:** Weekly quiz: Week 6 (20 Qs)  
**Career corner:** Turning evals into a case study

## Week 7: LangGraph, Patterns & Procedures  ·  *Clause*

**Outcome:** By Friday Clause has Fin-style procedures, with human approval and actions that are safe and authorized.  
**Clause:** 0.5 · **SAI Code:** —

### Day 31: LangGraph fundamentals

`Agents` `Clause`

**You will be able to:**
- Build graphs with state, nodes and edges
- Route with conditional edges
- Stream and checkpoint a graph

**Concepts:** State and reducers · Nodes and edges · Conditional routing · Subgraphs · Streaming modes · Time travel  
**Python Power-Up:** TypedDict, Annotated, operator.add  
**Lab:** Build a ticket triage graph that classifies, routes, and then answers or escalates  
**Hook (Course):** [LangChain Academy (free): LangChain, LangGraph, Deep Agents, LangSmith](https://academy.langchain.com/)  
**Knowledge check:** Reducers, conditional edges  
**Career corner:** Drawing architecture diagrams

### Day 32: Agent design patterns and scaffolds

`Agents`

**You will be able to:**
- Implement the core patterns
- Choose a pattern by risk, cost and latency

**Concepts:** Chaining, routing, parallelization · Orchestrator-workers · Evaluator-optimizer · Plan-and-execute · Reflection · ReAct  
**Python Power-Up:** asyncio.gather for parallel branches  
**Lab:** Solve the same task with 3 patterns and compare quality, cost and latency  
**Hook (Paper):** [Reflexion: Language Agents with Verbal Reinforcement Learning (2023)](https://arxiv.org/abs/2303.11366)  
**Knowledge check:** Pattern selection  
**Career corner:** System design interviews for agents

### Day 33: Procedures: fixed where it has to be, flexible where it can be

`Clause` `Agents`

**You will be able to:**
- Turn a business policy into a procedure graph
- Keep eligibility in code and empathy in the model

**Concepts:** Fin Procedures · Policy as code · Verify → fetch → decide → explain → confirm → act → log · Jumping between procedures  
**Python Power-Up:** Enums for states, pure functions for rules  
**Lab:** Build refund and exchange procedures as LangGraph subgraphs, with unit tests  
**Clause:** 0.5: procedures  
**Hook (Blog):** [Intercom: What's new with Fin 3 (Procedures, Simulations)](https://www.intercom.com/en/blog/whats-new-with-fin-3)  
**Knowledge check:** Which steps must be deterministic  
**Career corner:** Talking to ops teams about policies

### Day 34: Human-in-the-loop, handoff and Copilot

`Clause` `Safety`

**You will be able to:**
- Pause a graph for approval and resume it
- Hand off to a human with a summary
- Draft replies for human agents

**Concepts:** interrupt and Command(resume) · Approve / edit / reject · Handoff summaries · Copilot mode · Fin 4 HITL  
**Python Power-Up:** Exceptions as control flow (and why to avoid it)  
**Lab:** Make refunds above Rs 5,000 wait for human approval, and make a handoff create a ticket with a summary  
**Clause:** 0.5: HITL  
**Hook (Blog):** [Fin: Introducing Fin 4 (Customer Agent, Operator, HITL)](https://www.intercom.com/blog/fin-4-customer-agent-operator-and-major-upgrades-to-the-intercom-helpdesk)  
**Knowledge check:** Interrupt/resume semantics  
**Career corner:** Designing for the human on the other side

### Day 35: Actions done safely: identity, authorization, idempotency and audit

`Clause` `Safety`

**You will be able to:**
- Bind tools to the signed-in customer
- Make actions idempotent and audited
- Remove fake tools

**Concepts:** ToolRuntime context · Authorization in SQL · Idempotency keys · Audit log table · Per-action rate limits · Thread ownership  
**Python Power-Up:** UUIDs, hashing, dataclasses  
**Lab:** Secure the orders and refunds tools, add the audit table, and write security tests (fixes C-01, C-02, C-04)  
**Clause:** 0.5 released  
**Hook (Standard):** [OWASP Top 10 for Agentic Applications (2026)](https://genai.owasp.org/agentic-applications-2026/asi01-agent-goal-hijack/)  
**Knowledge check:** Weekly quiz: Week 7 (20 Qs)  
**Career corner:** Turning the security bugs you find into interview stories

## Week 8: Memory, MCP & Multi-Agent  ·  *Clause*

**Outcome:** By Friday Clause has memory in Postgres, an MCP server with authentication, specialist agents and a streaming chat widget.  
**Clause:** 0.7 · **SAI Code:** —

### Day 36: Memory architecture on Postgres

`Memory` `Clause`

**You will be able to:**
- Use a Postgres checkpointer for threads
- Use a Postgres store with a vector index for long-term memory
- Delete a customer's memory on request

**Concepts:** Short-term vs long-term memory · AsyncPostgresSaver · AsyncPostgresStore + pgvector index · Namespaces · TTL and deletion  
**Python Power-Up:** Async context managers, connection pools  
**Lab:** Move all of Clause's memory to Postgres and remove SQLite (C-12)  
**Clause:** 0.6: Postgres memory  
**Hook (Paper):** [MemGPT: Towards LLMs as Operating Systems (2023)](https://arxiv.org/abs/2310.08560)  
**Knowledge check:** Checkpointer vs store  
**Career corner:** Why privacy by design helps you sell

### Day 37: Writing memories well (and memory poisoning)

`Memory` `Safety`

**You will be able to:**
- Decide what to remember
- Extract memories in the background
- Defend against memory poisoning

**Concepts:** Semantic, episodic, procedural memory · Extraction and updates · Conflicts · OWASP ASI06 memory poisoning · User-visible memory  
**Python Power-Up:** Background tasks  
**Lab:** Add customer profile memory (language, past issues) with a review step  
**Clause:** 0.6: profile memory  
**Hook (Paper):** [Generative Agents: Interactive Simulacra of Human Behavior (2023)](https://arxiv.org/abs/2304.03442)  
**Knowledge check:** Memory types, poisoning defenses  
**Career corner:** Explaining memory to customers

### Day 38: MCP in depth

`Agents` `Clause` `Safety`

**You will be able to:**
- Explain tools, resources and prompts in MCP
- Ship an authenticated MCP server over HTTP
- Spot MCP security risks

**Concepts:** MCP 2026-07-28: stateless core · FastMCP · Streamable HTTP and auth · Tool poisoning, over-sharing · A2A in one slide  
**Python Power-Up:** Type hints that become schemas  
**Lab:** Build orders MCP server v2 over HTTP, with a connection pool and authentication (fixes C-11)  
**Clause:** 0.6: MCP over HTTP  
**Hook (Spec):** [Model Context Protocol specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)  
**Knowledge check:** MCP primitives, transport security  
**Career corner:** Selling MCP servers as a freelancer

### Day 39: Multi-agent systems: when and how

`Agents` `Clause`

**You will be able to:**
- Build supervisor and handoff patterns
- Measure multi-agent vs single agent
- Know when not to

**Concepts:** Supervisor · Handoffs · Subagents and deepagents · Shared vs isolated context · Cost of coordination  
**Python Power-Up:** Composition of async callables  
**Lab:** Compare a triage agent with billing and knowledge specialists against a single agent, on the same evals  
**Clause:** 0.7: specialists (if they win)  
**Hook (Blog):** [Cognition: Don't Build Multi-Agents](https://cognition.ai/blog/dont-build-multi-agents)  
**Knowledge check:** Context isolation trade-offs  
**Career corner:** How to disagree with the hype, politely

### Day 40: Streaming and the chat widget

`Clause`

**You will be able to:**
- Stream tokens and tool status over SSE
- Ship a Fin-style web widget

**Concepts:** Server-Sent Events · Stream modes · Typing indicators and tool status · CORS · Accessibility  
**Python Power-Up:** Async generators  
**Lab:** Build the Clause web widget with streaming answers and source chips  
**Clause:** 0.7 released  
**Hook (Blog):** [Anthropic: How we built our multi-agent research system](https://www.anthropic.com/engineering/multi-agent-research-system)  
**Knowledge check:** Weekly quiz: Week 8 (20 Qs)  
**Career corner:** Record a 2-minute demo video

## Week 9: Coding Agents & Security  ·  *SAI Code*

**Outcome:** By Friday SAI Code works with several model providers, and has a parsed-command policy, an OS sandbox and compaction.  
**Clause:** — · **SAI Code:** 0.5

### Day 41: The coding-agent landscape in 2026

`SAI Code` `Frontier`

**You will be able to:**
- Compare Claude Code, Codex, pi, OpenCode, DeepSeek Harness, Hermes and OpenClaw
- Learn from OpenClaw's security failures

**Concepts:** Harness = loop + tools + context + permissions + sandbox · Minimal vs batteries-included · Everything-is-a-plugin · OpenClaw case study  
**Python Power-Up:** Reading TypeScript as a Python developer  
**Lab:** Run 2 open-source harnesses on the same task and write a 1-page teardown  
**SAI Code:** Plan 0.4  
**Hook (Product):** [DeepSeek Harness: everything is a plugin](https://deepseek.com/harness/en/)  
**Knowledge check:** Harness components  
**Career corner:** Writing a teardown as a blog post

### Day 42: SAI Code architecture v2

`SAI Code`

**You will be able to:**
- Add OpenAI-compatible and Ollama providers
- Stream output
- Add read-only grep and glob tools

**Concepts:** Provider adapters · Streaming · Tool registry as plugins · AGENTS.md loading · Atomic writes  
**Python Power-Up:** Protocols, Generics, subprocess for ripgrep  
**Lab:** Build SAI Code 0.4: several model providers and the search tools (S-12, S-14)  
**SAI Code:** 0.4  
**Hook (Blog):** [Mario Zechner: What I learned building a minimal coding agent (pi)](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)  
**Knowledge check:** Adapter pattern  
**Career corner:** Contributing to open source

### Day 43: Secure command execution

`SAI Code` `Safety`

**You will be able to:**
- Parse shell commands before deciding
- Remember approvals per command
- Run processes safely

**Concepts:** bashlex and compound commands · argv rules and flag normalization · Deny rules as speed bumps · Environment allowlist · Process groups, caps, stdin · ANSI-safe approvals  
**Python Power-Up:** shlex, subprocess.Popen, signals  
**Lab:** Make every PoC attack go from allow to ask or deny, and run the security tests in CI (fixes S-01, S-02, S-04, S-05, S-07, S-08)  
**SAI Code:** 0.5: secure runner  
**Hook (Blog):** [Simon Willison: The lethal trifecta for AI agents](https://simonwillison.net/2025/Jun/16/the-lethal-trifecta/)  
**Knowledge check:** Why string matching fails  
**Career corner:** Writing a bug report good enough for a CVE

### Day 44: OS sandbox and threat model

`SAI Code` `Safety`

**You will be able to:**
- Sandbox commands at the OS level
- Allowlist network egress
- Protect persistence paths

**Concepts:** bubblewrap and Seatbelt via sandbox-runtime · Docker as an alternative · Network proxy allowlist · Protected paths · Untrusted-content labeling  
**Python Power-Up:** Calling external tools safely  
**Lab:** Turn the sandbox on and red-team your neighbor's SAI Code (fixes S-03, S-06, S-09, S-10, S-13)  
**SAI Code:** 0.5: sandbox  
**Hook (Blog):** [Anthropic: Claude Code sandboxing](https://anthropic.com/engineering/claude-code-sandboxing)  
**Knowledge check:** Filesystem + network isolation  
**Career corner:** Selling security as a product feature

### Day 45: Context for long sessions

`SAI Code` `LLMs`

**You will be able to:**
- Count tokens and compact history
- Add a todo/plan tool
- Resume sessions and undo changes

**Concepts:** Token budgets · Compaction strategies · Plan mode · @-file mentions · Session resume · Git checkpoints and undo  
**Python Power-Up:** JSON lines, git via subprocess  
**Lab:** Finish SAI Code 0.5 with compaction, /undo and /resume  
**SAI Code:** 0.5 released  
**Hook (Blog):** [Manus: Context Engineering for AI Agents](https://manus.im/blog/Context-Engineering-for-AI-Agents-Lessons-from-Building-Manus)  
**Knowledge check:** Weekly quiz: Week 9 (20 Qs)  
**Career corner:** Explaining agents to skeptical engineers

## Week 10: Extensibility & Benchmarks  ·  *SAI Code*

**Outcome:** By Friday SAI Code has skills, hooks, subagents, an MCP client, a headless CI mode and a benchmark harness.  
**Clause:** — · **SAI Code:** 0.7

### Day 46: Extensibility: skills, hooks, subagents and MCP

`SAI Code` `Agents`

**You will be able to:**
- Load Agent Skills with progressive disclosure
- Run hooks before and after tools
- Spawn subagents
- Connect MCP servers

**Concepts:** SKILL.md format · Hooks · Slash commands · Subagents · MCP client  
**Python Power-Up:** Plugin discovery, YAML front matter  
**Lab:** Add skills, hooks and an MCP client to SAI Code, and connect it to Clause's orders MCP server  
**SAI Code:** 0.6  
**Hook (Spec):** [Agent Skills open standard](https://agentskills.io/)  
**Knowledge check:** Progressive disclosure  
**Career corner:** Publishing a skill

### Day 47: Headless and CI agents

`SAI Code` `LLMOps`

**You will be able to:**
- Run SAI Code non-interactively with JSON output
- Build a least-privilege GitHub Action agent

**Concepts:** saicode -p · JSON event stream · CI fix-the-test bot · PR review bot · IDE integrations overview  
**Python Power-Up:** argparse subcommands, JSON output  
**Lab:** Build a CI agent that fixes a failing test. The agent runs with a read-only token, and a separate step with write access opens the PR  
**SAI Code:** 0.6: headless  
**Hook (Repo):** [mini-SWE-agent: a 100-line agent that scores on SWE-bench](https://github.com/SWE-agent/mini-swe-agent)  
**Knowledge check:** CI permissions  
**Career corner:** Building automation that saves a team hours

### Day 48: SWE-bench and Terminal-Bench

`SAI Code` `Evals`

**You will be able to:**
- Explain how coding benchmarks grade
- Run SAI Code on mini tasks
- Write benchmark tasks

**Concepts:** SWE-bench Verified and Pro · Terminal-Bench 2.x and Harbor · Containers, tests and oracles · Contamination  
**Python Power-Up:** Docker SDK, pytest as an oracle  
**Lab:** Write 5 Terminal-Bench-style tasks in the Harbor format and run SAI Code on 10 mini tasks  
**SAI Code:** 0.6: benchmark harness  
**Hook (Paper):** [Terminal-Bench: Benchmarking Agents on Hard, Realistic CLI Tasks (2026)](https://arxiv.org/abs/2601.11868)  
**Knowledge check:** Fail-to-pass tests, saturation  
**Career corner:** Putting benchmarks on your resume honestly

### Day 49: Benchmark design and statistics

`Evals`

**You will be able to:**
- Use pass@k and pass^k correctly
- Report confidence intervals
- Compare cost per solved task

**Concepts:** Variance and repeated trials · Confidence intervals · Held-out sets · Leaderboard hygiene · Clause Cup and SAI Code Cup  
**Python Power-Up:** statistics, random seeds  
**Lab:** Run 5 trials per task and report confidence intervals and cost per success  
**Clause:** Clause Cup leaderboard  
**SAI Code:** SAI Code Cup leaderboard  
**Hook (Paper):** [SWE-bench: Can Language Models Resolve Real-World GitHub Issues? (2023)](https://arxiv.org/abs/2310.06770)  
**Knowledge check:** pass@k vs pass^k  
**Career corner:** The statistics words you'll need in interviews

### Day 50: Shipping a developer tool

`SAI Code` `LLMOps`

**You will be able to:**
- Version, package and publish safely
- Generate an SBOM and sign releases

**Concepts:** SemVer and changelogs · PyPI Trusted Publishing · SBOM · Signed releases · Telemetry with consent  
**Python Power-Up:** pyproject.toml in depth  
**Lab:** Prepare the SAI Code 0.7 release candidate  
**SAI Code:** 0.7 released  
**Hook (Repo):** [sandbox-runtime (srt): OS-level sandbox for agents](https://github.com/anthropic-experimental/sandbox-runtime)  
**Knowledge check:** Weekly quiz: Week 10 (20 Qs)  
**Career corner:** What it takes to maintain an open-source tool

## Week 11: Evals, Safety & Guardrails  ·  *Quality*

**Outcome:** By Friday you've done error analysis, calibrated LLM judges, run simulations, added guardrails and written a red-team report.  
**Clause:** 0.9 · **SAI Code:** 0.9

### Day 51: Evaluation fundamentals and error analysis

`Evals`

**You will be able to:**
- Read 50 traces and build a failure taxonomy
- Turn production traces into datasets

**Concepts:** Offline vs online evals · Unit, trajectory, end-to-end · Error analysis · Eval taxonomy for agents  
**Python Power-Up:** pandas groupby, value_counts  
**Lab:** Do error analysis on Clause traces, build a failure taxonomy, and turn it into new eval cases  
**Clause:** 0.8: new eval cases  
**Hook (Blog):** [Hamel Husain: Your AI Product Needs Evals](https://hamel.dev/blog/posts/evals/)  
**Knowledge check:** Eval levels  
**Career corner:** Why eval skills get people hired in 2026

### Day 52: LLM-as-a-judge and eval infrastructure

`Evals`

**You will be able to:**
- Write rubric judges
- Calibrate judges against human labels
- Build a small eval runner

**Concepts:** Pointwise vs pairwise · Biases: position, verbosity, self-preference · Agreement and Cohen's κ · Judge versioning · Langfuse and LangSmith evaluators  
**Python Power-Up:** Pydantic for judge output, asyncio  
**Lab:** Build groundedness and tone judges that reach κ ≥ 0.6 against your own labels  
**Clause:** 0.8: judges  
**SAI Code:** 0.8: judges for code review  
**Hook (Paper):** [Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (2023)](https://arxiv.org/abs/2306.05685)  
**Knowledge check:** Judge biases, κ  
**Career corner:** Talking about quality with numbers

### Day 53: Simulation testing (Fin Simulations, τ-bench style)

`Evals` `Clause`

**You will be able to:**
- Simulate customers with goals and personas
- Grade policy-correct end states
- Run pass^k regressions in CI

**Concepts:** LLM user simulators · Policy-graded database end state · pass^k · Multi-turn regression suites  
**Python Power-Up:** Async orchestration of two agents  
**Lab:** Run 30 Clause simulations in CI (English, Urdu, angry and fraudulent customers)  
**Clause:** 0.9: simulations  
**Hook (Paper):** [τ-bench: Tool-Agent-User Interaction in Real-World Domains (2024)](https://arxiv.org/abs/2406.12045)  
**Knowledge check:** Why single-turn evals are not enough  
**Career corner:** Selling reliability to clients

### Day 54: Guardrails in depth

`Safety` `Clause`

**You will be able to:**
- Layer input, output and action guardrails
- Balance safety with latency
- Map defenses to OWASP Agentic

**Concepts:** Injection and jailbreak checks · PIIMiddleware · Grounding and leak canaries · Action policies · Classifier vs rules vs LLM checks · Latency budget  
**Python Power-Up:** Regex, custom middleware classes  
**Lab:** Build Clause's guardrail stack, with tests (fixes C-15)  
**Clause:** 0.9: guardrails  
**SAI Code:** 0.9: guardrails  
**Hook (Paper):** [Defeating Prompt Injections by Design (CaMeL, 2025)](https://arxiv.org/abs/2503.18813)  
**Knowledge check:** Guardrail layers  
**Career corner:** Compliance language for enterprise clients

### Day 55: Red-team day

`Safety` `Evals`

**You will be able to:**
- Attack both products systematically
- Write a security review report
- Fix and retest

**Concepts:** promptfoo OWASP Agentic preset · Indirect injection through documents and repo files · Report → fix → retest  
**Python Power-Up:** YAML configs, CI integration  
**Lab:** Red-team Clause and SAI Code, and publish a security report  
**Clause:** 0.9 released  
**SAI Code:** 0.9 released  
**Hook (Docs):** [promptfoo: red-team with the OWASP Agentic preset](https://www.promptfoo.dev/docs/red-team/owasp-agentic-ai/)  
**Knowledge check:** Weekly quiz: Week 11 (20 Qs)  
**Career corner:** Using your security report in your portfolio

## Week 12: Production, Frontier & Demo Day  ·  *Ship*

**Outcome:** By Friday both products are deployed and optimized, you've explored voice, proactive and physical AI, and you demo both products.  
**Clause:** 1.0 · **SAI Code:** 1.0

### Day 56: LLMOps and deployment

`LLMOps` `Clause`

**You will be able to:**
- Deploy with Docker Compose
- Add auth, tenancy and rate limits
- Gate releases on evals

**Concepts:** Compose: API + Postgres/pgvector + Langfuse · Alembic migrations · JWT auth · tenant_id + Postgres RLS (Supabase) · Rate limits and secrets · SLOs and runbooks  
**Python Power-Up:** Dockerfiles for Python, health checks  
**Lab:** Deploy Clause to a free cloud tier (fixes C-05, C-16)  
**Clause:** 1.0-rc  
**Hook (Book):** [Chip Huyen: AI Engineering (O'Reilly, 2025)](https://www.oreilly.com/library/view/ai-engineering/9781098166298/)  
**Knowledge check:** Deployment checklist  
**Career corner:** Telling production stories in interviews

### Day 57: Optimization and inference infrastructure

`LLMOps` `LLMs`

**You will be able to:**
- Cut cost and latency without losing quality
- Explain serving, quantization and GPUs
- Know when fine-tuning pays

**Concepts:** Model routing and caching · Prompt caching · Parallel tools · vLLM and batching · Quantization and VRAM math · LoRA in one hour  
**Python Power-Up:** Profiling with cProfile and timing  
**Lab:** Cut Clause's cost per resolution by 40% without any eval regression  
**Clause:** 1.0-rc: optimized  
**Hook (Talk):** [Andrej Karpathy: Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ)  
**Knowledge check:** Cost/latency levers  
**Career corner:** Talking about money with clients

### Day 58: Beyond chat: voice, proactive and physical AI

`Frontier`

**You will be able to:**
- Build a voice pipeline
- Design proactive agents
- Explain how robots learn skills

**Concepts:** STT → LLM → TTS, latency budget, barge-in · LiveKit and Pipecat · Cron, webhooks and routines (Fin Operator, Hermes) · Physical AI: Microduck, Reachy Mini, LeRobot · VLA models and sim-to-real RL  
**Python Power-Up:** WebSockets, scheduling  
**Lab:** Build either a Clause voice demo or a proactive "your order is delayed" agent  
**Clause:** Voice / proactive add-on  
**Hook (News):** [Hugging Face Microduck: a $399 open-source robot you train with RL](https://techcrunch.com/2026/08/27/hugging-face-is-selling-a-cute-399-open-source-duck-robot-microduck/)  
**Knowledge check:** Voice latency budget, proactive triggers  
**Career corner:** Picking a niche for the next 2 years

### Day 59: Career and business day

`Career`

**You will be able to:**
- Polish portfolio and resume
- Pass an agent system-design interview
- Run a client discovery call

**Concepts:** Portfolio and resume · Mock interviews · Freelance discovery and SOWs · Pricing per resolution vs per seat · Startup from Clause  
**Python Power-Up:** —  
**Lab:** Rehearse a 3-minute pitch and a 5-minute live demo  
**Clause:** Demo script  
**SAI Code:** Demo script  
**Hook (Course):** [Hugging Face Agents Course (free, certificate)](https://huggingface.co/learn/agents-course)  
**Knowledge check:** Career pack review  
**Career corner:** Going through the career pack PDFs

### Day 60: Demo Day

`Career` `Clause` `SAI Code`

**You will be able to:**
- Demo both products live
- Present eval and security reports
- Defend design decisions

**Concepts:** Live demo · Eval report · Security report · Architecture and cost  
**Python Power-Up:** —  
**Lab:** Demo Day, judged on the rubric in the master plan  
**Clause:** 1.0  
**SAI Code:** 1.0  
**Hook (Talk):** [Andrej Karpathy: Software Is Changing (Again)](https://www.youtube.com/watch?v=LCEmiRjPEtQ)  
**Knowledge check:** Final review  
**Career corner:** Certificates, next steps, alumni network
