# Client-Ready Playbook: Questions, Scoping and Delivery for Custom AI Agents

This playbook is for freelancers, agencies and founders who build agents for clients, at home or abroad. Most AI projects that fail go wrong at the **scoping** stage, not in the code. The questions below help you find the real problem, the real data and the real risks before you write any code.

---

## 1. The discovery call (45–60 minutes)

Listen 70% of the time and talk 30%. Write your notes in the client's own words, because they'll end up in your proposal.

### A. The business problem
1. What problem are we solving, and what does it cost you today in hours, money or lost customers?
2. Who does this work today? How many people, and how long does each case take?
3. What does "solved" look like? How would you know, 3 months from now, that this worked?
4. Which **one** number matters most to you: resolution rate, response time, cost per ticket, revenue or CSAT?
5. What have you already tried (chatbots, FAQs, outsourcing)? Why didn't it work?
6. Who signs off on the project, and who will use it every day?

### B. Users and channels
7. Who will talk to the agent: customers, employees or partners?
8. Which channels: website chat, WhatsApp, email, phone, Slack, or an internal tool?
9. Which languages and scripts (English, Urdu, Roman Urdu, Arabic…)? Any regional dialects?
10. How much volume? Messages per day, peak hours, and seasonal spikes (Eid, 11.11, Black Friday)?

### C. Knowledge and data
11. Where does the knowledge live: a help center, PDFs, Google Drive, Notion, Confluence, an ERP? Can we get a sample this week?
12. How often does it change, and who keeps it up to date?
13. Is anything confidential or staff-only mixed in with it?
14. Do you have past tickets or chat logs (anonymized) that we can use to build test sets?

### D. Actions and systems
15. Should the agent only **answer** questions, or also **do** things (look up orders, issue refunds, book appointments, update the CRM)?
16. Which systems hold that data (Shopify, WooCommerce, Salesforce, Zendesk, your own database)? Is there an API? Who owns the credentials?
17. Which actions can't be undone, or involve money? What limits apply? For example, refunds under Rs 5,000 could be automatic, with a person approving anything above that.
18. How do you check a customer's identity today?

### E. Rules, risk and compliance
19. What must the agent **never** say or do?
20. When must it hand the conversation to a person, and how (inbox, phone, ticket)?
21. Are there any regulations: data protection laws, PCI for card data, health or financial rules, or data residency (data that must stay in the country)?
22. Can customer data be sent to a third-party model API, or do the models have to run in your own cloud or on your own servers?
23. What would be a disaster if it went wrong in public?

### F. Success, budget and timeline
24. What deadline are we working toward, and why that date?
25. What budget have you planned, both for building it and for the monthly running costs?
26. Who on your side can test it every week and label examples?
27. How will we decide when to go from the pilot to a full rollout?

### Red flags (slow down, or say no)
- "Just make it like ChatGPT for our business", with no clear task or metric
- No access to real data or systems until after the contract is signed
- An agent that moves money entirely on its own from day one, with no human approval
- "It must be 100% accurate" (offer a design with a person in the loop and an agreed error budget instead)
- The decision-maker isn't on the call, and your contact can't describe the workflow

---

## 2. Turning the answers into a scope

**Pick the simplest kind of agent that does the job:**

| If the client needs… | Build | Example |
|---|---|---|
| Answers from documents | Grounded chat (RAG) | A policy FAQ bot |
| Answers plus lookups | An agent with read-only tools | An order-status assistant |
| Multi-step actions with rules | Procedures with human approval | Refunds, bookings, claims |
| Work done in the background | A proactive agent (cron jobs, webhooks) | Delay alerts, lead follow-up |
| Phone conversations | A voice agent on the same core | A clinic appointment line |
| Work on code or files | A coding or work agent in a sandbox | An internal developer assistant |

**Write the acceptance criteria as evals, never as adjectives:**

