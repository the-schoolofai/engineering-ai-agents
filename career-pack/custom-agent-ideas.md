# 30 Custom AI Agent Ideas You Can Build After This Course

Every idea here reuses something you build in class: the **Clause** core (support, RAG, procedures, memory, human approval), the **SAI Code** core (a secure work agent with tools and a sandbox), or both. You can use them for portfolio projects, client work or a startup.

**Difficulty:** ● a weekend · ●● 2–4 weeks · ●●● a serious product

**Shape:** RAG = grounded answers · Tools = lookups and actions · Proc = procedures with approval · Pro = proactive (runs on a schedule, or when something happens) · Voice · Work = a work agent in a sandbox · Phys = physical AI

---

## A. Customer support and sales (the Clause family)

| # | Agent | Who pays | What it does | Shape | Diff. | First metric |
|---:|---|---|---|---|:-:|---|
| 1 | **WhatsApp shop assistant** | Small online shops | Answers questions about policies, order status and cash on delivery, in Urdu, Roman Urdu and English, on WhatsApp | RAG, Tools | ●● | Resolution rate |
| 2 | **Returns and refunds desk** | E-commerce brands | Runs the refund and exchange procedure, with photo evidence, identity checks and approval limits | Proc | ●●● | Wrong-refund rate = 0 |
| 3 | **Clinic appointment agent** | Clinics, labs | Books, moves and cancels appointments, sends reminders, and passes medical questions to staff | Tools, Voice, Pro | ●● | No-show rate |
| 4 | **Admissions helper** | Universities, schools, academies | Answers questions about fees, deadlines and eligibility from the prospectus, and collects leads | RAG, Tools | ● | Lead conversion |
| 5 | **Real-estate lead qualifier** | Agencies | Qualifies buyers (budget, area, timeline), books viewings and keeps the CRM in sync | Tools, Pro | ●● | Qualified leads per week |
| 6 | **SaaS onboarding guide** | Software companies | An agent inside the app that answers questions from the docs and does setup steps through the product's API | RAG, Tools | ●● | Time to first value |
| 7 | **Restaurant ordering line** | Restaurants, cloud kitchens | Takes orders by voice or chat, suggests extras, confirms the address and sends the order to the kitchen system | Voice, Tools | ●● | Order accuracy |
| 8 | **Insurance claims intake** | Insurers, brokers | Collects claim details and documents, checks the policy's coverage rules and routes the claim to an adjuster | Proc | ●●● | Intake time |
| 9 | **Telecom troubleshooting agent** | ISPs, telcos | Walks customers through diagnostics (like the telecom domain in τ²-bench) and opens tickets with the logs | Proc, Tools | ●●● | Tickets avoided |
| 10 | **Support Copilot for human agents** | Any support team | Drafts replies with sources inside the helpdesk, and a person edits and sends them | RAG | ● | Handle time |

## B. Work and coding agents (the SAI Code family)

| # | Agent | Who pays | What it does | Shape | Diff. | First metric |
|---:|---|---|---|---|:-:|---|
| 11 | **CI fix-the-test bot** | Dev teams | When CI fails, it proposes a fix as a pull request, using a token with only the permissions it needs | Work | ●● | Fix PRs merged |
| 12 | **PR reviewer for house rules** | Dev teams | Reviews PRs against the team's own checklist (written as Agent Skills) and flags security issues | Work | ●● | Issues caught before merge |
| 13 | **Legacy code explainer** | Agencies that inherit code | Maps out an unfamiliar repo, writes architecture docs and an AGENTS.md, and answers questions about it | Work, RAG | ●● | Onboarding days saved |
| 14 | **Test-writing agent** | Teams with low test coverage | Writes tests for modules that have none, runs them in a sandbox and opens PRs | Work | ●● | Coverage gained |
| 15 | **Data-cleaning agent** | Analysts, NGOs | Cleans up messy spreadsheets and CSVs with scripts in a sandbox, and explains every change | Work | ● | Hours saved |
| 16 | **Infra runbook agent** | Ops teams | Diagnoses alerts by running *read-only* commands from approved runbooks, and suggests fixes | Work, Pro | ●●● | Time to diagnose |

## C. Back office and operations

| # | Agent | Who pays | What it does | Shape | Diff. | First metric |
|---:|---|---|---|---|:-:|---|
| 17 | **Invoice and receipt extractor** | SMEs, accountants | Reads invoices and receipts, copies the fields into the accounting system and flags anything unusual | Tools | ●● | Extraction accuracy |
| 18 | **Tax-filing assistant** | Freelancers, salaried staff | Explains the filing steps and deadlines from official guides and prepares a checklist. A person does the actual filing. | RAG | ●● | Completed checklists |
| 19 | **Procurement quote comparer** | Companies buying supplies | Collects vendor quotes by email, compares them and drafts a recommendation for someone to approve | Tools, Proc | ●● | Cost saved |
| 20 | **HR policy agent** | Mid-size companies | Answers questions about leave, payroll and policies, with access based on each person's role, and routes sensitive questions to HR | RAG | ● | HR tickets avoided |
| 21 | **Contract clause checker** | Legal and sales teams | Compares contracts with a playbook and highlights risky clauses, with citations | RAG | ●● | Review time |

