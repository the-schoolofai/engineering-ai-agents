# Day 1 - Meet Your Agents

Engineering AI Agents | Week 1 | Session 1 of 60

Keep [lecture.html](lecture.html) open while you read. It has the interactive parts: the AI map, the agent loop simulator, a Python playground, and the quiz.

| Time | What we do |
|---:|---|
| 0:00 | Two stories to start |
| 0:15 | The AI family tree |
| 0:35 | How an LLM works (in one picture) |
| 0:50 | What makes something an agent? |
| 1:05 | Meet your two products: Clause and SAI Code |
| 1:15 | Python Power-Up: your first bot |
| 1:30 | Lab (set up, run, break the bot) |
| 2:45 | Knowledge check and career corner |

By the end of today, you should be able to:

1. Explain AI → Machine Learning → Deep Learning → Generative AI → Agents, with one everyday example for each.
2. Draw the agent loop (think → act → observe), and point it out inside Fin and Claude Code.
3. Run Python on your own laptop, and explain why a keyword bot fails where an LLM succeeds.

---

## 1. Two stories to start

**Story 1: 3:07 AM in Lahore.** Ayesha ordered headphones a week ago. She can't sleep, so she opens the shop's chat and types: "Mera parcel abhi tak nahi aya, refund chahiye" (My parcel hasn't come yet, I want a refund).

Within a minute, an AI agent:

1. understands her Roman Urdu
2. asks for her order number
3. looks the order up in the shop's database, which says "shipped, arriving tomorrow" (before that, the server checks that this order really belongs to Ayesha's account)
4. reads the refund policy (electronics can be returned within 7 days)
5. replies kindly in Roman Urdu with the tracking link, and offers to connect her with a person if she still wants to cancel

Nobody at the shop was even awake. This is what Fin does for thousands of companies, and it's what you're going to build: Clause.

**Story 2: The failing test.** Bilal is a developer. He types "the checkout test is failing, fix it" and goes to make chai. While he's gone, an AI agent reads the test, runs it, reads the error, opens the right file, changes three lines, and runs the tests again. They pass. But before it ran any command, it asked Bilal for permission, and it did all its work inside a sandbox, so it couldn't touch his passwords. That's Claude Code, and you're going to build your own version: SAI Code.

