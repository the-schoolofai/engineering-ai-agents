# Job-Ready Questions: AI and Agent Engineer Interviews

These are real interview questions for junior to mid-level AI engineer, agent engineer and applied AI roles, each with an example of what a **strong answer** sounds like. Practice out loud with a partner: one of you asks, the other answers in under 2 minutes, then you swap. The best answers use **your own Clause and SAI Code work** as evidence.

> **How interviews for these roles usually go:** a recruiter screen, a Python coding round, a round on LLM and agent knowledge, a **system design** round ("design a support agent"), a take-home task or a live build, and a behavioral round. Every question below fits into one of these.

---

## 1. Python (warm-ups for the coding round)

**1. What's the difference between a list and a tuple? When would you use each?**

You can change a list after you create it, but you can't change a tuple. I use tuples for fixed records, and as dictionary keys, and lists for collections that grow. Because a tuple can't change, it's also safer to pass around between different parts of a program.

**2. Explain `async` and `await`. Why do agents need them?**

An `async` function can pause at an `await` while it waits for I/O, and the event loop runs other work in the meantime. Agents spend most of their time waiting for model APIs, databases and tools. So async lets one server handle many conversations at once, and lets an agent call independent tools in parallel with `asyncio.gather`. The one rule is never to call blocking code inside an async function.

**3. What does a decorator do? Give an example from agents.**

A decorator wraps a function to add behavior to it. LangChain's `@tool` turns a typed Python function and its docstring into a tool schema the model can call, and FastAPI's `@app.post` registers a route.

**4. Why use Pydantic in an AI application?**

To validate data at every boundary: API requests, tool arguments, and the model's structured output. `extra="forbid"` catches typos, and constraints like length, regex and ranges stop bad data early. It's the cheapest guardrail you have.

**5. How do you keep secrets out of your code?**

Environment variables, or a `.env` file loaded with pydantic-settings, with `.env` listed in `.gitignore`. In production, a secret manager. And never log them. If a secret does leak, rotate it straight away, because deleting the commit isn't enough.

**6. Write a function that retries an async call with exponential backoff.** *(Practice this one live.)* Your answer should show a limit on attempts, a delay that doubles each time, some random jitter, retries only for temporary errors (timeouts, 429 and 5xx), and re-raising the last error at the end.

---

## 2. LLM fundamentals

**7. Explain how an LLM generates text.**

It predicts a probability distribution over the next token, picks one (how it picks depends on the temperature), adds it to the text, and repeats. It has no built-in access to live facts, and it doesn't remember anything between calls except what you send in the context window.

**8. What's a token, and why should an engineer care?**

A token is a chunk of text, roughly ¾ of an English word on average. Scripts like Urdu often need more tokens per word. Tokens drive **cost, latency and context limits**, so the size of the prompt, the retrieved text and the conversation are all engineering decisions.

**9. What does temperature do? What would you set it to for a support agent?**

A high temperature flattens the token distribution, and a low one sharpens it. For factual support answers I'd go low, or use the provider's recommended default. Some current models are tuned to work best at their default temperature, so I'd measure with evals rather than guess.

**10. What's hallucination, and how do you reduce it?**

It's output that sounds fluent and confident but is false. You reduce it by grounding answers in retrieved sources (RAG), giving the agent tools for live facts, giving it a clear "I don't know" path, checking groundedness with evals or a judge, and showing citations.

**11. How do you choose between open-weight and closed models?**

Closed models are often the strongest and the easiest to start with. Open-weight models (DeepSeek, Qwen, GLM, Gemma and others) give you control, privacy, on-prem deployment and lower cost at scale, but you have to run them yourself. I'd choose by running an eval on *my* task, then comparing quality, cost per success, latency, data-residency needs and how much work each one is to operate.

**12. What's structured output, and why does it matter?**

It means asking the model to return JSON that matches a schema, and the provider often enforces the schema for you. It turns free text into data your code can trust and validate. It's how classification, extraction and tool calling become reliable.