## D. Proactive and ambient agents

| # | Agent | Who pays | What it does | Shape | Diff. | First metric |
|---:|---|---|---|---|:-:|---|
| 22 | **"Your order is late" agent** | E-commerce | Watches courier data and messages customers before they ask, with a new ETA or an offer | Pro | ●● | Fewer "where is my order?" tickets |
| 23 | **Lead follow-up agent** | Sales teams | Follows up on stale leads with personal messages and books calls, with limits so it never spams | Pro, Tools | ●● | Reply rate |
| 24 | **Competitor price watcher** | Retailers | Tracks competitors' listed prices and sends a weekly summary with suggested actions | Pro | ● | Alerts acted on |
| 25 | **Research digest agent** | Teams, founders | Reads chosen sources every day and sends a 5-point digest with links | Pro, RAG | ● | Weekly readers |

## E. Voice and physical AI

| # | Agent | Who pays | What it does | Shape | Diff. | First metric |
|---:|---|---|---|---|:-:|---|
| 26 | **Urdu voice receptionist** | Clinics, offices | Answers calls in Urdu and English, books appointments, routes calls and sends SMS confirmations | Voice, Tools | ●●● | Calls handled |
| 27 | **Farmer advisory line** | Agri-input companies, NGOs | Answers questions about crops and weather by voice, using vetted guides, and passes hard ones to experts | Voice, RAG | ●●● | Questions answered correctly |
| 28 | **Classroom robot tutor** | Schools, STEM clubs | A robot like Reachy Mini or Microduck that quizzes students and reacts to their answers | Phys, Voice | ●●● | Engagement time |
| 29 | **Warehouse picking assistant** | Small warehouses | Gives voice guidance, plus a camera check that the right item was picked | Voice, Phys | ●●● | Fewer picking errors |
| 30 | **Store shelf auditor** | Retail brands | Takes photos of shelves, uses computer vision to read them, and produces an out-of-stock and planogram report | Phys, Tools | ●● | Audit time |

---

## Three deep dives (plans ready for your portfolio)

### Idea 1: WhatsApp shop assistant (the quickest way to a paying client)
- **What you reuse:** Clause 0.5 or later (RAG, order tools, procedures, handoff).
- **What's new:** a channel adapter for the WhatsApp Business API, media handling (voice notes go through speech-to-text), and opt-in and privacy messages.
- **Risks:** checking who the customer is on WhatsApp (match the phone number to the one on the order, and require an OTP before any action), and WhatsApp's own rules for message templates.
- **Evals:** 100 real anonymized chats, 30 simulations in Roman Urdu, a leak set and a wrong-refund set.
- **Pricing idea:** a setup fee plus a monthly fee per 1,000 conversations, with a resolution-rate target.

### Idea 11: CI fix-the-test bot (the best SAI Code portfolio piece)
- **What you reuse:** SAI Code 0.6's headless mode, sandbox and policy engine.
- **What's new:** a GitHub Action, tightly scoped permissions, and a PR template that shows the agent's reasoning and the test evidence. Run the agent itself with a read-only token. Then let a separate step with `contents: write` and `pull-requests: write` push the fix branch and open the PR, and use branch protection so the bot can never push to `main`.
- **Risks:** untrusted PR content (prompt injection from forks, so never run it on forks with secrets available), secrets in CI, and runaway cost (set a budget for each run).
- **Evals:** 20 seeded failing tests across 3 repos, pass^3, and zero unsafe actions.

### Idea 22: "Your order is late" agent (getting in first beats waiting to be asked)
- **What you reuse:** Clause's tools, its memory (each customer's preferred language and channel) and its procedures (the compensation rules).
- **What's new:** a scheduler or courier webhooks, a classifier that spots delays, rate limits for each customer, and quiet hours.
- **Risks:** spamming customers and giving wrong ETAs. Start in "draft for approval" mode.
- **Metric:** fewer "where is my order?" tickets, and better CSAT for delayed orders.

---

## How to choose your idea

1. **Pick a user you can talk to this week.** Your cousin's shop beats a "global platform".
2. **Pick one metric** that the user already cares about.
3. **Start read-only.** Answers and lookups come first, and actions only after the evals pass.
4. **Build the eval set before the agent.** Twenty real examples are worth more than a perfect prompt.
5. **Ship in public.** A weekly post with real numbers attracts clients and employers.
