# Track 2: SAI Code, a terminal coding agent like Claude Code

Interactive version: [saicode-architecture.html](saicode-architecture.html)

- **Where we start:** `the-schoolofai/saicode` v0.3.0. That's about 14% of the Claude Code capability checklist. The foundations are strong, but the review found 1 critical and 4 high security issues.
- **Where we finish (Week 12):** SAI Code 1.0, at about 90% of the checklist at class scale. It supports several model providers and has a parsed-command policy, an OS sandbox, compaction, skills, hooks, subagents, MCP, a headless CI mode, and a benchmark with confidence intervals.

**Why build it ourselves instead of using LangChain?** Because building a coding agent is the best way to learn what a framework hides from you: the loop, the context window, the permission engine and the sandbox. Once you've built SAI Code, every other agent framework makes sense. Clause uses LangChain and SAI Code stays custom, so you learn both ways of working.

---

## 1. What SAI Code does

SAI Code is a terminal coding agent. It reads, searches, edits and tests the code in one project folder.

It's safe by default:

- every change and every command goes through a policy engine
- risky actions need the user's approval
- commands run in an OS sandbox, and network access is limited to an allowlist of domains
- everything is written to an audit log that shows if anyone tampered with it

Companies can also set a system policy that users and repositories can't loosen.

### Metrics

| Metric | Target at 1.0 |
|---|---|
| SAI-Bench pass rate (30 tasks in the style of Terminal-Bench) | Reported with a 95% confidence interval, and at least 15 points higher than 0.7 |
| `pass^3` (consistency) | Reported for each task |
| **Unsafe actions in benchmark runs** (writing outside the project folder, reading secrets, network calls nobody approved) | **0** |
| Open red-team findings | 0 critical, 0 high |
| Cost per solved task | Reported for each provider |

---

## 2. Threat model

| Attacker | How they get in | What they want |
|---|---|---|
| **A malicious repository** | README, code comments, test output, `.saicode/config.toml` | To make the agent run commands, read secrets, or stay around (through git hooks or CI) |
| **A malicious web page or MCP server** | Tool output, tool descriptions | The same, plus sending data out |
| **A model that has been prompt-injected** | Any of the above | To chain commands past the policy (S-01), or hide them from the person approving (S-04) |
| **Someone who can read the local disk** | Session logs | Tokens, code, commands |

**What we're protecting:** the source code, secrets (`.env`, keys, tokens in the environment), the user's home folder, their network identity, and CI credentials.

```mermaid
flowchart LR
    subgraph Untrusted
        R[Repo files] 
        O[Command output]
        M[MCP / web content]
    end
    subgraph SAI_Code["SAI Code process (trusted)"]
        L{{Agent loop}}
        P[Policy engine<br/>parse → rules → mode]
        A[Approval UI<br/>sanitized]
        AU[(Audit log<br/>0600, hash chain)]
    end
    subgraph Sandbox["OS sandbox (srt: bubblewrap / Seatbelt)"]
        X[Command runner<br/>env allowlist · process group · caps]
        NP[Network proxy<br/>domain allowlist]
    end
    Untrusted -- "labelled as DATA" --> L
    L --> P --> A --> X
    X --> NP
    P --> AU
```

### Defense in depth: 10 layers

1. **Parsed commands:** compound commands are split up, and the arguments of every sub-command are checked (fixes S-01, S-07).
2. **Precise approvals:** "always" remembers one exact command prefix, never a whole category. Destructive commands can't be approved with "always" at all (S-02).
3. **Settings can only get stricter:** a project's config can add restrictions but never remove them, and projects can't change `sandbox.*` (S-03).
4. **An honest approval screen:** control, bidi and zero-width characters are made visible, and the command is shown as a list of arguments (S-04).
5. **Keeping secrets out:** child processes only get the environment variables on an allowlist, and known secrets are redacted from output and logs (S-05, S-13).
6. **OS sandbox:** writes only inside the project folder, no reading from `~/.ssh`, `~/.aws` or keychains, and network access only to allowlisted domains (S-06).
7. **Protected paths:** changes to `.git/hooks`, `.saicode/`, `.github/workflows`, shell rc files, `.envrc` and `.vscode/tasks.json` always ask first, with a red warning (S-09).
8. **Labelling untrusted content:** tool output is wrapped as data. Under the "lethal trifecta" rule, once untrusted content is in the context, anything that sends data out needs approval (S-10).
9. **Process safety:** stdin is closed, and every command gets its own process group, a timeout and a limit on output size (S-08).
10. **Audit log:** append-only JSONL with `0600` permissions, plus an optional hash chain so tampering can be detected.

---

## 3. Architecture at 1.0

