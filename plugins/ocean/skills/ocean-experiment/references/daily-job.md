# The daily job

A scheduled run that keeps Experiment and Ask going after the OCEAN week ends. It prepares; the builder sends.

## What it does each morning

1. Opens the idea's Logbook and reads the stage.
2. Stage `experiment`: drafts the next batch of first contacts and the follow-ups due.
   Stage `ask`: builds today's list of asks, each with a draft.
3. Updates statuses from anything the builder logged since the last run.
4. Checks spending: this week against the cap.
5. Checks the dates: any prune rule due within 3 days is named at the top.
6. Writes the day's file in `kit/drafts/` and a five-line summary.

## What it never does

- Send a message, an email or a post
- Mark anything `sent`, or log an ask as made
- Change a prune rule, a date or a price
- Spend past the day's cap, or retry a refused call
- Add prospects without a `why_them`

## Setting it up

Use the scheduling tool this session offers. If there is none, say so, and offer the manual version: the builder opens Claude each morning and says "today's asks".

1. Ask the builder: which idea, what time, which days. Default: working days at 08:30 local time.
2. A scheduled run starts with no memory of this conversation and can only see what it is given. Confirm it will be able to reach the `ocean/` folder: a folder on the builder's computer needs that computer on and the Claude app open at run time; documents in a Claude project are reachable from that project.
3. Create the task with this prompt, filled in:

   > Run the OCEAN daily job for the idea "[idea]". The Logbook is in [where the ocean folder is]. Load the ocean-ask skill (or ocean-experiment if the Logbook's stage is experiment) and follow its daily job reference. Prepare today's list and drafts. Send nothing and mark nothing as sent. Spend at most $[daily cap] on paid lookups. Finish with five lines: today's list in one line, what was logged since the last run, money spent this week against the cap, any prune rule due in the next 3 days, and the one thing I should do first.

4. Tell the builder what approval setting the task got, and that drafts wait for them in `kit/drafts/`.

## Stopping it

The job stops when the idea leaves Experiment and Ask: on the gate to Nurture (replace it with the weekly numbers), or on the way to the driftwood. Remove the scheduled task then; a job that keeps drafting for a pruned idea is waste and keeps people's data alive.
