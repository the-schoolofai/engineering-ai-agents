# Master Plan: Engineering AI Agents (12 weeks)

**AI › Engineering AI Agents › Track 1: Clause (like Fin) · Track 2: SAI Code (like Claude Code)**

> Students start with no programming at all and finish by shipping two production-grade AI agents: a customer support agent and a terminal coding agent. They leave with real evals, a security report, and the skills to get hired, win clients or start a company.

---

## 1. Assumptions

The plan is built on these assumptions. If any of them are different for your class, the plan can adapt.

| Item | What we assume | If it's different |
|---|---|---|
| Length | 12 weeks × 5 sessions = **60 sessions of 3 hours** (the NAVTTC pattern) | With 2 sessions a week, run [04-day-by-day.md](04-day-by-day.md) as 30 double sessions |
| Students | No background in AI, Python, generative AI or agents | Advanced students can skip Weeks 2–3 and do the stretch labs |
| Laptops | At least 8 GB of RAM, 16 GB recommended. Windows students use **WSL2**. | Students with weak laptops can use GitHub Codespaces and Supabase in the cloud |
| Budget | **About $0 per student** (free tiers and local models) | Paid keys make the evals run faster |
| Language | Materials in English, explained in class in Urdu and English | There's an Urdu glossary in the career pack |
| Current cohort | Demo on 11–12 December 2026 | The quick-win list is in 01-repo-review.md §1 |

---

## 2. What graduates can do

1. **Write production Python** that's typed, tested, async and packaged, with CI.
2. **Build agents three ways:** a raw loop with no framework, LangChain `create_agent` with middleware, and LangGraph graphs with human approval.
3. **Run RAG on Postgres:** pgvector, full-text search, hybrid search with RRF, and retrieval evals.
4. **Engineer memory and context:** the Postgres checkpointer and store, compaction, and prompt caching.
5. **Secure agents:** identity binding, permissions, OS sandboxing, guardrails and red-teaming, all mapped to the OWASP Agentic Top 10.
6. **Evaluate like an AI lab does:** golden sets, calibrated LLM judges, simulations in the style of τ-bench, coding benchmarks in the style of SWE-bench and Terminal-Bench, and pass^k with confidence intervals.
7. **Run things in production:** tracing with Langfuse, cost control, Docker deploys, and CI/CD that's gated by evals.
8. **Explain all of this** to clients and interviewers in plain language.

**Jobs this prepares you for** (junior to mid level): AI Engineer, Agent Engineer, Applied AI Engineer, LLM Engineer, Forward Deployed Engineer, AI Solutions Engineer and AI Product Engineer.

---

## 3. Teaching principles

1. **One product thread.** Every concept ends up in Clause or SAI Code in the same week. There's no theory that doesn't get used.
2. **Build, break, measure, secure.** Every week ends with an attack ("Break-it Friday") and a measurement.
3. **Evals from Week 3, security from Week 4.** They aren't added on at the end.
4. **Python every day.** A 15-minute *Python Power-Up* is tied to that day's agent code, for example decorators on the `@tool` day and async generators on the streaming day.
5. **Real bugs are lesson material.** Students learn about, reproduce and fix the findings in 01-repo-review.md.
6. **Explain it to a client.** For every concept, students check that they can explain it in one sentence to a shop owner.
7. **Be honest about limits.** We say "about 90% of the capability checklist", never "we built Fin".
8. **Interactive first.** Every session has an `.html` page with simulations, games and Python in the browser, so nobody falls asleep in front of slides.

---

## 4. The 12-week map