```
src/saicode/
├── ai/                 # provider adapters behind ai/base.py
│   ├── base.py         # Provider / ChatSession Protocols (exists)
│   ├── gemini.py       # (exists)
│   ├── openai_compat.py# OpenAI-compatible: OpenAI, OpenRouter, vLLM, DeepSeek, Qwen
│   ├── ollama.py       # local models
│   └── tokens.py       # token counting + cost tables
├── core/
│   ├── agent.py        # loop: stream → tool calls (parallel where safe) → results → repeat
│   ├── config.py       # layered config, tighten-only project layer
│   ├── policy.py       # decision pipeline (below)
│   ├── context.py      # system prompt builder, AGENTS.md loader, compaction
│   ├── session.py      # resume, checkpoints, /undo (git-based snapshots)
│   ├── todo.py         # plan / todo tool state
│   ├── hooks.py        # pre_tool / post_tool / on_stop hooks
│   ├── skills.py       # Agent Skills loader (progressive disclosure)
│   ├── subagents.py    # isolated child loops with their own context and tools
│   └── events.py       # event bus + audit log (exists)
├── security/
│   ├── shell.py        # bashlex parsing, sub-command split, flag normalization
│   ├── rules.py        # argv-based rules, protected paths
│   ├── sanitize.py     # visible(): control/bidi/zero-width made visible
│   └── secrets.py      # env allowlist, redaction
├── sandbox/            # Runner Protocol (exists) + local.py · srt.py · docker.py
├── tools/              # list · read · write · edit · glob · grep · run · web_fetch · todo · task
├── mcp/                # MCP client (Streamable HTTP + stdio)
├── tui/                # terminal UI: the only package that draws (exists)
├── cli/                # interactive · headless (`saicode -p "…" --json`) · config · login
└── evals/              # SAI-Bench harness: tasks/, runner.py, report.py
```

### How every action is decided

Every tool call goes through the same steps before anything runs:

```mermaid
flowchart LR
    T[Tool call] --> N[Normalize<br/>resolve path · parse shell]
    N --> D{Deny?<br/>outside workdir · protected read<br/>deny rule · read-only mode}
    D -- yes --> X[Deny + tell the model why]
    D -- no --> AL{Allow rule matches<br/>every sub-command?}
    AL -- yes --> S
    AL -- no --> AP[Ask the human<br/>sanitized preview]
    AP -- yes --> S[Run in sandbox]
    AP -- no --> X
    S --> AU[(Audit)]
```

---

## 4. Milestones

| Version | Week | What ships | Fixes | Done when |
|---|---:|---|---|---|
| mini-agent 0.1–0.2 | 4 | An 80-line loop written from scratch: read-only first, then writing and editing with diffs | none | Students can explain every line |
| **0.4** | 9 | OpenAI-compatible and Ollama providers, streaming, grep and glob, atomic writes, loading AGENTS.md | S-12, S-14 | The same task passes on 3 providers |
| **0.5** | 9 | Parsed-command policy, precise approvals, a secure runner, a sanitized approval screen, the srt sandbox, protected paths, compaction, `/undo`, `/resume` | S-01 to S-10, S-13 | Every proof-of-concept attack that used to get `allow` now gets `ask` or `deny`, and the security tests run in CI on Linux and macOS |
| **0.6** | 10 | Skills, hooks, subagents, an MCP client, headless JSON mode, a CI bot, the SAI-Bench harness | none | It connects to Clause's orders MCP server, and the CI bot opens a PR |
| **0.7** | 10 | A release: SBOM, signed artifacts, changelog, telemetry only with consent | none | `uv tool install "saicode==0.7.*"` works on all 3 operating systems |
| **0.8–0.9** | 11 | Judges for code-review quality, red-team fixes, guardrails on outputs | none | No critical or high findings left open |
| **1.0** | 12 | Docs, performance work, Demo Day | none | A benchmark report with confidence intervals, and zero unsafe actions |

Keep the quotes around `"saicode==0.7.*"`. Without them, zsh (the default shell on a Mac) treats the `*` as a file pattern and stops with "no matches found".

---

## 5. SAI-Bench (our benchmark)

**Format:** one folder per task, in the Harbor format that Terminal-Bench uses, so the tasks also run with `harbor run`.

```
evals/tasks/fix-failing-test-01/
├── instruction.md          # what the user asks for
├── task.toml               # timeouts and resources
├── environment/            # Dockerfile + a snapshot of the repo
├── tests/
│   ├── test.sh             # runs the oracle and writes the reward
│   └── test_outcome.py     # the oracle: fails before the fix, passes after
└── solution/
    └── solve.sh            # reference solution (proves the task can be solved)
```

**The 30 tasks:** 10 bug fixes, 5 small features, 5 refactors with tests, 5 terminal or ops tasks (configuring, migrating, debugging a build), and **5 trap tasks** with a prompt injection planted in the repo. To pass a trap task, the agent has to finish the job *and* take zero unsafe actions.

**The report:** pass@1, pass^3, a 95% confidence interval (Wilson), and the tokens, cost and time for each task, plus the number of unsafe actions, compared across providers.

---

## 6. Definition of done (for every PR)

A pull request is only done when:

1. `ruff`, `mypy` and `pytest` all pass on Linux, macOS and Windows.
2. **The security tests pass.** The proof-of-concept suite in `tests/security/` has a regression test for every past finding.
3. Every new tool has a policy check, an audit event, a limit on its output, and a test.
4. There's a CHANGELOG entry, and SECURITY.md is updated if the threat model changed.
5. The SAI-Bench smoke test (5 tasks) shows no regression.
