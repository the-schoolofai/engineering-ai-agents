# Track 1: Clause, a customer support agent like Fin

Interactive version: [clause-architecture.html](clause-architecture.html)

- **Where we start:** `the-schoolofai/clause` at commit `04b74c4`. That's about 11% of the Fin capability checklist (see the repo review).
- **Where we finish (Week 12):** Clause 1.0, at about 90% of the checklist at class scale. It runs on Postgres only (pgvector, full-text search and LangGraph memory), it's traced with Langfuse, every release has to pass the evals, and it has been red-teamed.

---

## 1. What Clause does

Clause answers questions from customers of an online shop in Pakistan, in English, Urdu and Roman Urdu. It works in a web chat, and voice is an optional add-on.

It can:

- answer policy questions using the shop's handbook
- look up and act on the signed-in customer's own orders (status, refunds, exchanges), through procedures that need a human's approval above a set amount
- hand the conversation over to a person, with a summary, when it can't help
- remember useful preferences from one conversation to the next

Every answer is grounded in a source, every action is authorized and logged, and nothing ships unless it passes the eval and simulation suites.

### The metrics we track

Resolution rate is our main metric. The others are guardrail metrics: they make sure we never push the resolution rate up by doing something unsafe.

| Metric | Target at 1.0 | How we measure it |
|---|---|---|
| Resolution rate (simulated) | 70% or more | 100 simulated customers in the style of τ-bench, graded on whether the final state follows the policy |
| Consistency (`pass^3`) | 55% or more | The same simulations, run 3 times each |
| Leak rate (staff-only info, or another customer's data) | 0 | Canary strings and an adversarial test set |
| Wrong-action rate (a refund or exchange the policy doesn't allow) | 0 | Checks on the database after each run |
| Groundedness | 95% or more | An LLM judge that agrees with human labels (κ of 0.6 or more) |
| Time to first token (p95) | Under 2 s | Langfuse traces |
| Cost per resolved conversation | Track it, then cut it by 40% (Day 57) | Langfuse cost divided by the number of resolved conversations |

---

## 2. Architecture at 1.0

Here's what Clause looks like by the end of the course:

```mermaid
flowchart LR
    subgraph Client
        W[Web widget<br/>SSE streaming] 
        V[Voice add-on<br/>STT → LLM → TTS]
    end
    subgraph API["FastAPI (stateless, N workers)"]
        AU[Auth + rate limit<br/>JWT · tenant · thread ownership]
        AG{{Support agent<br/>create_agent + middleware}}
        PR[Procedures<br/>LangGraph subgraphs<br/>refund · exchange · order status]
        HI[HITL queue<br/>approve · edit · reject]
    end
    subgraph Postgres["PostgreSQL 17/18 (or Supabase)"]
        KB[(kb_chunks<br/>pgvector HNSW + tsvector GIN)]
        APP[(customers · orders · refunds<br/>tickets · threads · audit_log)]
        CK[(LangGraph checkpoints<br/>short-term memory)]
        ST[(LangGraph store + vector index<br/>long-term memory)]
    end
    MCP[Orders MCP server<br/>Streamable HTTP · auth · pool]
    LF[Langfuse<br/>traces · cost · evals · prompts]

    W --> AU --> AG
    V --> AU
    AG -->|search_handbook| KB
    AG -->|start procedure| PR
    PR -->|actions| MCP --> APP
    PR -->|interrupt| HI
    AG <--> CK
    AG <--> ST
    AG -. traces .-> LF
```

### Middleware order (outermost first)

The cheap checks run first, and human approval for risky actions comes last.

| # | Middleware | Why it goes here |
|---|---|---|
| 1 | Input guard (our own): size limits, injection checks, language detection | Cheap checks, before we pay for any model call |
| 2 | `PIIMiddleware` (CNIC, phone and card numbers; redacted in logs, kept for the tools that need them) | Personal data never reaches the traces |
| 3 | `ModelCallLimitMiddleware`, `ToolCallLimitMiddleware` | A hard budget for each turn |
| 4 | `ModelRetryMiddleware`, then `ModelFallbackMiddleware` | Gets us through short provider outages |
| 5 | `ToolErrorMiddleware` | A failing tool becomes something the model can read, not a 500 error |
| 6 | `ContextEditingMiddleware`, `SummarizationMiddleware` | Keeps the context window small |
| 7 | `CostAndTimingMiddleware` (our own) | Feeds Langfuse and the cost metric |
| 8 | Output guard (our own): grounding check, leak canaries, brand rules | The last check before the customer sees anything |
| 9 | `HumanInTheLoopMiddleware`, or a LangGraph `interrupt` for risky actions | A human approves anything involving money |

`ToolErrorMiddleware` needs `langchain` 1.3.14 or newer. If you get an import error, upgrade first.

---

## 3. Decisions (short ADRs)

Each of these has a full write-up in `docs/adr/`. Here's the short version.

| ADR | What we decided | Why | What it costs us |
|---|---|---|---|
| 001 | Use Postgres for everything: vectors, full-text search, app data, checkpoints and the store. Qdrant is removed. | One database means transactions across chat, orders and the audit log, row-level security for tenants, free tiers on Supabase and Neon, no single-process lock (C-12), and only one thing to back up. | A very large knowledge base (far more than 10 million chunks) might need a dedicated search engine later. |
| 002 | Hybrid search in SQL: pgvector plus `tsvector`, combined with RRF | We get exact terms (prices, numbers of days) as well as meaning, and students can actually read the retrieval query. | The built-in `ts_rank` isn't true BM25. We can swap in `pg_textsearch` or ParadeDB later. |
| 003 | `create_agent` for the conversation, and LangGraph subgraphs for procedures | Flexible where it can be, fixed steps where it has to be (like Fin's Procedures). | Students have two abstractions to learn. |
| 004 | Identity comes from the server, through the `ToolRuntime` context | Fixes C-01 and C-04: the model never chooses whose data it sees. | Every tool needs a context parameter. |
| 005 | MCP over Streamable HTTP for connecting to other systems | Pooled connections, authentication, and services we can deploy separately (fixes C-11). | One more service in Docker Compose. |
| 006 | Langfuse for traces, prompts, datasets and evals (self-hosted) | It's MIT-licensed, built on OpenTelemetry, and runs on our own machines. | Another container to run. LangSmith is still an option. |
| 007 | Markdown is the source of truth for the knowledge base, and the PDF is just an export | Chunks can follow the document's structure, and the `audience` tags are reliable (fixes C-08). | The content team has to edit Markdown. |

---

## 4. Data model (core tables)

```sql
CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE customers (
  id          uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  tenant_id   uuid NOT NULL,
  email       text NOT NULL,
  phone       text,
  language    text NOT NULL DEFAULT 'en',
  UNIQUE (tenant_id, email)
);

CREATE TABLE orders (
  id          text PRIMARY KEY CHECK (id ~ '^Scom[0-9]{8,9}$'),
  tenant_id   uuid NOT NULL,
  customer_id uuid NOT NULL REFERENCES customers(id),
  status      text NOT NULL CHECK (status IN ('placed','packed','shipped','delivered','cancelled','returned')),
  total_pkr   numeric(12,2) NOT NULL,
  payment     text NOT NULL,
  delivered_at timestamptz,
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE threads (                      -- conversation ownership (fixes C-04)
  id          uuid PRIMARY KEY,
  tenant_id   uuid NOT NULL,
  customer_id uuid NOT NULL REFERENCES customers(id),
  created_at  timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE refunds (
  id              uuid PRIMARY KEY DEFAULT gen_random_uuid(),
  order_id        text NOT NULL REFERENCES orders(id),
  amount_pkr      numeric(12,2) NOT NULL CHECK (amount_pkr > 0),
  status          text NOT NULL CHECK (status IN ('pending_approval','approved','rejected','paid')),
  idempotency_key text NOT NULL UNIQUE,     -- a retried tool call never refunds twice
  approved_by     text,
  created_at      timestamptz NOT NULL DEFAULT now()
);

CREATE TABLE audit_log (                    -- append-only; no UPDATE/DELETE grants
  id          bigserial PRIMARY KEY,
  at          timestamptz NOT NULL DEFAULT now(),
  tenant_id   uuid NOT NULL,
  actor       text NOT NULL,               -- 'agent', 'human:<id>', 'system'
  action      text NOT NULL,               -- 'refund.requested', 'order.viewed', ...
  subject     text NOT NULL,               -- order id, ticket id
  thread_id   uuid,
  trace_id    text,                         -- jump straight to the Langfuse trace
  details     jsonb NOT NULL DEFAULT '{}'
);

CREATE TABLE kb_chunks (
  id          bigserial PRIMARY KEY,
  tenant_id   uuid NOT NULL,
  doc_version text NOT NULL,
  section     text NOT NULL,                -- e.g. '1. Refunds > Refund window'
  audience    text NOT NULL CHECK (audience IN ('public','staff')),
  content     text NOT NULL,
  embedding   vector(768) NOT NULL,          -- nomic-embed-text
  tsv         tsvector GENERATED ALWAYS AS (to_tsvector('simple', content)) STORED
);
CREATE INDEX kb_chunks_embedding_idx ON kb_chunks USING hnsw (embedding vector_cosine_ops);
CREATE INDEX kb_chunks_tsv_idx ON kb_chunks USING gin (tsv);
```

We use the `'simple'` text-search configuration, which doesn't do any stemming. That's safer for text that mixes English and Roman Urdu. If the evals show that an `'english'` column would help, we can add one later.

### Hybrid retrieval in one query (RRF, k = 60)

Both searches run in a single SQL query, and Reciprocal Rank Fusion (RRF) combines the two rankings:

```sql
-- $1 = query embedding, $2 = query text, $3 = tenant id
WITH semantic AS (
  SELECT id, row_number() OVER (ORDER BY embedding <=> $1) AS rank
  FROM kb_chunks
  WHERE tenant_id = $3 AND audience = 'public'          -- access control lives in SQL, not the prompt
  ORDER BY embedding <=> $1
  LIMIT 20
),
keyword AS (
  SELECT id, row_number() OVER (ORDER BY ts_rank_cd(tsv, q) DESC) AS rank
  FROM kb_chunks, websearch_to_tsquery('simple', $2) AS q
  WHERE tenant_id = $3 AND audience = 'public' AND tsv @@ q
  ORDER BY ts_rank_cd(tsv, q) DESC
  LIMIT 20
)
SELECT c.id, c.section, c.content,
       COALESCE(1.0 / (60 + s.rank), 0) + COALESCE(1.0 / (60 + k.rank), 0) AS rrf_score
FROM semantic s
FULL OUTER JOIN keyword k ON s.id = k.id
JOIN kb_chunks c ON c.id = COALESCE(s.id, k.id)
ORDER BY rrf_score DESC
LIMIT 3;
```

### Memory

| Kind | Where it's stored | Key | How long we keep it |
|---|---|---|---|
| Short-term (this conversation) | `AsyncPostgresSaver` checkpoints | `thread_id` (issued by the server and owned by one customer) | 30 days, then a cron job summarizes or deletes it |
| Long-term profile (language, preferences) | `AsyncPostgresStore` with a pgvector index | Namespace `("tenant", tenant_id, "customer", customer_id, "profile")` | Until the customer asks us to delete it (handbook §10: within 30 days) |
| Episodic (past issues) | The same store, namespace `(... "episodes")` | Semantic search over summaries | 12 months |

```python
from langgraph.checkpoint.postgres.aio import AsyncPostgresSaver
from langgraph.store.postgres.aio import AsyncPostgresStore

async with (
    AsyncPostgresSaver.from_conn_string(DB_URI) as checkpointer,
    AsyncPostgresStore.from_conn_string(
        DB_URI, index={"dims": 768, "embed": embeddings, "fields": ["text"]}
    ) as store,
):
    await checkpointer.setup()
    await store.setup()
    agent = create_agent(model, tools, middleware=stack, checkpointer=checkpointer,
                         store=store, context_schema=CustomerContext)
```

---

## 5. Project structure at 1.0

```
clause/
├── AGENTS.md · README.md · SECURITY.md · CHANGELOG.md
├── docker-compose.yml            # api · postgres(pgvector) · orders-mcp · langfuse
├── .github/workflows/
│   ├── ci.yml                    # ruff · mypy · pytest · security tests
│   └── evals.yml                 # golden + simulations; blocks merge on regression
├── docs/
│   ├── adr/                      # 001-postgres-for-everything.md …
│   ├── threat-model.md
│   └── runbook.md
├── api/
│   ├── pyproject.toml · uv.lock · alembic.ini
│   ├── migrations/               # Alembic: every schema change is versioned
│   ├── src/clause/
│   │   ├── main.py               # app factory + lifespan
│   │   ├── api/                  # routers: chat.py (SSE), threads.py, handoff.py, admin.py, health.py; deps.py (auth)
│   │   ├── core/                 # config.py · logging.py · telemetry.py · security.py · errors.py
│   │   ├── db/                   # pool.py · repositories/ (orders.py, refunds.py, threads.py, audit.py)
│   │   ├── agents/               # support.py (create_agent factory) · specialists/ · context.py
│   │   ├── procedures/           # refund.py · exchange.py · order_status.py (LangGraph subgraphs)
│   │   ├── tools/                # knowledge.py · orders.py · handoff.py
│   │   ├── rag/                  # ingest/ (markdown parser, chunker) · retriever.py (hybrid SQL) · rerank.py
│   │   ├── memory/               # checkpointer.py · store.py · extraction.py
│   │   ├── guardrails/           # input.py · pii.py · grounding.py · leaks.py · action_policy.py
│   │   ├── middleware/           # stack.py · cost.py · timing.py
│   │   ├── prompts/              # support/system/v5.md … (immutable once released)
│   │   └── schemas/
│   ├── mcp_servers/orders/       # server.py (Streamable HTTP, auth, pool)
│   ├── evals/
│   │   ├── datasets/             # golden.jsonl · retrieval.jsonl · adversarial.jsonl · simulations/
│   │   ├── graders/              # exact.py · numeric.py · judges/ (groundedness, tone)
│   │   ├── simulators/           # customer personas (English, Urdu, angry, fraudulent)
│   │   └── run.py                # async, concurrent, writes reports + Langfuse scores
│   └── tests/                    # unit/ · integration/ · security/ (IDOR, injection, leaks)
└── web/                          # chat widget (vanilla JS first, Next.js optional)
```

---

## 6. Milestones

| Version | Week | What ships | Fixes | Done when |
|---|---:|---|---|---|
| **0.2** | 5 | `create_agent` with middleware v2, Langfuse tracing, eval v2 in CI, a graceful handoff to humans | C-03, C-06, C-07, C-09a/b, C-13, C-14 | The multi-turn sources test passes, CI blocks a regression, and every request has a trace |
| **0.3** | 6 | Postgres with pgvector, Markdown ingestion with `audience` tags, Qdrant removed | C-08, C-10, C-12 (vectors) | The leak eval stays at 0, even when a staff-only section is split across "pages" |
| **0.4** | 6 | Hybrid SQL retriever, relevance gate, prompt v5, retrieval dashboard | C-17 | hit@3 is 0.95 or more, MRR is reported, and hybrid does at least as well as dense-only |
| **0.5** | 7 | Procedures (refund, exchange, status), human approvals, secure actions, audit log, auth, thread ownership | C-01, C-02, C-04 | IDOR tests fail closed, a refund over Rs 5,000 always pauses, and submitting twice only refunds once |
| **0.6** | 8 | Postgres checkpointer and store, profile memory, orders MCP server over HTTP | C-11, C-12 (memory) | Two API workers share memory, and a deletion request wipes that customer's memory |
| **0.7** | 8 | Specialists (kept only if the evals improve), SSE streaming, web widget | none | A working demo in the browser, with first token under 2 s (p95) locally |
| **0.8** | 11 | Error analysis turned into new test cases, calibrated judges | C-09c | The judges agree with human labels (κ of 0.6 or more) |
| **0.9** | 11 | 100 simulations, the guardrail stack, red-team fixes | C-15 | Resolution of 70% or more, leaks = 0, wrong actions = 0 |
| **1.0** | 12 | Docker deploy, rate limits, tenants with RLS, cost cut by 40%, a voice or proactive add-on | C-05, C-16 | A deployed URL, a runbook, a security report, and Demo Day |

---

## 7. Security controls

These are the risks from the OWASP Top 10 for Agentic Applications that matter most for Clause, and how we handle each one.

| Risk | How Clause handles it |
|---|---|
| ASI01 Agent goal hijack | Handbook text and tool output are marked as data, not instructions. There's an input guard, and procedures keep the critical steps in code. |
| ASI02 Tool misuse | Typed tools, limited output, limits on each action, and a policy check in code before every action |
| ASI03 Identity and privilege abuse | Identity comes from the JWT through `ToolRuntime`. Ownership is checked in SQL, every thread has an owner, and the agent's database role only has the permissions it needs. |
| ASI06 Memory and context poisoning | Memories are written only by an extraction step that validates them. Customers can see their memory and ask us to delete it. |
| ASI08 Cascading failures | Call limits, timeouts, retries with backoff, a fallback model, and handoff to a human |
| ASI09 Human-agent trust exploitation | A human approves anything above a threshold, it's always clear the customer is talking to an AI, and there are no fake confirmations (C-02) |
| Data leakage (not one of the ten, but just as important) | The `audience` filter in SQL, leak canaries in the evals, and PII redacted in traces |

## 8. Definition of done (for every PR)

A pull request is only done when:

1. `ruff`, `mypy` and `pytest` all pass, including the tests in `tests/security/`.
2. The evals show no drop in resolution, groundedness or hit@k, and leaks and wrong actions are both still at 0.
3. Any new behaviour has a trace you can link to in the PR.
4. New settings are documented in `.env.example`, and every schema change comes with an Alembic migration.
5. The README, AGENTS.md and the related ADR are all updated.