---

## 3. RAG and data

**13. Walk me through a RAG pipeline.**

First comes ingestion: parse, clean and chunk the documents, add metadata, then embed and index them. At query time, you rewrite the query if needed, retrieve (often with hybrid keyword and vector search), filter by access rights, rerank, and put the best chunks into the context. Then the model answers with citations. And you evaluate the retrieval and the answers separately.

**14. Why use hybrid search instead of only vectors?**

Vectors catch meaning, so "send it back" matches "refund". Keyword search catches exact terms like prices, order IDs and "7-day". Combining the two with Reciprocal Rank Fusion (RRF) usually beats either one alone. In Clause, it's a single SQL query over pgvector and `tsvector`.

**15. How do you stop a RAG system from leaking internal documents?**

Enforce access **in the retrieval query** (an `audience` or tenant filter in SQL), not in the prompt. Tag chunks during ingestion using structured sources, add leak canaries to the evals, and check the outputs. A prompt that says "don't share internal info" is a last layer, not the actual control.

**16. How do you evaluate retrieval?**

With a labelled set of questions and the documents each one should find. I measure hit@k, MRR or nDCG for retrieval, and then groundedness and answer correctness separately. That way I know whether to fix the retriever or the generator.

**17. Why did we move Clause from Qdrant to Postgres with pgvector?**

So there's one database for vectors, full-text search, app data, checkpoints and memory. That gives us transactions across all of them, row-level security for tenants, one backup process, managed free tiers (Supabase, Neon), and no single-process lock. The trade-off is that at very large scale, a dedicated vector engine might do better.

---

## 4. Agents and tools

**18. What's the difference between a workflow and an agent?**

A workflow runs steps that a developer defined in advance. In an agent, the model chooses its own next step in a loop. I'd pick the simplest design that works, and production systems often mix the two: fixed steps where things have to be predictable, and agent decisions where it's safe to be flexible, like Fin's Procedures.

**19. How does tool calling work?**

You describe each tool with a name, a description and JSON-schema parameters. Instead of text, the model returns a structured call. The harness validates and runs it, then sends the result back as a tool message, and the loop continues until the model gives its answer.

**20. What makes a good tool for an agent?**

A clear name, a precise description of when to use it, typed parameters (as few as possible), limited output, errors the model can act on, authorization checked inside the tool, and idempotency for actions. Tools are the model's user interface.

**21. A model keeps calling the wrong tool. How do you debug it?**

I'd read the traces first. Then I'd improve the tool names and descriptions, cut down on tools that overlap, add a few examples, make sure the results are clear, and consider routing or tool-selection middleware. I'd also add eval cases for that confusion, so the fix is measured.

**22. How do you stop an agent from looping forever?**

With step limits and tool-call limits, a budget for each turn (tokens, time and money), detection of repeated identical calls, and a graceful stop or handoff message. In LangChain that's `ModelCallLimitMiddleware` and `ToolCallLimitMiddleware`.

**23. When would you use LangGraph instead of `create_agent`?**

When I need explicit control: multi-step procedures with fixed checkpoints, human approval that pauses and resumes, branching based on state, subgraphs, and durable execution. `create_agent` is great for the conversational tool loop, and LangGraph is for the procedures around it.

**24. What's MCP, and why does it matter?**

The Model Context Protocol is a standard for how agents find and call tools and resources on servers. You write a tool server once, and any MCP client can use it. The 2026-07-28 version of the spec made the core stateless, so servers can scale behind ordinary load balancers. Security still matters, though: authenticate servers and treat what they return as untrusted.

**25. Single agent or multi-agent?**

Start with one. Multiple agents help when the subtasks are independent and do better with their own separate context, like research done in parallel. But they cost more tokens and more coordination. I'd decide with evals, not personal taste.

---

## 5. Memory and context engineering