```mermaid
gantt
    title Engineering AI Agents: 12 weeks
    dateFormat  X
    axisFormat  W%s
    section Foundations
    Hello AI + Python 1-3            :a1, 0, 1
    Python for engineers             :a2, 1, 2
    Async, SQL, first LLM calls      :a3, 2, 3
    section Agent core
    Agents from first principles     :b1, 3, 4
    section Clause (Fin-style)
    LangChain v1, middleware, evals  :c1, 4, 5
    RAG on Postgres + pgvector       :c2, 5, 6
    LangGraph, procedures, HITL      :c3, 6, 7
    Memory, MCP, multi-agent, widget :c4, 7, 8
    section SAI Code (Claude Code-style)
    Coding agents + security         :d1, 8, 9
    Extensibility + benchmarks       :d2, 9, 10
    section Quality and ship
    Evals, guardrails, red team      :e1, 10, 11
    Production, frontier, Demo Day   :e2, 11, 12
```

| Week | Theme | Clause | SAI Code | Friday deliverable |
|---:|---|---|---|---|
| 1 | Hello, AI (AI map, Python 1–3, Git, transformers) | demo | demo | Repo, first PR and the Week 1 quiz |
| 2 | Python for engineers (errors, OOP, Pydantic, FastAPI, tests) | Ticket API v0 | — | A tested API with green CI |
| 3 | Async, SQL, first LLM calls, first eval | Shop DB + classifier | — | An eval report (2 models × 2 prompts) |
| 4 | Agents from first principles | — | mini-agent from scratch, then a review of 0.3 | A secure mini-agent and 3 security PRs |
| 5 | LangChain v1, middleware, Langfuse, CI evals | **0.2** | — | Clause with tracing, and an eval gate in CI |
| 6 | RAG on Postgres: pgvector, hybrid search, context engineering | **0.4** | — | Qdrant removed, and a retrieval dashboard |
| 7 | LangGraph, patterns, procedures, HITL, safe actions | **0.5** | — | A refund procedure with approval and an audit log |
| 8 | Memory, MCP, multi-agent, streaming widget | **0.7** | — | Clause running in the browser |
| 9 | Coding agents, secure execution, sandbox, compaction | — | **0.5** | The PoC fixed and the sandbox on |
| 10 | Skills, hooks, subagents, MCP, CI agent, benchmarks | — | **0.7** | A benchmark report with confidence intervals |
| 11 | Error analysis, judges, simulations, guardrails, red team | **0.9** | **0.9** | A security review report |
| 12 | LLMOps, optimization, voice, proactive and physical AI, careers | **1.0** | **1.0** | **Demo Day** |

The full detail for all 60 sessions is in [04-day-by-day.md](04-day-by-day.md) and in the interactive [roadmap.html](roadmap.html).

---

## 5. Weekly rhythm

