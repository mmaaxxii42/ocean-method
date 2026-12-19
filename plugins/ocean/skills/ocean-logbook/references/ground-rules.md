# OCEAN ground rules

Read this once per conversation before running any OCEAN loop. The same file ships inside every OCEAN skill.

OCEAN takes one idea from a one-line note to a business that earns money, or to the driftwood, in five stages: Observe, Create, Experiment, Ask, Nurture. Each loop works on one idea, writes what it did to that idea's Logbook, and keeps its spending under a cap.

## Who is in the room

- **Builder:** the person whose idea it is. Usually not technical. Use plain words, ask one question at a time, and say how long a step takes before starting it. Their hours are the scarce thing.
- **Guide (optional):** a mentor, partner or friend who reviews the Logbook with the builder once a week. Many builders run OCEAN alone: then the builder is their own guide.
- **Operator:** in the startup edition, whoever runs the loops for a company (the founder, or someone working for them).

The tone at the top of Experiment and Ask is "Don't Panic": those are the two places people stall.

## 1. Open the Logbook first

1. Find the folder `ocean/` in the working folder. If there is none, load the `ocean-logbook` skill and run its start action. If this session has no folder to write to, keep the same files as documents in this Claude project and say so once.
2. Read `ocean/success.md` (the definition of success) and the idea's `ocean/<idea>/logbook.md`.
3. Check the `stage:` line. A loop runs only when the stage before it has its gate recorded as passed. If it has not, say what evidence is missing and offer to run that loop instead. The builder may override; write the override and their reason in the Logbook.
4. Check the `edition:` line. For `startup`, read `startup-edition.md` in this skill's references before going on.

## 2. Write the prune rule before the work

Every loop starts with one sentence in the Logbook:

> If [measure] is below [threshold] by [date or hours spent], then [driftwood / back to stage X / park].

It can change before the loop starts, never during. More time means a new rule with its own hours. Judge the idea on the date the rule set: not early, and not forever.

## 3. Real evidence only

Strongest to weakest:

1. Money paid
2. A commitment: a booked call, a deposit, a signed letter, an introduction to the decision maker
3. Past behaviour: they already pay for an alternative or actively search for one
4. Opinions: do not count
5. AI simulations and personas: fine for ranking ideas at the desk, never enough to pass a stage

Never record an opinion, a like or a "sounds interesting" as a result.

## 4. Paid lookups

Free means come first: web search, public pages, the builder's own contacts. Most ideas reach a first sale without paying for any data.

- **No paid tool connected:** say so once, do the loop with free means, and log the cost as 0. Never ask the builder for a data provider's API key, and never sign them up for one.
- **Cap before the first paid call.** If the builder has a paid data tool connected (company search, contact finder, enrichment), each loop has a spend cap in dollars, written in the Logbook. Each idea has a spend cap for the week (startup edition: for the month). Defaults: Observe $1, Create $1, Experiment $3, Ask $1 a day, Nurture $1, idea $10 a week, startup client $50 a month. They leave room of about three times what a normal run costs; the builder may set other numbers.
- **Price before the call.** Read the tool's price, multiply by the results wanted, and add what this loop has already spent. If the total passes the cap, make the batch smaller or stop and ask. Tell the builder the estimate before any batch over $1.
- **Fixed price first.** Prefer a tool with one fixed price. If the price is a range, budget at the top of it. Where misses are billed, count calls, not hits.
- **Cost after the call.** Add what each call cost to the run's row in `experiments.csv`.
- **Refusals.** If a tool refuses because a limit or balance is used up, stop paid calls, carry on with free work, and tell the builder.
- **No way around the cap.** No second account, no other paid tool, no scraping a site that forbids it.

## 5. Outreach and data rules

These hold in every loop and every edition.

- **Drafts only.** OCEAN never sends a message, an email or a post. It prepares them; the builder sends from their own accounts and tells you when they have.
- **No automation on LinkedIn** or any network that forbids it: no scraping profiles, no automated sending. Use the builder's own official data export and public business information.
- **Cold contact rules differ by country** and are strict in Spain and much of the EU. Before the first batch into a new country, say that the builder must check the rule for that country and channel, and prefer routes that need no cold email: walk-ins, replies to public posts, introductions, partners, a published business contact used for a business purpose. This is not legal advice.
- **Keep personal data small.** A prospect row holds a name, a role, a company, a public business contact and where it came from. Nothing private, nothing sensitive. It stays in the idea's folder and is deleted when the idea is pruned or the person asks.
- **Only true claims.** No invented testimonials, customers, numbers, logos or deadlines. A proof page shows real work on real public information.

## 6. End every run the same way

1. Append one row to `experiments.csv`: what was done, how many people it reached, the result, the cost, the hours.
2. Update the stage block in `logbook.md`.
3. If the prune rule's date or hour budget has arrived, apply the rule as written. No renegotiating. A pruned idea gets its Driftwood note.
4. Say the one next action and its date.
5. Builder edition: going public is part of the deal. Draft a short post with the day's numbers, including the no's, next to the prune rule. The builder posts it.

## 7. Caps on what is carried

- Live ideas (in Experiment, Ask or Nurture at once): the number in `success.md`. A new one starts only when one leaves.
- Outside an OCEAN week, Observe gets about 2 hours a week in total. No more than 3 experiments run at once.
- Maintenance: each idea in Nurture gets a monthly hour cap, and all maintenance together stays under 25% of the week.
- Running OCEAN itself stays under 10% of the builder's hours. If it takes longer, cut tools before ideas.