**26. What's the difference between short-term and long-term memory?**

Short-term memory is the current conversation. In LangGraph that's the checkpoints for each `thread_id`, for example with `AsyncPostgresSaver`. Long-term memory lasts across conversations: a store with a namespace for each user, often with vector search, for example `AsyncPostgresStore`. Both need retention rules and a way to delete data.

**27. What's context engineering?**

Deciding exactly what the model sees at each step: the system instructions, retrieved facts, tool results, memory and history. That includes shaping tool output, retrieving just in time, compacting old history, and ordering things so important facts don't get "lost in the middle". The context window is a budget.

**28. What's memory poisoning, and how do you defend against it?**

It's when an attacker gets false or malicious content saved into long-term memory, so it affects future sessions (OWASP ASI06). You defend against it with a controlled extraction step, validation, a record of where each memory came from, memories that users can see and delete, and never storing instructions as facts.

---

## 6. Evaluation (the skill that gets people hired)

**29. How would you evaluate a customer support agent?**

In several layers. Unit tests for the tools. A golden set for single-turn answers (correctness, groundedness, refusals). Trajectory checks (the right tools, with the right arguments). **Simulated multi-turn conversations**, graded on whether the end state follows the policy, in the style of τ-bench. Safety sets for injection and leaks. Plus latency and cost. And once it's live: resolution rate, CSAT, escalations, and judge scores on a sample of conversations.

**30. What's LLM-as-a-judge, and what are its pitfalls?**