| Day | Mode | What happens |
|---|---|---|
| Mon | **Learn** | A new concept, the interactive page, and a small lab |
| Tue | **Deepen** | A second concept and a harder lab |
| Wed | **Build** | Product day: the concept goes into Clause or SAI Code |
| Thu | **Harden** | Tests, evals and security for what was built |
| Fri | **Ship + Break** | A release, the weekly quiz, *Break-it Friday* (teams attack each other's agents), and a retro |

### Daily session template (3 hours)

| Min | Block | Notes |
|---:|---|---|
| 0–15 | **Hook** | A paper, video, news story or live demo, and one question on the board |
| 15–75 | **Concept** | The lecture, using the session's interactive `.html` page (simulators, quizzes, Python in the browser) |
| 75–90 | **Python Power-Up** | One Python idea that today's agent code uses |
| 90–165 | **Lab** | Pair programming while the instructor and TAs walk around. Fast students get stretch goals. |
| 165–180 | **Knowledge check + career corner** | The compulsory quiz (retakes allowed) and one career tip |

---

## 6. The Python ladder

With students who start from zero, Python is the biggest risk, so it never stops. Students reach each level by the session shown.

| Level | Can do | Reached by | Used in |
|---|---|---|---|
| **L0 Starter** | Variables, types, if, loops, lists, dicts | Day 3 | Rule-based bot |
| **L1 Builder** | Functions, modules, files, JSON, Git | Day 5 | Ticket store |
| **L2 Engineer** | Exceptions, logging, classes, dataclasses, type hints, Pydantic | Day 8 | Domain models |
| **L3 Service** | HTTP, FastAPI, pytest, uv, ruff, CI | Day 10 | Ticket API |
| **L4 Async** | async/await, gather, semaphores, generators, context managers, SQL | Day 12 | Agents and DB |
| **L5 Framework** | Decorators, Protocols, Generics, async generators, middleware classes | Day 23 | LangChain and SAI Code |
| **L6 Production** | subprocess safety, packaging, profiling, Docker, migrations | Day 57 | Shipping |

**Help for students who struggle:** a buddy system (one strong student paired with one new student), a 30-minute *catch-up lab* every Friday, recorded sessions, and the Python playground on every HTML page, so students can practice without installing anything.

---

## 7. Coverage map: where each requested topic is taught

| Topic | Days |
|---|---|
| AI concepts (ML, DL, CV, NLP, transformers) | 1, 4, 5 |
| Python (all levels) | 2–15, plus the daily Power-Ups |
| Agentic systems | 1, 16, 18 |
| LLMs for builders | 13, 14, 29, 57 |
| RAG | 26–30 |
| Tool use and function calling | 17, 35, 38 |
| Frameworks and orchestration (LangChain, LangGraph, deepagents) | 21–25, 31, 39 |
| Agent design patterns and scaffolds | 16, 32, 33 |
| Agent memory architecture (Postgres short- and long-term) | 36, 37 |
| Context engineering | 29, 45 |
| Multi-agent systems | 39, 46 |
| Optimization | 57 |
| Terminal-Bench | 48, 49 |
| What data agents need; data selection and quality | 27, 30, 51 |
| Evaluation fundamentals and benchmark design | 15, 25, 49, 51 |
| LLM-as-a-judge and eval infrastructure (our own LangSmith-style runner) | 52, 53 |
| SWE-bench | 48 |
| Agent safety and guardrails | 19, 35, 43, 44, 54, 55 |
| Coding agents (Claude Code, Codex, pi, OpenCode, OpenClaw, DeepSeek Harness, Hermes) | 41–50 |
| Proactive agents | 58 |
| Voice AI | 58 |
| Physical AI (Microduck, Reachy Mini, LeRobot) | 58 |
| Hardware and inference infrastructure (GPUs, VRAM, quantization, vLLM) | 14, 57 |
| LLMOps | 24, 50, 56, 57 |
| Jobs, clients, startups | The daily career corner, Day 59, and the career pack |

---

## 8. Stack and cost plan (about $0 per student)

| What we need | Free default | Alternative | Notes |
|---|---|---|---|
| Python | 3.13 via **uv** | — | Same as the Clause repo |
| Chat model | **Gemini API free tier** (Clause already uses `gemini-3.5-flash-lite`) | Ollama `qwen3.5:4b` locally, or free models on OpenRouter | Free tiers have rate limits, so the evals use a semaphore and caching |
| Embeddings | Ollama `nomic-embed-text` (768 dimensions, runs locally) | Gemini embeddings | Must match the `vector(dim)` column |
| Database | **Postgres + pgvector** in Docker | **Supabase** free tier (Postgres, pgvector, Auth, RLS) | Neon's free tier also works |
| Tracing and evals | **Langfuse** (self-hosted with Docker, or Cloud Hobby) | LangSmith free tier | Langfuse is MIT-licensed and can be fully self-hosted |
| Agent frameworks | `langchain`, `langgraph`, `deepagents` (pinned in `uv.lock`) | — | Check the versions every week, because they change fast |
| Coding agent sandbox | `sandbox-runtime` (srt): bubblewrap on Linux and WSL2, Seatbelt on macOS | Docker | On native Windows, use Docker |
| Hosting | Free or student tiers on Render, Fly.io or Railway | Hugging Face Spaces (for a demo UI) | Check the current free-tier terms before class |
| CI | GitHub Actions | — | Free for public repos |

---

## 9. Assessment

| Component | Weight | Rule |
|---|---:|---|
| Knowledge checks (daily and weekly) | 10% | **Compulsory.** Retakes are allowed and the best score counts. A score of 70% or more unlocks the next milestone. |
| Labs (GitHub PRs with green CI) | 30% | Late labs are accepted for 50% of the marks, up until the Friday catch-up |
| Milestones (W4 mini-agent, W8 Clause 0.7, W10 SAI Code 0.7) | 20% | Graded on whether it works, and is tested, evaluated, secure and documented |
| Demo Day | 40% | See the rubric below |

### Demo Day rubric (100 points)

| Criterion | Points | What "excellent" looks like |
|---|---:|---|
| **Live demo works** | 20 | Both products work live, including one failure that's handled gracefully |
| **Evals** | 20 | A golden set plus simulations or benchmark tasks, pass^k with confidence intervals, and cost per success |
| **Security** | 20 | A threat model, a red-team report, fixed findings, and an honest list of the risks that remain |
| **Architecture** | 15 | A clear diagram, and trade-offs with reasons (why Postgres, why a graph, why a sandbox) |
| **Code quality** | 10 | Typed, tested, green CI, an AGENTS.md, and a README that a stranger can follow |
| **Business framing** | 10 | Who pays, the metric they care about, and the cost per resolution or per task |
| **Communication** | 5 | A 3-minute pitch in plain language, and good answers to questions |

---

## 10. Keeping students engaged

Students who start from zero give up when they feel lost or bored. These are the things that keep them going:

- **Agent Engineer levels**, shown as badges on their GitHub profiles: *Prompt Apprentice → Tool Smith → RAG Ranger → Graph Architect → Sandbox Warden → Eval Scientist → Agent Engineer*.
- **The Clause Cup and the SAI Code Cup:** class leaderboards on a hidden eval set, updated every Friday. Clause is scored as `resolution rate − λ × cost`, and SAI Code as `task pass rate − λ × cost`. An agent that's good and cheap beats one that's good and expensive.
- **Break-it Friday:** teams red-team each other's agents. You get points for every finding with a working PoC, and points for fixing your own.
- **Paper or video of the day:** 5 minutes, one idea and one question, linked in every session.
- **Build in public:** every student posts once a week ("Day 12 of 60: I built…"), so they have a public portfolio before they graduate.
- **Guest slots** (Weeks 6, 9 and 12): an alumnus, a freelancer and a founder, 20 minutes each.
- **Interactive pages:** every session's `.html` page has simulators, games and Python in the browser.

---

## 11. Risks and how we handle them

| Risk | What we do about it |
|---|---|
| The Python gap gets wider by Week 4 | Daily Power-Ups, buddy pairs, Friday catch-up labs, and a stricter L3 check on Day 10 |
| Free-tier rate limits during evals | A local Ollama fallback, cached responses, small eval subsets in class, and full runs overnight in CI |
| Libraries change every week (LangChain moves fast) | Pin versions with `uv.lock`, have one "upgrade day" a month, and teach the concepts before the APIs |
| Weak laptops | Codespaces, Supabase and hosted Langfuse. Docker is optional until Week 12. |
| Students copy AI-generated code they don't understand | "Explain your PR" in every review, knowledge checks that test understanding, and SAI Code used *on* their own code from Week 10 |
| Someone misuses the security labs | Attacks only against class systems, written rules of engagement, and no real third-party targets |

---

## 12. File conventions for every session

Every session folder looks like this:

```
sessions/day-NN-<slug>/
├── lecture.md          # student notes (read before and after class)
├── lecture.html        # interactive page used in class (works offline except the Python runtime)
├── lab.md              # step-by-step lab with stretch goals
├── lab/                # starter code and solutions
├── knowledge-check.md  # questions + answer key (compulsory)
└── day-NN-summary.pdf  # short summary: key ideas, key terms, homework
```

### Instructor checklist (before each session)

- [ ] Run the lab from a clean clone (`uv sync` must pass)
- [ ] Check that the free-tier model names still work
- [ ] Re-check any "latest" fact in the lecture, because products ship every week
- [ ] Prepare the hook and one discussion question
- [ ] Have a backup plan if the internet fails (a local model, the offline HTML)
