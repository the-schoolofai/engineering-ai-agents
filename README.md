# Engineering AI Agents

A 60-session course from The School of AI (SAI). Over 12 weeks you go from **zero**, with no Python and no AI background, to two working agents that you build, test and secure yourself, then demo live on Demo Day (Day 60).

| | **Clause** | **SAI Code** |
|---|---|---|
| What it is | A customer support agent for an online shop | A coding agent that runs in your terminal |
| Works like | [Fin](https://fin.ai) (formerly Intercom, now part of Salesforce) | [Claude Code](https://code.claude.com) by Anthropic |
| Starter repo | [the-schoolofai/clause](https://github.com/the-schoolofai/clause) | [the-schoolofai/saicode](https://github.com/the-schoolofai/saicode) |
| Track guide | [Read it](tracks/clause/README.md) or [explore the architecture](https://the-schoolofai.github.io/engineering-ai-agents/tracks/clause/clause-architecture.html) | [Read it](tracks/saicode/README.md) or [explore the architecture](https://the-schoolofai.github.io/engineering-ai-agents/tracks/saicode/saicode-architecture.html) |

## Sessions

Each session goes up here the evening before class.

| Day | Session | Lecture | Practice | Summary |
|---:|---|---|---|---|
| **1** | Meet Your Agents: the AI map, Fin vs Claude Code, and setup | [read](sessions/day-01-meet-your-agents/lecture.md) · [open](https://the-schoolofai.github.io/engineering-ai-agents/sessions/day-01-meet-your-agents/lecture.html) | [lab](sessions/day-01-meet-your-agents/lab.md) · [quiz](sessions/day-01-meet-your-agents/knowledge-check.md) | [PDF](sessions/day-01-meet-your-agents/day-01-summary.pdf) |

**What to do each day:** read the lecture, then open the interactive version with the **open** link. It works on a phone too, and you can run the Python examples right in the page. Next, do the lab in your own `ai-agents` repository, and finish with the quiz.

## The whole course

- [Interactive roadmap](https://the-schoolofai.github.io/engineering-ai-agents/00-course-plan/roadmap.html): all 60 sessions on one page. You can filter by week, track or topic.
- [Day by day](00-course-plan/04-day-by-day.md): what each session covers, with its lab and quiz topics
- [Course plan](00-course-plan/03-master-plan.md): the 12-week map, how a 3-hour session runs, and how Demo Day is marked
- [Fin vs Claude Code](00-course-plan/02-fin-vs-claude-code.md): how the two real products work, and what our agents take from each
- [Career pack](career-pack/): a reading list, interview questions, a playbook for client work, and 30 agent ideas for your portfolio

## Where your work goes

| Repository | When | What goes in it |
|---|---|---|
| `ai-agents` (yours, public) | From Day 1 | One folder per day: `day01/`, `day02/` and so on |
| `saicode` and `clause` (yours) | `saicode` from Day 20, `clause` from Day 22 | Make each one with **Use this template** on its starter repo. These two become your portfolio. |

**Never commit an API key.** Keys go in a `.env` file, and `.env` is already in `.gitignore`. If a key ever reaches GitHub, revoke it straight away, then tell your instructor. Deleting the file afterwards isn't enough, because the key stays in the Git history.

## Found a mistake?

Open an issue on this repository. Give the day number and say what you saw.
