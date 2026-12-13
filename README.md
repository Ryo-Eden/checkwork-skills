# Checkwork

> **3,461 free agent skills surveyed. Source verification: 0. Chargeback: 0. AdSense: 0.**

That count is from a keyword survey of 3,461 skills in a public agent-skill catalog (name and
description fields, 2026-12-13). Agents are good at producing work and bad at checking it before
it ships. The two skills below are free, complete, and do the checking: one computes what a sale
actually leaves you, the other refuses to let an unsourced claim onto a page.

Both are plain `SKILL.md` folders. No dependencies, no API keys, no accounts.

---

## The two free skills

### 1. `net-proceeds-calculator`

A fee you did not look up is a guess, and a guess here becomes a pricing decision. This skill
takes a price and a fee model and returns a waterfall, not a vibe:

- net per completed sale and expected net per checkout after refunds
- break-even units, price floor for a target net, maximum ad spend per sale
- three fixed sensitivity rows: refunds +5pp, the other sales channel, 20% discount

The included script (`scripts/proceeds.py`) is Python 3.9+ standard library only:

```
$ python3 scripts/proceeds.py --price 39 --preset gumroad-direct --refund-rate 0.04 \
    --refund-retains 0.80 --target-net 25 --margin-floor 0.30 --conv 0.02

NET PROCEEDS — price $39.00 — fee 12.90% + $0.80
  fee source: gumroad.com/help/article/66: 10% + $0.50 + card 2.9% + $0.30

Waterfall (per completed sale)
  Price                            39.00
  Discount                            0%
  Platform commission               5.03
  Platform fixed fee                0.80
  Seller revenue                   33.17
  COGS / shipping / payout          0.00
  Ad cost per sale                  0.00
  Net per sale                     33.17
  Margin on price                  85.0%

Refund-adjusted
  Refund rate                         4.0%
  Fee lost on refunded order          0.80
  Expected net per checkout          31.81

Decisions
  Break-even units                     1
  Price floor (target net)         29.62
  Max ad spend per sale            21.47
  Net per 100 visitors             63.62

Sensitivity
  refund_plus_5pp              30.11   (-1.70)
  gumroad_other_channel        26.18   (-5.63)
  discount_20pct               25.29   (-6.52)
```

Why 12.9% + $0.80 and not the "10% + $0.50" on the pricing page: the platform's own
fees article says that headline does not include card processing of 2.9% + $0.30, and the
seller's payout settings say the same in one line. The skill's rule is to take the
*detailed* page and the *higher* figure, then name both sources — so the number in the table
is the one a seller's sales export will show, not the one the marketing page advertises.
That is also a sample of what this skill does: it stops work that looks finished from
being wrong on one line.

The skill does not look fees up for you. `references/fee-schedules.md` holds dated snapshots with
the source URL in every row, marks each row `verified` or `unverified`, and deletes any row that
cannot name its source. An `unverified` row may not be quoted to a buyer — that is the rule, and
it is the reason the numbers are worth anything. It also records payout reality: which countries
are paid by bank in their own currency (Taiwan in TWD, Korea in KRW), the minimum balance, the
2% PayPal alternative, and the fact that the exchange rate is fixed at the time of sale.

### 2. `claim-evidence-audit`

Before a page, listing, newsletter, or video script is published: every factual claim is pulled
out as one row, graded T1–T5 (primary → circular), checked five ways (quote match, scope,
units/base, arithmetic, currency), then kept, rewritten, softened, or deleted — and the draft
comes back with a **PUBLISH / REVISE / HOLD** verdict.

Load-bearing claims (the ones the buyer's reason to buy rests on) are never quietly deleted.
They are evidenced, or the draft is held and the missing document is named.

`assets/claim-audit-template.md` is the table to paste into your own workflow.

---

## Install

Three lines. Any agent that reads `SKILL.md` can use these folders.

```bash
git clone https://github.com/Ryo-Eden/checkwork-skills.git
cp -r checkwork-skills/skills/* <your-agent-skills-directory>/
```

Then ask for the work by name:

```
Run net-proceeds-calculator for a $29 product sold through a marketplace at 30%.
Audit this landing page copy with claim-evidence-audit and give me the verdict.
```

Where `<your-agent-skills-directory>` is whatever directory your agent already loads skills from
— this repo does not assume one. Compatible in principle with Claude Code, OpenClaw, Cursor and
Muse skill layouts; the `SKILL.md` format is what those tools read, and the skill bodies use no
tool-specific syntax. Directory conventions differ between versions, so check your tool's current
documentation for the path.

### Manual check before you trust it

```bash
python3 skills/net-proceeds-calculator/scripts/proceeds.py --price 49 \
  --fee-pct 0.065 --fee-fixed 0.30 --refund-rate 0.06 --cogs 4.20
```

Expected: net per sale 41.31, expected net per checkout 38.63. If your run differs, you are
looking at a modified file.

---

## The full pack

Ten skills in the same shape — every one of them returns a verdict, a table, or a number rather
than more prose: `net-proceeds-calculator`, `claim-evidence-audit` (both here, free),
`market-evidence-gate`, `policy-risk-check`, `offer-cro-audit`, `publish-qa-gate`,
`refund-dispute-playbook`, `listing-asset-check`, `repeat-failure-log`, `weekly-ops-ledger`.

The pack is planned at **$39**, with the fee-schedule library and worked examples included.
It is not on sale yet and there is no checkout link in this repository; the release will be
announced here. Nothing on this page is an offer, and the two skills above are the complete,
unmodified skills — nothing was cut out of them to reserve features for a paid version.

Star or watch this repo to see the announcement.

---

## Scope, provenance and legal

- **Written from scratch.** Every file here is original work by the Checkwork contributors. No
  text or code was copied, adapted, or paraphrased from another skills repository or open-source
  project, and no third-party library, snippet, or data file is bundled. The Python helper is
  standard library only. Two checks anyone can repeat: the repository history is public from the
  root commit, and a sentence-by-sentence comparison against the 3,461-skill public catalog this
  project surveyed returns no shared sentence (the longest shared run is a generic Python idiom).
- **Facts, dated.** Fee figures come from the platforms' own public pricing pages, with the URL
  and the date read in the table. They change without notice; the skill is written to stop and
  say so rather than to guess.
- **No earnings claims.** Nothing here promises income, results, or a business outcome. The
  calculator does arithmetic on numbers you supply.
- **Not affiliated.** Not affiliated with, endorsed by, or sponsored by Anthropic, OpenAI, Meta,
  OpenClaw, or Gumroad. Product names are used only to say what the files are compatible with,
  and all trademarks belong to their owners.
- **Disclaimer.** For workflow verification and operational estimation only; not financial,
  legal, or tax advice. Users are responsible for verifying live platform fees and compliance.

## License

MIT — see [LICENSE](LICENSE). Use it, change it, ship it.
