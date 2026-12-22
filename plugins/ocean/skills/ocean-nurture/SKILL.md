---
name: ocean-nurture
description: "This skill should be used when the user says \"run Nurture\", \"OCEAN Nurture\", \"my weekly numbers\", \"Friday numbers\", \"set up referral links\", \"collect testimonials\", \"what can I hand off to an agent\", \"should I keep this idea\", or reaches day seven of an OCEAN week. It counts the week, collects testimonials with permission, sets up a simple referral mechanism, hands repeat work to agents one task at a time, and applies the prune rules that decide whether the idea is kept, sold or sent to the driftwood."
metadata:
  version: "0.2.1"
---

# Nurture: referral links, testimonials and the weekly numbers

**Question:** is this still the best use of the builder's next 10 hours, and can it need fewer of them?

Read `references/ground-rules.md` first, and `references/startup-edition.md` when the edition is `startup` (its Nurture section sets the Friday numbers).

**Time:** half a day at the end of an OCEAN week, then 30 minutes a week and one hour a month.
**Spend cap:** $1. Free search first.
**Needs:** an idea whose Ask gate is passed, or the end of the week, whichever comes first. At the end of an OCEAN week, run steps 1 and 6 even if the idea has not reached Nurture: the count and the decision are due either way.

## 1. The weekly numbers

Count from the files, not from memory. Write one row in `weekly.csv` and say the numbers plainly:

- People contacted, asks made, answers by kind
- Paying customers and revenue: one-off and recurring, separately
- Money spent on lookups, and spend per paying customer
- Hours worked against the budget
- **The one number** this idea is judged on from now on. Pick it with the builder; default "paying customers".

Then compare with what the builder predicted at the start. Say where the prediction was wrong; that is the lesson for the next idea's screen.

## 2. Testimonials

1. After every delivery, the builder asks two questions: "What was the situation before?" and "What changed?" Draft the ask; the builder sends it.
2. Record the answer word for word in `kit/testimonials.md`, with the date, and their permission: may it be quoted, with their name and business, or anonymously.
3. Use only what was said and only as permitted. Shorten by cutting, never by rewording. Never write one for them to sign, and never invent one.
4. Put the strongest two lines on the page from Create.

## 3. Referrals

Early on, a name beats a link: "Which one person should I talk to next?" has already been asked in Ask. Add a mechanism only when at least 3 customers have referred someone, or the product is bought online by strangers.

Pick the lightest that fits; details in `references/referrals.md`:

1. **A code said out loud.** The friend mentions the customer's name; the builder notes it in `asks.csv`.
2. **A promotion code per customer** on the payment link. The friend gets a stated discount; the payment provider counts each code's uses.
3. **A personal link** carrying the customer's code, for products built on the full kit.

Say the reward in one plain sentence, deliver it without being asked, and log each referral sale.

## 4. Hand off

1. List every task the builder did more than once this week, with the minutes each took.
2. Pick the one that costs the most time and has the clearest steps. Turn it into an agent workflow: what goes in, what the agent drafts, what the builder checks, what goes out. Keep the builder's check on anything a customer sees.
3. Time it again. Write the before and after in the Logbook.
4. One task at a time. Set a monthly maintenance budget in hours, default 4.

## 5. The rules for next week

Write the Nurture prune rule, in advance:

- A small idea: under €300 a month and not growing by day 30, then driftwood or sell.
- A bigger one: under €1,000 a month by day 90, then driftwood or sell.
- Over its maintenance budget two months running: automate more, reprice, or sell.

Healthy looks like: income growing month on month, customers who would be very disappointed to lose it (40% or more saying so is the usual bar), and running inside its maintenance budget.

## 6. The decision

On the last day of the week, with the guide if there is one, decide one of three and write it in the Logbook with the reason:

- **Keep:** set the weekly number, the next prune date and the one next action. Replace the daily job with a weekly review if asking has moved to a channel.
- **Sell:** when it would do better in someone else's hands. Note what a buyer would need to see.
- **Driftwood:** run the Driftwood action in `ocean-logbook`. Write the two lines today.

If the first sale landed this week and its line is not in the shared record yet, add it now.

## 7. Close the run

Follow "End every run the same way" in the ground rules. The public post is the week in numbers and the decision.
