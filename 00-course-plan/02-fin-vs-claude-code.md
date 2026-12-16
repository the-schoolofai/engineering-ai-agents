# Fin vs Claude Code: Two Agents, One Anatomy

**Why these two?** In 2026, most agents that make money are one of two kinds:

- **Service agents** talk to *another company's customers*, and they have to follow strict policies. Examples: Fin, Sierra, Decagon and Agentforce.
- **Work agents** act *for one expert user*, on a computer where they have real power. Examples: Claude Code, Codex, Cursor, pi and DeepSeek Harness.

If you can build both kinds, you can build almost any agent a company asks you for.

---

## 1. Fin in December 2026

Fin is a customer service agent. The company that makes it used to be called Intercom. It now goes by Fin, and Salesforce finished buying it in September 2026 ([Salesforce](https://investor.salesforce.com/news/news-details/2026/Salesforce-Completes-Acquisition-of-Fin/)). Some of the links below still go to intercom.com, because that's where the older posts were published.

- **Results:** Fin reports an average resolution rate of 76% across its customers, and many of them are above 90% ([fin.ai](https://fin.ai/en/drlp/ai-agent)). At the Fin 3 launch in 2025, the average was 66% ([Intercom](https://www.intercom.com/en/blog/whats-new-with-fin-3)). The company keeps reporting this one business number, so learn what it means: **resolution rate**.
- **Fin 3** (launched at Pioneer in October 2025) added **Procedures**, which are multi-step workflows that Fin can move through, and jump between, while it reasons. It also added **Simulations** (automated tests of whole conversations), **Insights**, big upgrades to **Voice**, and new channels such as Slack and Discord ([fin.ai/fin3](https://fin.ai/_md/fin3.md)).
- **Fin 4** (Pioneer 2026, announced on 7 October 2026) added ([Fin](https://www.intercom.com/blog/fin-4-customer-agent-operator-and-major-upgrades-to-the-intercom-helpdesk)):
  - a **Customer Agent** that uses *Skills* to work out solutions without every step being written down
  - an **Operator** that runs operations proactively, using *Routines* and *Connections*
  - a second-generation **Copilot**
  - **Human in the Loop**, where Fin brings in a person to approve, edit or take over
  - **Fin Apex 2.0**, Fin's own specialized models
- **Fin Voice** follows structured workflows and connects to a company's systems to verify identity, process refunds, update accounts and check orders ([fin.ai](https://fin.ai/drlp/dreamforce)).

**The lesson:** Fin isn't ahead because it has "a better prompt". It's ahead because of the **system around the model**: procedures, testing, insights, handoff, identity checks, channels, and a cycle of training, testing, deploying and analyzing that the company calls the *Fin Flywheel* ([ideas.fin.ai](https://ideas.fin.ai/p/fin-3-puts-you-in-the-drivers-seat?open=false)).

## 2. Claude Code in December 2026

Claude Code is Anthropic's agentic coding tool. It works in the terminal, in IDEs, in the desktop app and on the web.

- **How fast it ships:** version 2.1.334 came out on 1 December 2026 with 283 changes ([summary](https://claudekit.io/en/updates/claude-code-2-1-334/)), and new versions come out almost every day ([changelog](https://code.claude.com/docs/en/changelog)). The weekly "What's new" page is worth following ([code.claude.com/docs/en/whats-new](https://code.claude.com/docs/en/whats-new.md)).
- **The core harness:** file tools (read, write, edit, glob, grep), a bash tool, web fetch and search, a todo list, and **subagents** for work that should run in parallel or on its own.
- **Permissions:** allow, ask and deny rules; permission modes such as default, accept-edits, plan and auto; and managed settings that companies can enforce.
- **Sandboxing:** OS-level isolation of the filesystem and network, built on bubblewrap on Linux and Seatbelt on macOS, with all network access going through a proxy ([Anthropic Engineering](https://anthropic.com/engineering/claude-code-sandboxing)). The runtime is open source as `sandbox-runtime` (srt) ([GitHub](https://github.com/anthropic-experimental/sandbox-runtime)).
- **Context:** project memory files (CLAUDE.md or AGENTS.md), automatic compaction, and @-mentions of files. Since v2.1.334, compaction is rolling out to kick in at around 400K tokens on today's 1M-token models.
- **Extensibility:** Agent Skills (now an open standard at [agentskills.io](https://agentskills.io/), donated to the Agentic AI Foundation in October 2026), hooks, slash commands, plugins and marketplaces, and MCP servers.
- **Surfaces:** the interactive terminal, a headless mode and SDK for CI, IDE extensions, the desktop and web apps, and GitHub integration with code review.

**The lesson:** Claude Code is ahead because of its **harness**: tools designed for the model, permission and sandbox layers that make it safe to give the agent autonomy, and context management that keeps long sessions sharp.

---

## 3. One anatomy for every agent

Every agent we look at, from Fin to Claude Code to our own two, is built from the same parts:

```mermaid
flowchart TB
    U([User / Customer / Event]) --> I[Interface<br/>chat widget · terminal · voice · email · cron]
    I --> L{{Agent loop<br/>think → act → observe}}
    L <--> M[(Model layer<br/>routing · fallback · caching)]
    L <--> T[Tools & Actions<br/>search · APIs · shell · files]
    L <--> C[Context<br/>prompts · RAG · memory files · compaction]
    L <--> ME[(Memory<br/>short-term thread · long-term profile)]
    P[Policy & Guardrails<br/>identity · permissions · sandbox · PII · HITL] -.wraps.-> L
    O[Observability & Evals<br/>traces · cost · simulations · judges] -.watches.-> L
```

| Layer | Fin | Claude Code | Clause (ours) | SAI Code (ours) |
|---|---|---|---|---|
| **Interface** | Messenger, email, WhatsApp, Slack, Discord, SMS, voice | Terminal, IDE, desktop, web, CI | REST `/ask` + CLI | Terminal TUI |
| **Loop** | Agentic inside Procedures (fixed steps where needed) | One loop plus subagents | LangChain `create_agent` | Our own loop |
| **Tools** | Data connectors, actions, handoff | Files, shell, web, MCP, subagents | `search_handbook`, `get_order` (MCP) | list, read, write, edit, run |
| **Knowledge** | Help center and many other sources, kept in sync | The repo itself, plus memory files | 1 PDF, hybrid RAG (Qdrant) | The project folder only |
| **Memory** | Customer context and conversation history | Session and memory files | SQLite thread checkpoints | Only within a session |
| **Policy** | Identity checks, guidance rules, HITL approvals | Permission rules and modes, sandbox, managed settings | Prompt rules, call limits | Layered config, policy engine |
| **Evals** | Simulations, Insights, resolution rate | Benchmarks, internal evals, code review | 22 cases graded by keywords | Unit tests |
| **Biggest risk** | A wrong refund, a privacy leak, damage to the brand | Destroyed files, leaked secrets, running malicious code | Order privacy (C-01) | Command chaining (S-01) |
| **Main metric** | Resolution rate, CSAT, cost per resolution | Task success, time saved, safety incidents | Resolution on simulations | Task pass rate (Terminal-Bench style) |

**Same loop, different stakes.** A service agent fails **in public**: the customer sees the wrong refund. A coding agent fails **with power**: one bad command can touch your whole machine. That's why Clause's hardest problems are policy, identity and testing, while SAI Code's hardest problems are permissions, sandboxing and context.

---

## 4. Where we are now: capability scorecards

These scores are our honest estimates against each product's capability checklist, at class scale. They don't compare us with the infrastructure Fin runs for more than 30,000 companies, or with how polished Claude Code is. *Weight* is how much an area matters to the product, and *Now* is how much of that area exists today.

### Clause vs Fin

| Area | Weight | Now | Why | Target (W12) |
|---|---:|---:|---|---:|
| Knowledge & RAG | 15 | 20% | One PDF, hybrid search, sources | 90% |
| Actions (APIs with auth) | 12 | 10% | Read-only order status, no auth | 90% |
| Procedures (multi-step workflows) | 12 | 0% | — | 85% |
| Guidance & policy rules | 5 | 30% | Prompt v4 rules | 90% |
| Channels | 8 | 5% | API only | 70% (web widget, email, voice demo) |
| Handoff, HITL, Copilot | 8 | 5% | Only a refusal message | 90% |
| Identity & personalization | 6 | 0% | — | 90% |
| Memory | 5 | 30% | SQLite threads and summaries | 95% |
| Testing (simulations, batch) | 8 | 15% | 22 keyword cases | 90% |
| Insights & analytics | 7 | 0% | — | 80% |
| Trust & safety | 8 | 15% | Internal stripping, schemas, limits | 90% |
| Multilingual (Urdu, Roman Urdu, English) | 3 | 20% | Not tested yet | 85% |
| Platform (multi-tenant, deploy) | 3 | 0% | — | 80% |
| **Weighted total** | **100** | **about 11%** | | **about 87–90%** |

### SAI Code vs Claude Code

| Area | Weight | Now | Why | Target (W12) |
|---|---:|---:|---|---:|
| Agent loop & model layer | 10 | 25% | Loop, retries, fallback; Gemini only; no streaming | 90% |
| Core tools | 12 | 30% | 5 tools; no grep, glob, web or todo | 95% |
| Permissions & policy | 12 | 20% | Good design, but critical flaws S-01 to S-03 | 95% |
| OS sandbox | 10 | 0% | Only an interface so far | 85% |
| Context engineering | 10 | 5% | A static system prompt | 90% |
| Subagents | 6 | 0% | — | 85% |
| Extensibility (skills, hooks, MCP, commands) | 12 | 5% | Built-in slash commands | 90% |
| Sessions (resume, checkpoints, undo) | 6 | 10% | JSONL log, no resume | 85% |
| Surfaces (headless, CI, IDE) | 8 | 10% | TUI only | 75% |
| Observability & enterprise | 8 | 25% | Audit log, system policy, token counts | 90% |
| Quality (evals, benchmarks) | 6 | 15% | Unit tests | 90% |
| **Weighted total** | **100** | **about 14%** | | **about 88–90%** |

### What "90%" means (and what it doesn't)

**It means** every capability on the checklist exists and works, and it's tested, secure and documented. There are evals that prove it and a threat model that explains it. A client or a hiring manager can run it themselves.

**It doesn't mean** Fin's 45+ languages at enterprise scale, or Claude Code's years of polish on 10,000 edge cases. Be precise about this in demos and interviews. Being precise is one of the things that makes you sound like a senior engineer.

---

## 5. The wider landscape: what to borrow from each

| Agent | One idea worth borrowing | Where we use it |
|---|---|---|
| **pi** (Mario Zechner, now with Earendil) | A coding agent only needs **four tools (read, write, edit, bash)** and a system prompt under 1,000 tokens. Everything else is an extension ([overview](https://agentic-ai.readthedocs.io/en/latest/AgentHarness/pi-dev/), [design post](https://www.mariozechner.at/posts/2025-11-30-pi-coding-agent/)). | SAI Code's minimal core (Day 18) |
| **DeepSeek Harness** (MIT, August 2026) | **Everything is a plugin:** the model adapter, the tools, the session log and even the loop can be swapped out, and every run is recorded in an append-only log ([deepseek.com/harness](https://deepseek.com/harness/en/)). | SAI Code's plugin registry and trajectory view (Days 42, 46) |
| **Hermes Agent** (Nous Research, February 2026) | **It improves itself:** it writes reusable skills from experience, keeps a persistent memory, and works across many channels ([Nous](https://hermes-agent.nousresearch.com/ai-agent-platform)). | Proactive agents and skill learning (Day 58) |
| **OpenClaw** | A warning: it grew very fast, then came CVE-2026-25253 (a one-click RCE), Docker sandbox escapes and exposed admin panels ([CSA hardening guide](https://labs.cloudsecurityalliance.org/agentic/agentic-openclaw-hardening-guide-v1/)). | Security case study (Day 41) |
| **OpenCode, Codex CLI, Cursor** | An open TUI design, running agents in the cloud, and agents built into the IDE | Landscape (Day 41) |
| **Sierra, Decagon, Agentforce** | Competing service agents. Sierra also built **τ-bench**, the standard benchmark for support agents. | Evals (Day 53) |

---

## 6. Ten design rules we take from both products

1. **Fixed where it has to be, flexible where it can be** (Fin Procedures). Refund eligibility is decided in code, and the empathy comes from the model.
2. **Systems check identity, never the model.**
3. **Every action that can't be undone needs a confirmation** from a human or from the customer.
4. **Design tools for the model:** clear names, precise descriptions, limited output, and errors the model can act on.
5. **Untrusted content is data, never instructions.** That includes web pages, files, emails and tool output.
6. **Permissions before the sandbox, and the sandbox before trust.** Always use both layers.
7. **Context is a budget.** Load only what this step needs, and compact the rest.
8. **Test whole conversations, not single answers** (Simulations, τ-bench).
9. **Pick one business metric** (resolution rate, task pass rate), and track cost and latency next to it.
10. **Trace everything.** If you can't replay it, you can't fix it.

---

The sources are linked in the text. Most product facts were checked on 8 December 2026, and the Fin company details and the Claude Code notes were updated on 16 December 2026. Check again before you teach, because both products ship new versions every week.
