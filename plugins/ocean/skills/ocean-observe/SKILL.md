---
name: ocean-observe
description: "This skill should be used when the user says \"run Observe\", \"OCEAN Observe\", \"screen my ideas\", \"is this idea worth my time\", \"find demand for my idea\", \"research this idea the OCEAN way\", or starts day one of an OCEAN week. It is the demand finder: it captures ideas in one line, screens each in ten minutes against the builder's definition of success, then researches the survivors for the problem in buyers' own words, proof that someone already pays for a fix, and a place to reach buyers. For a startup client it finds which segment is in the market right now.\n"
metadata:
  version: "0.2.0"
---

# Observe: the demand finder

**Question:** is this a real problem worth an hour of the builder's time?

Most builders fail by answering a question nobody asked. Most ideas should stop here; that is the system working.

Read `references/ground-rules.md` first, and `references/startup-edition.md` when the edition is `startup` (its Observe section replaces steps 1 to 3 below).

**Time:** about a day in an OCEAN week. Capture 30 minutes, screen 10 minutes an idea, research 1 to 2 hours an idea, mostly the agent.
**Spend cap:** $1 unless the Logbook says otherwise.

## 1. Capture

Write every idea in one line in `ocean/ideas.md`: the problem, who has it, why now.

- If the builder brings a single idea, ask for two more versions of it: a different buyer, or a different way of packaging it. One idea cannot be compared with anything.
- Good sources when they are stuck: news that creates new problems, their own frustrations, a business worth copying for another market, complaints they keep hearing.

## 2. Screen, 10 minutes each

Score each line against `ocean/success.md`. Show the result as one table.

| Check | How |
| --- | --- |
| Hard criteria | Every "off-limits", "people" and "hours" line in the definition of success. One fail ends it |
| Money math | Customers needed = monthly floor ÷ (price per month × share kept). Is that number reachable by one person? |
| Strength | Which of the builder's listed strengths it uses. None is a warning, not a fail |
| Autopilot | Could it one day run with few hours: high, medium, low |
| Why now | One sentence. If there is none, park it |

Verdict for each: **pass**, **driftwood** (fails a hard criterion or the math), or **parked** with a reopen date (only the timing is wrong). Expect about 1 in 5 to pass. Write the verdict and a one-line reason next to the idea in `ideas.md`.

Do the money math out loud with real numbers. Example: a $12-a-year product needs about 16,700 paying customers to reach a $10,000 floor at 60% kept; a $2,000 deal needs 8 to 9 a month.

## 3. Research the ones that passed

Write the research for each idea to `ocean/<idea>/<idea>-observe.md`, where `<idea>` is the idea's short folder name (lowercase, hyphens, no spaces, the same name `ocean-logbook` uses for its Logbook). Example: `ocean/safeforagents/safeforagents-observe.md`. Never name it plain `observe.md`. Create the folder if it does not exist yet.

Three findings, each with links. Use web search first: it is free. Use a paid lookup only where free search cannot reach, and price it before making it.

1. **The problem in buyers' own words.** At least 5 short quotes with links: reviews, forums, public posts, job adverts, complaints. Quote a few words and link; do not paste long passages. No quotes after an honest search is a finding: say so.
2. **Who already pays for a fix.** At least 3 alternatives with their prices. Someone charging is the proof that people pay. Note what none of them does.
3. **Where buyers gather, and how many are reachable.** A place, a list or a route, with a count, and the hours or days when buyers can be reached.

Then read `references/shared-record.md`: if similar businesses are in it, put the channels that brought them a first sale at the top of finding 3, and say how many rows that rests on.

The builder reads the quotes themselves. Do not summarise them away.

## 4. The gate

An idea moves on when all three are in its Logbook:

- the problem in buyers' words
- proof that someone already pays for a fix
- a place to reach buyers

When it does:

1. Load `ocean-logbook` and create the idea's Logbook in the same `ocean/<idea>/` folder. Fill the Observe block, including one red flag: the strongest reason this could fail, and link the full research in `<idea>-observe.md`.
2. Write two prune rules with the builder, now, before the next stage: the hour budget for Create (for example 8 hours), and the Experiment rule with its date. Size the Experiment rule to the price:

   | Price per sale | Proof needed in Experiment |
   | --- | --- |
   | €1,000 or more | 1 to 2 paid pilots or presales |
   | €50 to €1,000 | 5 to 10 paying customers |
   | Under €50 | A conversion rate on enough traffic to expect about 10 sales (a 2% target needs about 500 visitors) |

3. Set `stage: create`.

## 5. Prune

- Fails a hard criterion, or no reachable buyer: driftwood. Write its two lines with `ocean-logbook`.
- Only the timing is wrong: park it with a reopen date.
- What a pruned idea taught goes into the next screen. Say what it changes.

## 6. Close the run

Follow "End every run the same way" in the ground rules. For Observe the public post is the commitment: what the builder is building this week and the rule they will be judged by.