It means using a model with a rubric to grade outputs. The pitfalls are position bias, verbosity bias, a preference for its own outputs, and inconsistency. You reduce them with clear rubrics, pairwise comparisons where you also swap the order, calibration against human labels (reporting the agreement, for example with Cohen's κ), and versioning the judge.

**31. What's the difference between pass@k and pass^k?**

pass@k means at least one of k attempts succeeds, which is useful for exploration. pass^k means **all** k attempts succeed, which measures reliability. Customers experience pass^k: a support agent that works 2 times out of 3 isn't reliable.

**32. Your eval score went up by 3 points. Is that real?**

Maybe not. I'd check the sample size and the confidence intervals, rerun with several trials, look at the variance between runs, make sure the test set hasn't leaked into the prompts or few-shot examples, and look at which cases actually changed.

**33. What's benchmark saturation, and what replaced SWE-bench Verified for coding agents?**

When the top systems all score near the ceiling, a benchmark stops telling them apart, and mistakes in the tasks themselves start to dominate. Labs moved to harder sets that are less likely to be in training data, like SWE-bench Pro and Terminal-Bench, which measure the harness and the model together. For real decisions, though, I'd always trust my own task-specific evals more.

---

## 7. Safety and security

**34. What's prompt injection? What's the difference between direct and indirect?**

It's instructions smuggled into what the model reads. Direct injection is when the user types them. Indirect injection is when they're hidden in content the agent reads, like a web page, a PDF, a code comment or a tool result. Indirect is more dangerous, because the user is innocent.

**35. Explain the lethal trifecta.**

An agent that has (1) access to private data, (2) exposure to untrusted content, and (3) a way to send data out can be tricked into leaking that data. You remove one of the three, or require human approval whenever all three are present.

**36. How would you secure a coding agent that runs shell commands?**

With defense in depth. Parse commands and check every sub-command, and never just match the start of the raw string. Make approvals precise. Run commands in a clean environment with no secrets, inside an OS sandbox that limits where they can write and which domains they can reach. Protect paths like git hooks and CI configs, show sanitized previews for approval, add timeouts and output limits, and keep an audit log. *(Then tell the S-01 story: how `run:pytest*` allowed `pytest; anything`, and how you fixed it.)*

**37. Where should authorization live in an agent system?**

In the server and the tools, based on the authenticated session, never on the model's output. For example, `get_order` gets the customer ID through runtime context, and ownership is part of the SQL `WHERE` clause.

**38. Name three items from the OWASP Top 10 for Agentic Applications.**

For example: ASI01 Agent Goal Hijack, ASI02 Tool Misuse and Exploitation, ASI03 Identity and Privilege Abuse, and ASI06 Memory and Context Poisoning. Have one concrete defense ready for each one.

---

## 8. Coding agents

**39. What's an agent harness?**

Everything around the model: the loop, the tools, context management, permissions, the sandbox, memory files and the UI. Coding agents mostly differ in how their harness is designed. pi argues for four tools and a tiny prompt, DeepSeek Harness makes everything a plugin, and Claude Code adds subagents, skills, hooks and sandboxing.

**40. How does a coding agent manage a long session?**

With a token budget, compaction (summarizing old turns but keeping decisions and open tasks), a todo or plan tool, loading the project instructions (AGENTS.md) and only the files it needs, and subagents to keep exploration separate.

**41. How are coding benchmarks graded?**

Hidden tests are the oracle. Tests that fail before the change have to pass after it (fail-to-pass), and the existing tests still have to pass. Terminal-Bench also checks the final state of a container.

---

## 9. System design (practice one a week)

**42. Design a Fin-style support agent for an e-commerce company with 50,000 conversations a month.**

Cover: the channels (a web widget, WhatsApp, and voice later), auth and identity, the agent loop with procedures for refunds and exchanges, hybrid RAG on Postgres with access filters, tools behind authenticated APIs or MCP, short- and long-term memory, human approval above set thresholds, guardrails, tracing (Langfuse), an eval and simulation suite that gates releases, a cost model (cost per resolution), and the rollout (shadow mode, then 10%, then 100%). Say the trade-offs out loud.

**43. Design a coding agent for a company with 200 engineers.**

Cover: CLI and CI modes, a gateway to the model providers, a company policy that users and repos can't loosen, an OS sandbox with a network allowlist, how secrets are handled, an audit log that goes to the SIEM, skills and hooks for company standards, an allowlist of MCP servers, telemetry only with consent, a benchmark of internal tasks, and a staged rollout.

**44. How would you cut an agent's cost by 40% without hurting quality?**

Measure first: cost per success, broken down by step. Then send easy turns to smaller models, cache the parts of the prompt that never change (prompt caching), trim and shape tool output, compact the history, run independent calls in parallel (for latency), batch offline jobs, and fine-tune a small model only if the evals prove it's worth it. Rerun the full eval suite after every change.

---

## 10. Behavioral and portfolio

**45. Tell me about a bug you found in an AI system.**

Use STAR: Situation, Task, Action, Result. Good stories from this course are C-03 (sources from earlier turns showing up in later replies), C-01 (the order IDOR), and S-01 (chaining a command past the allow rule). Show how you **proved** it with a test or PoC, and how you **stopped it coming back** with a regression test in CI.

**46. Tell me about a trade-off you made.**

For example, Postgres versus a dedicated vector database, or one agent versus specialists. Describe the options, how you judged them, what you measured, and what you decided.

**47. How do you keep up with a field that changes every week?**

A small reading habit (two sources, 30 minutes a day), building something small for each big idea, pinning versions in my projects, and checking facts again before I rely on them.

**48. What would you build next on Clause?**

Pick one idea with a metric. For example: "Proactive delay notifications. 30% of tickets are 'where is my order?', and messaging customers first could cut that. I'd measure ticket volume and CSAT."

### Portfolio checklist (what hiring managers look for)

- [ ] Two public repos (Clause and SAI Code), with READMEs a stranger can get running in 10 minutes
- [ ] An **eval report** with numbers, confidence intervals and cost
- [ ] A **security review report** with findings, PoCs and fixes
- [ ] A 2-minute demo video for each product
- [ ] Architecture diagrams and ADRs that explain your decisions
- [ ] Weekly build-in-public posts that show your progress
- [ ] A clean commit history and green CI
