# OCEAN

**Build your own boat.** A free, open-source method to start a one-person business with AI and make your first sale. No coding needed.

Five stages take one idea from a line in a notebook to paying customers, or to the driftwood: **Observe, Create, Experiment, Ask, Nurture.** AI agents dig and draft. You decide, and you talk to buyers.

Website: **[ocean42.co](https://ocean42.co)** · The method on one page: **[METHOD.md](METHOD.md)**

![OCEAN: build your own boat](.github/social-preview.png)

## Who it is for

Experts who have left a job, or are about to, and want to start a one-person business with AI. You know a field deeply; OCEAN gets you from an idea to the first people who pay, and tells you early when an idea should stop.

## The five stages

| Stage | The question | The gate |
| --- | --- | --- |
| **O** Observe | Is this a real problem worth an hour of your time? | The problem in buyers' words, proof someone already pays for a fix, a place to reach buyers |
| **C** Create | What is the smallest thing a buyer can say yes to? | A stranger explains the offer back after 5 seconds, and has a way to pay or commit |
| **E** Experiment | Will real people commit? | On the prune rule's date, enough people have paid or committed |
| **A** Ask | Can you turn a yes into paying customers, again and again? | First sales, and one channel that brings buyers reliably |
| **N** Nurture | Is this still the best use of your next 10 hours? | A written decision: keep, sell, or driftwood |

Six rules keep it honest: write the prune rule first, only money counts, build the smallest yes, drafts only (you send), price every lookup, keep data small. All of it is in [METHOD.md](METHOD.md).

## Get started

**Just read it.** No AI needed to start. [METHOD.md](METHOD.md) is one page you can follow with a notebook.

**With Claude Code.** Add the toolkit, then say `start my OCEAN week`:

```
/plugin install ocean --marketplace mmaaxxii42/ocean-method
```

On older versions of Claude Code, use two steps: `/plugin marketplace add mmaaxxii42/ocean-method`, then `/plugin install ocean@ocean-method`.

**With the Claude app.** Download `ocean.plugin` from the [dist folder](dist/) and add it as a plugin in the Claude app. Give Claude a folder to write to, then say "start my OCEAN week".

Then name the stage: "run Observe", "shape my offer", "build my prospect list", "today's asks", "my weekly numbers", "send this idea to the driftwood".

## What is in this repository

```
METHOD.md                 the method, in plain words
plugins/ocean/            the Claude toolkit: six skills, templates, references
.claude-plugin/           marketplace file, so Claude Code can install it
dist/ocean.plugin         the same toolkit as one file, for the Claude app
tools/build.py            checks the toolkit and rebuilds dist/ocean.plugin
```

## Share what happened

OCEAN gets better with every idea that is tried:

- **Made a first sale?** [Add one line to the shared record](../../issues/new?template=first-sale.md): what kind of business, which channel, how many asks. No buyer names. Every line helps the next builder pick a channel.
- **Stopped an idea?** [Share its Driftwood note](../../issues/new?template=driftwood.md): what it taught you.
- Posting about it? Use **#OCEANmethod**.

Suggestions and fixes are welcome as issues or pull requests. Changed something in `plugins/ocean/`? Run `python3 tools/build.py` before you commit: some reference files ship inside several skills, and it tells you when the copies differ.

## Licence

[CC BY 4.0](LICENSE): free to use, change and share, also commercially, as long as you credit "OCEAN by David, MMAAXXII (ocean42.co)".

Need buyers first? [FirstCatch](https://ocean42.co/firstcatch/) maps who buys your thing and where to find your first ten customers, for free.

Don't panic.
