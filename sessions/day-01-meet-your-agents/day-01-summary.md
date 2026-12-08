# Day 1 Summary - Meet Your Agents

Week 1, Session 1 (of 60)

## The big idea

A chatbot talks. An agent actually does things.

Over the next 60 days you'll build two agents. Both run the same loop, but they have different tools and different risks:

- **Clause** - a customer support agent (similar to Fin)
- **SAI Code** - a coding agent (similar to Claude Code)

## 3 things to remember

1. AI is a big family. Each item in this list is a smaller, more specific part of the one above it:
   - AI
     - Machine learning
       - Deep learning
         - Generative AI
           - Agents (the LLM-powered kind we build in this course)
2. An LLM just predicts the next token, over and over. That's why it needs tools (for facts it doesn't know) and guardrails (against instructions it shouldn't follow).
3. Agent = Model + Harness. The harness is everything around the model: the tools, the loop, context and memory, and guardrails.

## The agent loop

Goal → Think → Act → Observe → repeat until the goal is done

- Think: decide what to do next
- Act: call a tool, or ask the user something
- Observe: read the result

## Clause vs SAI Code

|  | Clause (like Fin) | SAI Code (like Claude Code) |
|---|---|---|
| Who it serves | A shop's customers | One developer |
| Tools | Handbook search, order lookup, refunds, handoff to a human | Read, search and edit files, run commands |
| Worst thing that can go wrong | A customer sees someone else's data, or gets the wrong refund | It runs a harmful command or leaks a secret |
| How we measure it | Resolution rate | Task pass rate, with zero unsafe actions |

## Workflow or agent?

A workflow follows steps that you wrote. An agent picks its own steps.

Use the simplest one that does the job, and don't be afraid to mix them. Our rule of thumb: fixed steps wherever it has to be predictable, and agent decisions only where it's safe to be flexible.

## Our 6 rules

1. Honest-user safe is not secure.
2. Identity belongs to the server, never to the model.
3. A fake tool is a lie the model will tell.
4. String matching is not understanding.
5. Measure what actually happened.
6. Defense in depth.

We'll keep coming back to these all through the course.

## Key terms

| Term | What it means |
|---|---|
| Artificial intelligence (AI) | Machines doing tasks that normally seem to need human intelligence |
| Machine learning (ML) | Learning rules from examples, instead of writing the rules by hand |
| Deep learning | Machine learning with neural networks that have many layers |
| Computer vision (CV) | AI that understands images and video |
| Natural language processing (NLP) | AI that understands and produces human language |
| Generative AI | Models that create new text, images, audio or code |
| Large language model (LLM) | A deep learning model trained to predict the next token |
| Token | A small piece of text the model reads and writes (on average about 3/4 of an English word) |
| Context window | How many tokens the model can read at one time |
| Temperature | How random the model's word choices are |
| Hallucination | An answer that sounds confident and fluent but is false |
| Tool / function calling | The model asks the harness to run a function, then gets the result back |
| Agent | A model running in a loop, using tools to reach a goal |
| Harness | Everything around the model: tools, loop, context, memory, guardrails |
| RAG | Retrieval-augmented generation: the model answers using documents we look up for it |
| Prompt injection | Hidden instructions inside content the model reads |
| Guardrail | A check that keeps the agent safe (validation, permissions, sandbox, human approval) |
| API key | A secret password for a paid service. Never put it in your code! |

## Today's lab

Our keyword bot got 9 out of 16 right (56%). It failed on Roman Urdu, Urdu script, words it had never seen before, and a complaint that just happened to contain the word "delivery".

Keywords only match spelling, not meaning. That's why we need LLMs, and it's also why we'll keep measuring them.

## Homework

1. Push your lab repo to GitHub. Include a `.gitignore`, and double-check there are no API keys in it.
2. Watch the first 20 minutes of Andrej Karpathy's "Intro to Large Language Models" and write 3 sentences about what you learned.
3. Write 5 new messages that break the bot in ways we haven't seen yet. Bring your best one to class.
4. Post "Day 1 of 60" on LinkedIn.

## Want to go deeper?

- Andrej Karpathy, Intro to Large Language Models: https://www.youtube.com/watch?v=zjkBMFhNj_g
- Transformer Explainer (see how a transformer works, step by step): https://poloclub.github.io/transformer-explainer/
- Anthropic, Building Effective Agents: https://www.anthropic.com/engineering/building-effective-agents
- Tiktokenizer (see how text gets split into tokens): https://tiktokenizer.vercel.app

## Next class (Day 2)

Python 1: values, variables, strings, and why we never store money as a float.
