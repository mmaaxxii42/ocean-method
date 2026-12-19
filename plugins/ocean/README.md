# OCEAN toolkit for Claude

Six skills that run the [OCEAN method](../../METHOD.md) with Claude: **Observe, Create, Experiment, Ask, Nurture**, plus a Logbook. Version 0.2.0.

| Skill | Stage | What it does |
| --- | --- | --- |
| `ocean-logbook` | All | Sets up OCEAN, keeps one Logbook per idea, records every experiment with its cost and result, runs the weekly and monthly reviews, writes the Driftwood note |
| `ocean-observe` | O | The demand finder: capture ideas, screen each in 10 minutes, research the survivors for buyers' own words, proof that someone pays, and a place to reach buyers |
| `ocean-create` | C | A three-line offer, one odd thing, a one-screen page, a way to pay, a delivery checklist |
| `ocean-experiment` | E | A prospect list where every row has a reason, a personal proof page per prospect, first-contact drafts, a spend cap, a prune rule judged on its date |
| `ocean-ask` | A | Today's asks with drafts, follow-ups on their dates, the price ladder, and the search for one channel that reliably brings buyers |
| `ocean-nurture` | N | The weekly numbers, testimonials with permission, a simple referral mechanism, handing repeat work to agents, and the keep, sell or driftwood decision |

Two editions, set per idea in its Logbook:

- **builder:** one person, one new idea, one focused week to a first sale.
- **startup:** a seed-stage B2B company doing founder-led sales, on a monthly rhythm.

## Install

In Claude Code:

```
/plugin install ocean --marketplace mmaaxxii42/ocean-method
```

In the Claude app, add `dist/ocean.plugin` from the repository as a plugin.

## Start

Say **"start my OCEAN week"**. Claude sets up an `ocean` folder, writes your definition of success with you, and takes you to Observe. Then name the stage: "run Observe", "shape my offer", "build my prospect list", "today's asks", "my weekly numbers".

Everything OCEAN records is a plain file in that folder: Markdown and CSV you can open in any editor.

## What it never does

- It never sends a message, an email or a post. It drafts; you send from your own accounts.
- It never automates LinkedIn or any network that forbids it.
- It never asks for a data provider's API key. Free search comes first; any paid lookup you have connected is priced before it runs and kept under a cap.
