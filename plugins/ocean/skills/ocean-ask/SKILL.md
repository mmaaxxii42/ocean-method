---
name: ocean-ask
description: "This skill should be used when the user says \"run Ask\", \"OCEAN Ask\", \"today's asks\", \"prepare my asks for today\", \"draft my follow-ups\", \"who do I follow up with\", \"set my price ladder\", \"should I raise my price\", \"set up the daily OCEAN job\", or reaches days five and six of an OCEAN week. It turns a first yes into paying customers again and again: a daily number of asks, each with a ready draft, follow-ups on their dates, a price ladder, and the search for one channel or partner that reliably brings buyers.\n"
metadata:
  version: "0.2.0"
---

# Ask: the daily asks, the follow-ups and the price ladder

**Question:** can the builder turn a yes into paying customers, again and again?

Don't Panic. Experiment asked a small sample once to learn whether the idea is real. Ask makes asking a routine with a number on it, until buyers keep coming.

Read `references/ground-rules.md` first, and `references/startup-edition.md` when the edition is `startup`.

**Time:** two days in an OCEAN week, then a short block every working day.
**Spend cap:** $1 a day unless the Logbook says otherwise.
**Needs:** an idea whose Experiment gate is passed.

## 1. The prune rule and the number

Write both in the Logbook before the first ask:

- The Ask target from the Experiment gate: how many paying customers by when.
- The daily number: 10 to 15 asks for a builder. An ask is a clear request someone can answer with yes or no.
- The rule: "If after two rounds of channels there are fewer than [X] paid sales by [date], then back to Create to fix the offer or the message."

## 2. Today's list

Run this at the start of each day. It takes the builder 15 minutes to review.

1. **Follow-ups due:** rows in `prospects.csv` whose `next_touch` is today or earlier, and rows in `asks.csv` whose `follow_up` is due.
2. **New asks** to reach the daily number, spread across the five kinds:

   | Kind | Ask | Who |
   | --- | --- | --- |
   | `sale` | For the purchase | Prospects who saw the proof and have not bought |
   | `referral` | "Which one person should I talk to next?" | Every customer, right after delivery |
   | `intro` | For an introduction to someone who already visits or sells to the buyers | Suppliers, associations, shops, resellers |
   | `review` | For two sentences the builder may quote, or a public review | Every customer after delivery |
   | `price` | For the next step up: the monthly plan, the bigger package, the next rung of the ladder | Customers who are happy |

3. **A ready draft for each,** in `kit/drafts/<date>.md`, following `references/first-contact.md`. Every follow-up carries something new.
4. Show the list as a table: who, kind, the ask in one line, the route. The builder sends them and reports back.

Log every ask in `asks.csv` when the builder says it was made, and every answer when it comes. A day with fewer asks than the number is logged as it was.

## 3. Deliver, then ask

The first orders are delivered by hand. The best moment for a referral and a review is the hour after a good delivery. Put both asks on the list for that day, by name.

Record testimonials exactly as given, with the person's permission to quote them and whether to name them, in `kit/testimonials.md`.

## 4. The price ladder

Write the ladder in the Logbook: the starting price, the step, and how many sales trigger it. Example: start at $79, add $10 every 5 sales.

- **Raise** after each set of paid sales, or as soon as three buyers in a row say yes without questioning the price.
- **Never lower the price** to close a sale. Offer a deposit, a smaller first step, or the same thing later. A lower price teaches nothing about demand at the real one.
- **For services,** the ladder is scope: one-off setup, then a monthly plan, then a larger package.
- Say the next price on the page when the ladder is public; a known next step is an honest reason to buy now. Never invent a deadline.
- Log each `price` ask and its answer. Three refusals in a row at a new rung: hold the previous rung for the next set of sales.

## 5. Scale where the builder asks

Once one-to-one asking works, find the place where one ask reaches many buyers: a post, an association, a reseller, a supplier who already visits the customers.

1. Read `references/shared-record.md` for what brought similar businesses their first sale. Test those first.
2. Pick two channels or partners for a round. Give each a small, equal test and a number that would count as working.
3. Log each as a run in `experiments.csv` with its cost and result.
4. Two rounds with nothing working: the prune rule sends the idea back to Create.

## 6. The first sale

The day the first payment lands:

1. Write the date in the Logbook.
2. Load `ocean-logbook` and add the line to the shared record. Ask whether they want to share the line publicly (see the shared record).

## 7. The gate

The idea moves on when first sales have landed and one channel or partner reliably brings buyers. Write what "reliably" means in the Logbook before the round starts; a working default is 3 sales from the same channel, or a partner who has sent 2. Then fill the Ask block and set `stage: nurture`.

## 8. The daily job

After the week ends, a scheduled run keeps Experiment and Ask going: it prepares each day's list and drafts, and sends nothing. To set it up, read `references/daily-job.md`.

## 9. Close the run

Follow "End every run the same way" in the ground rules. The public post is the day's asks and answers, including the no's.
