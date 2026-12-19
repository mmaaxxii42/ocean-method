# Logbook files and columns

Everything lives in one folder. Plain files, so the builder can open them, the guide can read them, and any OCEAN skill can write them.

```
ocean/
  success.md            definition of success, written once
  ideas.md              every idea in one line, with its screen result
  driftwood.md          pruned and parked ideas, two lines each
  shared-record.csv     this builder's first-sale lines
  <idea>/
    <idea>-observe.md   Observe research: buyers' words, who pays, where buyers gather
    logbook.md          the idea's record, one block per stage
    experiments.csv     every run, with its cost and result
    prospects.csv       who was contacted and where each stands
    asks.csv            every ask and its answer
    weekly.csv          one row per week
    kit/                offer, page, proof pages, drafts
```

Rules for every CSV: one header row, commas, quotes around any text that contains a comma, dates as YYYY-MM-DD, empty when unknown. Append; do not rewrite history.

## ideas.md

One line per idea, newest first:

```
- YYYY-MM-DD | [problem] | [who has it] | [why now] | screen: pass / driftwood / parked until YYYY-MM-DD | [one-line reason]
```

## experiments.csv

One row per run of a loop, and one row per day while an experiment is running.

```csv
date,loop,what,channel,reached,result_count,result_type,revenue,currency,cost_usd,hours,valid,note
```

| Column | Meaning |
| --- | --- |
| `loop` | `observe`, `create`, `experiment`, `ask`, `nurture` |
| `what` | What was done, in a few words: "40 restaurants contacted", "prospect list of 60" |
| `channel` | `walk-in`, `direct message`, `email`, `phone`, `referral`, `partner`, `community post`, `public post`, `marketplace listing`, `paid ad`, `search`, `desk` |
| `reached` | How many of the right people saw it |
| `result_count` | How many gave the result in `result_type` |
| `result_type` | The strongest evidence reached: `paid`, `commitment`, `past behaviour`, `none` |
| `revenue`, `currency` | Money received, and its currency code |
| `cost_usd` | Money spent on paid lookups in this run: the sum of `cost_usd` from each paid call. 0 when nothing was paid for |
| `hours` | The builder's hours on this run |
| `valid` | For experiments: `yes`, or which check failed: `reach`, `clarity`, `ask`, `size` |

## prospects.csv

```csv
id,company,person,role,channel,contact,source,why_them,proof,status,last_touch,next_touch,note
```

| Column | Meaning |
| --- | --- |
| `id` | `p001`, `p002`, ... |
| `contact` | A public business contact only: a business email on their site, a business phone, a public profile link |
| `source` | Where the row came from: a link or the name of the list |
| `why_them` | The reason this one is on the list: the sign that they have the problem now. No reason, no row |
| `proof` | File name or link of this prospect's proof page, if one was made |
| `status` | `new`, `drafted`, `sent`, `replied`, `committed`, `paid`, `no`, `stop` |
| `last_touch`, `next_touch` | Dates. `next_touch` empty means no follow-up is planned |

`stop` means the person asked not to be contacted. Never draft for a `stop` row again.

## asks.csv

```csv
date,kind,who,channel,ask,answer,value,currency,follow_up,note
```

| Column | Meaning |
| --- | --- |
| `kind` | `sale`, `referral`, `intro`, `review`, `price` |
| `ask` | The request in one line, as it was made |
| `answer` | `yes`, `no`, `pending` |
| `value` | Money that came from a yes |
| `follow_up` | Date of the next follow-up, empty when closed |

An ask is a clear request someone can say yes or no to. "Let me know what you think" is not an ask.

## weekly.csv

```csv
week_start,stage,number_name,number,revenue,currency,cost_usd,hours,asks,sales,next_action
```

One row per week per idea. `number_name` is the one number this idea is judged on this week, for example "paying customers".

## shared-record.csv

Header and allowed values: see `shared-record.md`.

## kit/

| File | Made in |
| --- | --- |
| `offer.md` | Create: who, promise, price, what is included, delivery time |
| `page.html` | Create: the one-screen offer page |
| `delivery.md` | Create: intake questions, delivery checklist, the agent prompt used to deliver |
| `proof/<id>.html` | Experiment: one proof page per prospect |
| `drafts/YYYY-MM-DD.md` | Experiment and Ask: the day's drafts, one per person |
| `testimonials.md` | Nurture: exact words, who said them, the date, and their permission |
