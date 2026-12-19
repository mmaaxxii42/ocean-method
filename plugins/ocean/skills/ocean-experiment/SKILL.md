---
name: ocean-experiment
description: "This skill should be used when the user says \"run Experiment\", \"OCEAN Experiment\", \"build my prospect list\", \"make proof pages\", \"who should I contact first\", \"did my experiment pass\", or reaches days three and four of an OCEAN week. It puts the offer in front of real buyers: a prospect list where every row has a reason, a personal proof page for each prospect, first-contact drafts the builder sends by hand, a spend cap, and a prune rule judged on its date.\n"
metadata:
  version: "0.2.0"
---

# Experiment: the prospect list and the proof page

**Question:** will real people commit?

Don't Panic. An experiment that fails cleanly in two days is a good result: it saves the months.

Read `references/ground-rules.md` first, and `references/startup-edition.md` when the edition is `startup` (its Experiment section sets the size, the warm paths and the proof).

**Time:** a few hours a day over one to two weeks; two days in an OCEAN week.
**Spend cap:** $3 unless the Logbook says otherwise.
**Needs:** an idea whose Create gate is passed, and a live-idea slot (see the cap in `success.md`).

## 1. The prune rule, before anything

Read the rule written in Observe. It must have a measure, a threshold, a date and a consequence, sized to the price:

> If by [date], after contacting at least [N] [buyers], fewer than [X] have paid or committed, then back to Create once; a second miss, driftwood.

Read it back to the builder. From here it does not change.

## 2. Set the size and the cap

- Default list: 40 prospects for a builder.
- Write the spend cap in the Logbook.
- Estimate before spending: rows wanted × the price of each paid lookup. Tell the builder the estimate. With cheap fixed-price tools, 40 rows with a person, a work email and a check usually cost under $1.

## 3. Build the prospect list

Fill `prospects.csv` from the place found in Observe.

1. **Free sources first:** public listings, maps, directories, registries, the prospects' own websites.
2. **Then paid lookups,** inside the cap, for what free sources cannot give: company search, the right person's role, a published business contact.
3. **Every row needs a reason.** `why_them` holds the sign that this buyer has the problem now: something visible on their site, a review, a job advert, a public post. No reason, no row.
4. **Every row needs a route** the builder may use: a walk-in address, a public business contact, a mutual contact, a public post to reply to.
5. Remove duplicates and anyone the builder already knows well; those go straight to Ask.

Show the list. The builder picks who goes first: they know things the data does not.

## 4. Make the proof pages

A proof page is a small piece of real work for one prospect, made from their public information. It is the odd thing from Create, done for this one buyer. Read `references/proof-page.md` before making the first one.

- One for each of the first 10 to 20 prospects. Start from `assets/proof-page.html`; save as `kit/proof/<id>.html`. Three lines and a picture inside the message work too.
- At most $0.10 of paid lookups per page.
- Check every finding yourself, then with the builder. One wrong finding ends the conversation.

## 5. Draft the first contacts

One draft per prospect in `kit/drafts/<date>.md`. Read `references/first-contact.md` for the pattern.

- Open with the one real thing found about them.
- Under 80 words, in the buyer's language.
- One ask: the commitment the prune rule counts.
- Fit the route: a walk-in script, a message, a reply to a post.

The builder sends them, by hand, from their own accounts. Mark a row `sent` only when the builder says it went.

## 6. Every day while it runs

1. Ask what came back. Update `status`, `last_touch` and `next_touch` in `prospects.csv`.
2. Draft the follow-ups due today: one new fact or the proof page, never "just checking in".
3. Draft answers to replies. A question about price is a buying sign: answer it straight.
4. Append the day's row to `experiments.csv`: reached, results, revenue, cost, hours.
5. Someone who says no, or asks not to be contacted: `no` or `stop`, and nothing more is drafted for them.

To have this prepared every morning without being asked, set up the daily job: `references/daily-job.md`.

## 7. The validity check

Before a miss counts against the idea, check four things:

- **Reach:** did enough of the right people see it?
- **Clarity:** could 3 people from the target group explain the offer back after 5 seconds?
- **Ask:** were the price and the next step reasonable?
- **Size:** was the sample as big as the rule said?

Any "no" means the experiment was invalid, not the idea: fix that one thing and run it once more, with a new rule and its own hours.

## 8. The gate, on the date

On the rule's date, count only money and commitments.

- **Met:** fill the Experiment block, write the Ask target (how many paying customers by when, how many asks a day), and set `stage: ask`.
- **Missed, experiment invalid:** fix and rerun once.
- **Missed, experiment valid:** back to Create once. After two valid misses, or one where buyers clearly say they do not have the problem: driftwood, with `ocean-logbook`.

Do not move the date, lower the threshold, or count interest as commitment.

## 9. Close the run

Follow "End every run the same way" in the ground rules. The public post is the day's numbers, including the no's.
