---
name: ocean-logbook
description: "This skill should be used when the user says \"start my OCEAN week\", \"set up OCEAN\", \"open the Logbook\", \"new Logbook for my idea\", \"log this experiment\", \"how much have I spent\", \"weekly OCEAN review\", \"monthly OCEAN review\", \"brief me for the guide call\", \"send this idea to the driftwood\", \"add a line to the shared record\". It keeps the record every other OCEAN loop writes to: the definition of success, one Logbook per idea, every experiment with its cost and result, spending, and the shared record of first sales.\n"
metadata:
  version: "0.2.0"
---

# OCEAN Logbook

Keep the record. Every idea that survives Observe gets a Logbook: one record that travels with it to Nurture or to the driftwood. Like a ship's log, it holds where the idea started, every reading along the way, and where it ended.

Read `references/ground-rules.md` first if it has not been read in this conversation.

Pick the action from what the user asked.

## Start

Use when there is no `ocean/` folder yet.

1. Ask where OCEAN should live. Default: a folder named `ocean` in the working folder. With no folder available, keep the same files as documents in this Claude project.
2. Create `ocean/success.md` from `templates/success.md`. Fill it with the builder, one field at a time, in about 15 minutes. Every later number is worked back from it, so do not skip a field: write "not sure yet" and a date to revisit.
3. Work out net money per hour: monthly floor ÷ hours worked a month. Say the number plainly. It is the bar every idea is screened against.
4. Create empty `ocean/ideas.md`, `ocean/driftwood.md` and `ocean/shared-record.csv` (header row from `references/shared-record.md`).
5. Ask which edition applies: `builder` (one person, one new idea, one week) or `startup` (a seed-stage B2B company with a product, founder-led sales).
6. Ask whether they have a paid data tool connected (company or contact search). If not, the loops run on free means and log cost 0.
7. Say the next step: `ocean-observe`.

## New Logbook

Use when an idea passes the Observe screen, or a startup client starts.

1. Make a short folder name from the idea: lowercase, hyphens, no spaces.
2. Create `ocean/<idea>/logbook.md` from `templates/logbook.md` and the four CSV files with the header rows in `references/formats.md`. If Observe has already written `ocean/<idea>/<idea>-observe.md` (the research file, named after the folder, never plain `observe.md`), keep it there and use the same folder name.
3. Fill the header: one line (problem, who has it, why now), edition, start date, hour budget, spend cap, stage `observe`, next prune date. For a startup client, read `references/startup-edition.md` first: the rhythm is a month and the spend cap is monthly.
4. Check the cap on live ideas in `success.md`. If the idea would break it once it reaches Experiment, say which live idea has to leave first, and when its prune date is.

## Record

Use when the user reports something that happened outside a loop: a reply, a sale, hours worked, money spent.

1. Append a row to `experiments.csv`, or update the matching row in `prospects.csv` or `asks.csv`. Formats: `references/formats.md`.
2. A result is only what the evidence rules allow: paid, commitment, past behaviour. Log an opinion as a note, never as a result.
3. Never rewrite an old row to make a result look better. Add a new row.

## Spend

1. Sum `cost_usd` in `experiments.csv`: this loop, this week, this idea.
2. Report three numbers: spent this week, the week's cap, what is left. Then the cost of the single most expensive run.
3. Say when something looks wrong: a run that cost more than its cap, or spend with no result row.

## Review

**Weekly, 30 minutes.** For each live idea:

- One number, written in its Logbook and in `weekly.csv`
- Hours used against the budget
- Any prune rule hit? Apply it as written
- One next action for the coming week

**Monthly, 1 hour.**

- Compare what each experiment predicted with what happened; adjust the thresholds for next time
- Check `driftwood.md` for parked ideas whose reopen date has arrived
- Re-read `success.md`: has anything changed?
- Every quarter: update the list of the builder's strengths

OCEAN's own prune rule: if the system has not changed at least one real decision within its first month, simplify it before adding anything.

## Call brief

Use before a guide call. One screen, from the files, so the call is spent deciding rather than catching up:

1. The idea in one line, its stage, and the day of the week it is on.
2. The prune rule now in force, its date, and where the measure stands against the threshold.
3. The numbers so far: reached, asks, commitments, paid, revenue, hours, money spent.
4. What is stuck, in the builder's words if they said it.
5. The one decision the call has to make.

Do not soften the numbers. If the rule is going to be missed, say so first.

## Driftwood

Use when a prune rule sends an idea out, or the builder parks one.

1. Set `stage: driftwood` (or `parked`, with a reopen date) in the Logbook.
2. Write the two lines, the day it is pruned, with the builder:

   > So long, [idea]. Thanks for teaching me [lesson].
   > You stopped because [reason]. Next time I will [change].

3. Copy both lines to `ocean/driftwood.md` with the date.
4. Remove the people: delete the idea's `prospects.csv`, or empty it if the file cannot be deleted, and take its proof pages offline. The people in it did not sign up to be kept.
5. Say what the lesson changes for the next idea in Observe.

## Shared record

Use on a first sale, or when the user asks what worked for others.

- **Add:** write the line in the builder's `ocean/shared-record.csv` using the columns in `references/shared-record.md`. Show the builder the one line and ask whether they want to share it publicly.
- **Read:** open `references/shared-record.md`, filter by business kind and price band, and report what the matching rows show. Say how many rows that is.

## References

- `references/ground-rules.md`: the rules every loop follows
- `references/formats.md`: every file and column
- `references/startup-edition.md`: what changes for a startup client
- `references/shared-record.md`: the first-sale record and its columns
- `templates/success.md`, `templates/logbook.md`: blank files to copy
