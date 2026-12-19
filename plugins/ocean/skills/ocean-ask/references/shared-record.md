# The shared record

Which channel got which kind of business its first sale. Every OCEAN builder adds one line when their first sale lands, and every builder reads it in Observe and Ask. It grows with each builder and ships inside each new version of this plugin.

## How to use it

- **Observe:** look for rows with the same business kind and price band. The channels that worked for them go first in "where buyers gather".
- **Ask:** when choosing where to scale, test the channels that brought similar businesses their first sale before any other.
- Fewer than 5 matching rows is an anecdote, not a pattern. Say so when you cite it.

## How a line is added

1. On the first sale, `ocean-ask` writes the line into the builder's `ocean/shared-record.csv`.
2. If the builder wants to share it, they open an issue with that one line at https://github.com/mmaaxxii42/ocean-method/issues, or post it with #OCEANmethod.
3. Shared lines are added to the table below in the next version.

A line never names the buyer, and names the builder only if the builder asks for that.

## Columns

| Column | Allowed values |
| --- | --- |
| `date` | Date of the first sale, YYYY-MM-DD |
| `edition` | `builder` or `startup` |
| `business_kind` | `local service`, `b2b service`, `b2b software`, `consumer product`, `info product`, `marketplace`, `other` |
| `buyer` | Who paid, as a role or type: "restaurant owner", "head of sales at a 20-person SaaS" |
| `price_band` | `under 50`, `50 to 1000`, `1000 plus` (euros, first payment) |
| `first_sale_channel` | `walk-in`, `direct message`, `email`, `phone`, `referral`, `partner`, `community post`, `public post`, `marketplace listing`, `paid ad`, `search`, `other` |
| `door_opener` | What opened the conversation: "free check", "sample", "teardown", "none" |
| `asks_to_first_sale` | Number of asks logged before the first sale |
| `days_to_first_sale` | Days from the start date in the Logbook |
| `spend_to_first_sale_usd` | Money spent on paid lookups up to the first sale |
| `country` | Where the buyer is |
| `source` | Builder's initials, or `anon` |

## The record

No entries yet. The first lines come from the first OCEAN weeks.

```csv
date,edition,business_kind,buyer,price_band,first_sale_channel,door_opener,asks_to_first_sale,days_to_first_sale,spend_to_first_sale_usd,country,source
```