> ✗ "The bot should be accurate and friendly."
>
> ✓ "On a 150-case test set built from your anonymized tickets: at least 80% correct resolution, 0 refunds that break the policy, 0 leaks of staff-only content, a p95 first response under 3 seconds, and a judged tone score of at least 4 out of 5. On 30 simulated multi-turn conversations: at least 70% resolved."

---

## 3. Pricing models

| Model | Works well when | Watch out for |
|---|---|---|
| **Fixed-price pilot** (2–6 weeks) | It's your first project with a new client | Keep the scope tight, with written acceptance criteria |
| **Build fee + monthly retainer** | There's ongoing improvement, monitoring and content updates | Spell out what the retainer includes |
| **Per resolution or outcome** | You control the quality and the volume is predictable (Fin prices this way) | Agree on how a "resolution" is counted |
| **Per seat or per user** | Internal assistants | The link to value is weak |
| **Hourly** | The work is still unclear exploration | Clients fear open-ended costs, so put a cap on it |

**Always show the running costs separately:** model API usage, hosting, the database and tracing. Estimate them from your eval runs (cost per conversation × monthly volume), and add a margin for growth.

---

## 4. Proposal outline (2–4 pages)

1. **The problem, in the client's own words,** and what it costs them today
2. **The proposed solution:** what the agent will and won't do, and on which channels
3. **How it works:** one architecture diagram, without walls of jargon
4. **Safety and data handling:** where the data goes, identity checks, human approval, logs and deletion
5. **Success criteria:** the eval targets from section 2
6. **The plan:** milestones (discovery → prototype on real data → eval report → pilot → rollout)
7. **Price and running costs**
8. **What we need from you:** access to the data, a tester, and a 30-minute review every week
9. **Risks, and how we'll manage them**

---

## 5. During delivery

- **Week 1: real data, rough prototype.** Show it working on *their* documents and messages, not on a demo dataset.
- **Every week: a short eval report.** The score, what failed, and what you'll fix next. Clients trust numbers and honesty.
- **Shadow mode first:** the agent writes drafts and people send them. Measure how often they agree before you go live.
- **A staged rollout:** 10% of traffic, then 50%, then 100%, with a kill switch.
- **Monitoring:** traces, cost per conversation, escalation rate, and a sample of conversations reviewed every week.

## 6. Security questions you should be able to answer

| The client asks | Your answer should cover |
|---|---|
| Where is our data stored and processed? | The database region, the model provider and its region, and how long data is kept |
| Is our data used to train models? | The provider's terms, and any enterprise or zero-retention settings that are available |
| How do you stop the bot leaking other customers' data? | Identity from the session, ownership checks in SQL, access filters in retrieval, and leak tests in the evals |
| How do you handle prompt injection? | Untrusted content treated as data, tool permissions, human approval for risky actions, and red-team results |
| What happens when it gets something wrong? | The handoff path, the audit log, the correction process, and a regression test in the evals for every incident |
| Can we delete a customer's data? | A documented process that deletes messages, memory and traces within an agreed time |

## 7. Handover checklist

- [ ] A repository with a README, AGENTS.md, a runbook and the architecture decisions
- [ ] An eval suite the client can run themselves, with the latest report
- [ ] Dashboards for volume, resolution, cost and escalations
- [ ] Credentials handed over, and your own access removed or reduced as agreed
- [ ] An incident process: who to call, and how to switch the agent off in one click
- [ ] A training session for the client's team (30–60 minutes, recorded)

## 8. Handling common objections

| Objection | How to respond |
|---|---|
| "AI makes things up." | "That's why we only let it answer from your documents, it shows its sources, and we measure it on your real tickets before launch. Here's last week's report." |
| "It's too expensive." | "Here's the cost per resolved conversation compared with what each ticket costs you now, and the size of pilot that would prove it." |
| "Our customers want to talk to people." | "They still can. The agent hands over with a summary, so your team picks up where it left off, and they only spend time on the cases that need them." |
| "What if it gives a wrong refund?" | "The refund rules are written in code, not left to the model's opinion, and anything above your limit waits for a person. Every action is logged." |
