---
name: ocean-create
description: "This skill should be used when the user says \"run Create\", \"OCEAN Create\", \"shape my offer\", \"make my offer page\", \"set up a way to pay\", \"build the offer, page and checkout kit\", or reaches day two of an OCEAN week. It makes the smallest thing a buyer can say yes to: a three-line offer, one odd thing that opens doors, a one-screen page, a way to pay or commit, and a delivery checklist, inside a fixed hour budget and before anything is automated. For a startup client it makes a small first yes for one segment.\n"
metadata:
  version: "0.2.0"
---

# Create: the offer, page and checkout kit

**Question:** what is the smallest thing a buyer can say yes to?

Create only that. Build more after they pay.

Read `references/ground-rules.md` first, and `references/startup-edition.md` when the edition is `startup` (its Create section sets what to make; the steps below still apply).

**Time:** a fixed hour budget, written in the Logbook before starting. Default 8 hours. Nothing gets automated yet.
**Spend cap:** $1. Free search first.
**Needs:** an idea whose Observe gate is passed.

Track hours as you go. At half the budget, say where things stand.

## 1. The offer, in three lines

Write `kit/offer.md`:

- **Who:** the buyer from Observe, narrowed until the builder could list them by name.
- **Promise:** the outcome, in the buyers' own words from Observe, with a time on it.
- **Price:** from the money math. Say what is included and how long delivery takes.

Offer one price. A second option only if it is the recurring version of the first (a setup fee plus a monthly plan).

## 2. One odd thing

Name one thing this builder does that no alternative from Observe does, and that a buyer would mention to someone else. The strongest form is a door-opener: a small, free, specific piece of real work for one buyer, such as a 10-minute check of their own material that finds three real problems.

Match it to the trust the product needs: mild for anything serious, bold for cheap consumer offers. Odd gets noticed and remembered; it does not create demand.

## 3. The smallest version

Pick the lightest of these that lets a buyer say yes:

1. A one-page offer with a payment link
2. A presale: pay now, delivered by a stated date, refund if it is not
3. A service delivered by hand

Make one real sample from public material: a before and after, a finished example, a filled-in report. Check every line yourself with the builder; a sample with an error in it is worse than none.

## 4. The page

One screen, plain prose, one button. Start from `assets/offer-page.html` and save the result as `kit/page.html`.

- Headline: the promise, for whom.
- Three short paragraphs: the problem in the buyer's words; what they get, when, and the price; why this builder, with the odd thing.
- One button, labelled with what happens next.
- A footer line with the builder's name and a contact.

No menu, no feature list, no stock images, no second button. To put it online, publish it as a page from Claude or drop the file on a static host. Record the address in the Logbook.

## 5. A way to pay or commit

- **Default: a payment link.** The builder creates it in their own payment account, for example a Stripe Payment Link, which needs no code. Walk them through it; never ask for their login or keys. Put the link behind the page's button.
- **A commitment instead of money** when the price calls for a conversation first: a calendar link for a call with the decision maker, or a deposit.
- **A full product with accounts and login** is not the smallest version. If the idea truly cannot be sold without one, still take the first payments by link, and build accounts only after the first buyers have paid.

## 6. A way to deliver

Write `kit/delivery.md`: the questions to ask a buyer at the start, a checklist for delivering by hand, and the agent prompt that does the first draft. Deliver the first orders by hand; that is where the builder learns what the product is.

## 7. The 5-second test

Show the page to 3 people from the target group. Each must explain the offer back after 5 seconds. Record all three answers in the Logbook, including the wrong ones.

If fewer than 3 get it, rewrite the headline once and test again with new people. Most misses are the headline.

## 8. The gate

The idea moves on when a stranger understands the offer in 5 seconds and has a way to pay or commit.

When it does: fill the Create block, confirm the Experiment prune rule written in Observe still stands (it may change now, not later), and set `stage: experiment`.

## 9. Prune

Hour budget used with nothing a buyer can react to: cut the scope once and set a new, smaller budget. A second miss: driftwood.

## 10. Close the run

Follow "End every run the same way" in the ground rules. The public post for Create is the sample, with any third party's name hidden.