> Question on the board today: what do the AIs in both stories have that a normal chatbot doesn't?
> (We'll answer it by the end of class: tools, a loop, and guardrails.)

---

## 2. The AI family tree

Think of it like Russian dolls, or circles inside circles. Each one is a smaller, more specific part of the one around it.

```mermaid
flowchart TB
    subgraph AI["Artificial Intelligence: machines doing tasks that seem to need intelligence"]
        subgraph ML["Machine Learning: learning patterns from data instead of hand-written rules"]
            subgraph DL["Deep Learning: ML with many-layer neural networks"]
                subgraph GenAI["Generative AI: models that create text, images, code, audio"]
                    AG["AI Agents: GenAI that takes actions in a loop to reach a goal"]
                end
            end
        end
    end
```

| Circle | What it means | Everyday example |
|---|---|---|
| AI | Any machine doing something that looks smart | Google Maps finding the fastest route |
| Machine Learning (ML) | The machine learns the rules from examples, instead of a person writing them | Gmail's spam filter, which learned from millions of spam emails |
| Deep Learning (DL) | Machine learning that uses big neural networks with many layers | Face unlock on your phone |
| Generative AI | Deep learning models that create new content | ChatGPT writing an email, or an image generator |
| AI Agents | Generative AI that does things: it uses tools, checks the results, and keeps going until the job is done | Fin processing a refund, or Claude Code fixing a bug |

A note on that last circle: in classic AI, "agent" means any program that senses the world around it and acts on it, including old ones with no learning at all. In this course, when we say "agent" we mean the modern kind built on an LLM. That's why it sits inside Generative AI here.

Two more words you'll hear a lot:

- Computer Vision (CV): AI that understands images and video. For example face unlock, reading a cheque, or a self-driving car spotting a pedestrian.
- Natural Language Processing (NLP): AI that understands and produces human language. For example Google Translate, spam filters and chatbots. LLMs are the most powerful NLP tools we have today.

### 75 years of AI in 10 steps

| Year | What happened | Why it matters to you |
|---|---|---|
| 1950 | Alan Turing asks, "Can machines think?" | The question that started it all |
| 1956 | The Dartmouth workshop gives the field its name: "artificial intelligence" | AI becomes its own field |
| 1997 | IBM's Deep Blue beats the world chess champion | Rules plus search can beat humans at one narrow task |
| 2012 | AlexNet wins an image recognition contest by a huge margin | Deep learning takes off, thanks to GPUs and lots of data |
| 2016 | AlphaGo beats Lee Sedol at Go | Learning beats hand-written rules |
| 2017 | Google researchers publish "Attention Is All You Need", which introduces the Transformer | It's the engine inside every LLM you'll use |
| 2022 | ChatGPT launches | About 100 million people try an LLM within two months |
| 2024 | Anthropic releases the Model Context Protocol (MCP) | A standard way to plug tools into agents |
| 2025 | Coding agents like Claude Code, and support agents like Fin 3, go mainstream | "Agent engineer" becomes a real job |
| 2026 | Agent Skills joins MCP at the Linux Foundation's Agentic AI Foundation. Open-source harnesses (pi, DeepSeek Harness, Hermes) take off. Cheap robots like Hugging Face's $399 Microduck bring AI into the physical world. | This is where you start |

---

## 3. How an LLM works, in one picture

An LLM (large language model) is a deep learning model trained on a huge amount of text to do just one thing: predict the next token.

A token is a piece of a word. `"refund"` might be 1 token, while `"Scom20261234"` might be 5. As a rough rule, 1 token is about 3/4 of an English word. Urdu usually needs more tokens per word.

```
Input:   "Customers can request a refund within 14"
Model:   which token comes next?   " days" 92%   " hours" 3%   " weeks" 2% ...
Output:  " days"
Repeat:  "Customers can request a refund within 14 days" → next token → ...
```

That's the whole trick. It's just repeated very fast, by a very big model. It leads to four facts that shape everything you'll build:

| Fact | What happens because of it | What engineers do about it |
|---|---|---|
| It predicts likely text, not true text | It can hallucinate: sound confident and still be wrong | Ground its answers in real data (RAG), and test it |
| It only knows what was in its training data | It doesn't know where Ayesha's order is | Give it tools, like a database lookup |
| It can only read a limited number of tokens at once (the context window) | It can't read everything at the same time | Context engineering: give it only what it needs for this step |
| It follows instructions written in text, from anyone | A web page or a file can trick it (prompt injection) | Guardrails, permissions and sandboxes |

**The models, as of December 2026.** Closed models, which you use through an API: Claude (Anthropic), GPT (OpenAI), Gemini (Google) and Grok (xAI). Open-weight models, which you can download and run yourself: DeepSeek, Qwen, GLM, Kimi, Gemma and Mistral. In this course you'll mostly use Gemini's free tier, plus a small Qwen model running on your own laptop with Ollama. New models come out almost every week, so always check a live leaderboard before you pick one.

---

## 4. What makes something an agent?

A chatbot talks. An agent actually does things.

> **Agent = Model + Harness**
> The model (the LLM) is the brain. The harness is everything around it: tools so it can act, a loop so it can keep going, context and memory so it can remember, and guardrails to keep it safe.

### The agent loop

```mermaid
flowchart LR
    G([Goal]) --> T[THINK<br/>LLM decides the next step]
    T -->|needs info or action| A[ACT<br/>call a tool]
    A --> O[OBSERVE<br/>read the tool result]
    O --> T
    T -->|goal reached| D([Answer / done])
```

Let's run Story 1 through the loop:

| Step | The agent thinks | The agent does | The agent sees |
|---|---|---|---|
| 1 | "She wants a refund for a late parcel. I need her order number." | Asks Ayesha | "Scom20261234" |
| 2 | "Let me check where the order is." | `get_order("Scom20261234")` | `shipped, ETA tomorrow` |
| 3 | "What's the refund rule for electronics?" | `search_handbook("electronics refund")` | "7-day refund window..." |
| 4 | "It arrives tomorrow, and she can still return it within 7 days." | Replies in Roman Urdu, with the tracking link and the option to talk to a person | Done |

And now Story 2:

| Step | The agent thinks | The agent does | The agent sees |
|---|---|---|---|
| 1 | "First, find out why the test fails." | `run("pytest tests/test_checkout.py")` (asks permission first) | `AssertionError: 2500 != 2750` |
| 2 | "The delivery fee is missing. Let me find the price code." | `read_file("shop/checkout.py")` | The code |
| 3 | "Add the Rs 250 delivery fee." | `edit_file(...)` (shows the change and asks permission) | File saved |
| 4 | "Check that the fix works." | `run("pytest")` | `all passed`, so it's done |

The loop is the same. The tools and the dangers are different.

### Is it an agent? Ask four questions

1. Does it have a goal?
2. Does it choose its own next step, instead of following one fixed script?
3. Does it use tools to read or change things in the world?
4. Does it look at the result, and keep looping until it's done?

If the answer to all four is yes, it's an agent. A spam filter: no. A chatbot that answers from memory: no (it has no tools and no loop). Fin processing a refund: yes. SAI Code fixing a test: yes.

### Workflow or agent?

Not everything should be an agent. A workflow follows steps that you wrote, the same way every time (for example: get the order, check the policy, reply). An agent decides the steps itself. Workflows are cheaper, faster and more predictable. Agents are more flexible.

Good engineers pick the simplest thing that works, and they often mix the two: fixed steps wherever things have to be predictable, and agent decisions only where it's safe to be flexible. Fin calls these mixes Procedures, and you'll build your own in Week 7.

### Levels of autonomy

| Level | Name | Example | Main risk |
|---:|---|---|---|
| 0 | Rules | `if "refund" in message:` (your bot today) | Low risk, but not smart |
| 1 | Chat | An LLM answers from its own memory | Hallucination |
| 2 | Grounded chat | An LLM answers from your documents (RAG) | It finds the wrong document |
| 3 | Agent with approvals | Clause asks a human before a big refund; SAI Code asks before running a command | Approval fatigue (people click "yes" without reading) |
| 4 | Autonomous, inside a box | SAI Code in a sandbox, or agents that act on their own on a schedule | Needs strong evals and guardrails |

---

## 5. Meet your two products

|  | Clause (like Fin) | SAI Code (like Claude Code) |
|---|---|---|
| Who uses it | A shop's customers | One developer |
| Languages | English, Urdu, Roman Urdu | English (code and terminal) |
| Tools | Search the handbook, look up orders, request refunds, hand off to a person | Read, search and edit files, run commands |
| Biggest danger | Showing one customer another customer's data, or giving a wrong refund | Running a harmful command, or leaking secrets |
| Safety it must have | Identity checks, human approval for money, no staff-only information | Permission prompts, a sandbox, no secrets in commands |
| How we measure success | Resolution rate: the % of conversations solved without a human | Task pass rate: the % of coding tasks done correctly and safely |
| Built with | LangChain + LangGraph + PostgreSQL | Our own Python harness (no framework) |
| Today | About 11% of Fin's capability checklist | About 14% of Claude Code's |
| By Week 12 | About 90% (at class scale) | About 90% (at class scale) |

Your instructor will demo both repos live. Watch for the loop: every time the agent calls a tool, say "act!" out loud.

### Six rules we'll live by

These come from a real review of these two repos.

1. "Works for an honest user" is not the same as "secure".
2. Identity belongs to the server, never to the model. The AI never decides whose order it's looking at.
3. A fake tool is a lie the model will tell. Never show the model a tool that doesn't really work.
4. String matching is not understanding. Your bot today proves it.
5. Measure what actually happened, not what you think happened.
6. Defense in depth: use many small safety layers, because any one of them can fail.

---

## 6. Python Power-Up: your first bot

Python is the main language of AI engineering, and you'll write it every day. Today we only need three ideas:

```python
# 1. A variable is a labelled box that holds a value
message = "I want a refund for my headphones"

# 2. .lower() makes text lowercase so "Refund" and "refund" match
text = message.lower()

# 3. if / elif / else makes decisions
if "refund" in text:
    print("Intent: refund")
elif "delivery" in text:
    print("Intent: delivery")
else:
    print("Intent: other")
```

Try it in the Python playground inside [lecture.html](lecture.html). You don't need to install anything, because it runs in your browser.

Then try these messages. Guess the answer before you run each one:

- `"REFUND please!!"` → ?
- `"Mera parcel abhi tak nahi aya"` → ?
- `"Your delivery guy was rude"` → ? (Is that really a delivery question?)

You've just found out why companies pay for LLMs: keywords only match spelling, not meaning.

---

## 7. Safety from day one: API keys

To use an LLM through an API, you need an API key. It's a secret password for your account, and if it leaks, strangers can spend your money.

Do:

- Keep it in an environment variable (`GEMINI_API_KEY`). Later we'll move it to a `.env` file.
- Add `.env` to your `.gitignore`, so Git never uploads it.

Don't:

- Paste it into your code, screenshots, WhatsApp groups or GitHub.
- Print it.

There are bots that scan GitHub for leaked keys all the time, and they can find yours within minutes of a push.

---

## 8. The AI Engineer job in 2026

You won't be training giant models (that costs billions of dollars). You'll be building products on top of them. That's what an AI Engineer does.

| Skill | When you learn it |
|---|---|
| Python, APIs, databases, Git | Weeks 1-3 |
| Calling LLMs, prompts, structured output | Week 3 |
| Tools and agent loops | Week 4 |
| LangChain, LangGraph, RAG, memory, MCP | Weeks 5-8 |
| Coding agents, sandboxes, security | Weeks 9-10 |
| Evals, LLM judges, simulations, guardrails | Week 11 |
| Deployment, cost, voice, robots, careers | Week 12 |

After this course there are three main paths: a job (AI engineer at a product company or an AI lab), freelancing (building custom agents for clients around the world), or a startup (an agent built for one specific industry). The career pack covers all three.

---

## 9. Recap: three things to remember

1. AI → Machine Learning → Deep Learning → Generative AI → Agents. Each one is a more specific part of the one before it.
2. An LLM predicts the next token. That's why it needs tools for facts it doesn't know, and guardrails against instructions it shouldn't follow.
3. Agent = Model + Harness (tools, loop, context, memory, guardrails). Fin and Claude Code run the same loop, with different tools and different dangers.

## Homework (about 45 minutes)

1. Finish the lab and push your repo to GitHub.
2. Watch the first 20 minutes of Andrej Karpathy's "Intro to Large Language Models" ([YouTube](https://www.youtube.com/watch?v=zjkBMFhNj_g)). Then write 3 sentences: what surprised you?
3. Add 5 new messages to `test_messages` that break the bot in new ways. Bring your best one tomorrow, and the class will vote for the trickiest.
4. Post "Day 1 of 60" on LinkedIn, with a screenshot of your bot's score.

## Want to go deeper? (optional)

- [Transformer Explainer](https://poloclub.github.io/transformer-explainer/): watch a real model predict the next token
- [Tiktokenizer](https://tiktokenizer.vercel.app/): see how your sentence gets split into tokens (try it with Urdu!)
- [Anthropic, Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents): workflows vs agents (we'll read it properly on Day 16)
- [Fin 3 announcement](https://www.intercom.com/en/blog/whats-new-with-fin-3) (where Procedures came from), [Fin 4 announcement](https://fin.ai/blog/introducing-fin-4) (the latest version), and the [Claude Code docs](https://code.claude.com/docs): the products we're learning from
