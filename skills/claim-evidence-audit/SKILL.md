---
name: claim-evidence-audit
description: Audits a draft before it is published - a product page, blog post, newsletter, ad, video script or proposal - by pulling out every factual claim, grading the evidence behind each one, rewriting or deleting the ones that cannot be backed, and returning a PUBLISH, REVISE or HOLD verdict. Use when a text contains numbers, prices, dates, policies, comparisons, guarantees, testimonials, "studies show" or superlatives, and whenever the user asks whether a page is accurate, safe to publish, or defensible if a customer complains.
license: MIT
compatibility: Any agent that reads SKILL.md. No tools required; a browser or search tool improves source checks.
metadata:
  version: "1.0"
  pack: checkwork
---

# Claim Evidence Audit

## Rule zero

**A claim without a source is not a claim, it is a guess wearing a suit.** On a page that sells something, a guess becomes a promise the seller has to stand behind — to a buyer, a platform, or a regulator. So the output of this skill is not "looks fine"; it is a table where every load-bearing statement has a source and a date, or has been deleted.

## When to use

- Before publishing: product page, landing page, listing, description, FAQ, pricing page.
- Before sending: newsletter, cold email, proposal, pitch deck.
- Before recording: video script, ad script, podcast outline.
- When reviewing someone else's draft that is full of numbers.
- When a customer, platform or partner disputes something already published.

Not for: opinion pieces with no factual claims, fiction, or copy where every sentence is explicitly framed as the author's taste. Opinions are allowed; unlabeled opinions dressed as facts are not.

## Step 1 — Extract claims

Read the draft and pull out **atomic** claims: one fact per row. Split compound sentences. Ignore greetings, calls to action, and pure opinion ("I think Notion is pleasant to use" stays, but it must read as opinion).

Look for these patterns:

| Type | Examples |
|---|---|
| Number | "saves 10 hours a week", "used by 4,000 sellers", "3x faster" |
| Price / terms | "$39 one-time", "free updates forever", "30-day refund" |
| Date / recency | "updated for 2026", "as of last month" |
| Policy / rule | "Gumroad allows…", "the platform requires…" |
| Comparison | "cheaper than X", "the only pack that…" |
| Causation | "this is why sales doubled" |
| Quote / testimonial | anything in quotation marks attributed to a person |
| Guarantee / promise | "works with any agent", "no setup" |
| Superlative | "best", "#1", "fastest" |

If the draft has more than 40 claims, audit the 40 that carry the offer and say which ones you skipped. Never silently sample.

## Step 2 — Grade the evidence

| Grade | Meaning | Examples |
|---|---|---|
| **T1 — primary** | The authoritative document itself | The platform's pricing page, the law or regulator's page, the official standard/spec, the original dataset |
| **T2 — first-hand** | The seller's own measurement, reproducible | A screenshot with a date, an export, a log, a test the seller ran ("I timed 5 runs, median 11 minutes, method in appendix") |
| **T3 — reporting** | A reputable outlet reporting a primary source, linked | A trade publication citing the platform's own announcement |
| **T4 — not evidence** | Aggregators, listicles, AI summaries, "experts say", a number with no origin | "According to industry reports…", a statistic copied from another blog |
| **T5 — circular** | The claim is supported by another version of the same claim | An earlier draft, the seller's own tweet, a competitor's page repeating the same number |

A T4 source can point you toward a T1 source, but the T4 page itself cannot be the citation. If the trail ends at T4, the claim is unsupported.

## Step 3 — Check the source actually says it

Five checks per claim. All five, every time:

1. **Quote match.** Can you point to the sentence (≤25 words quoted back) that supports the claim? If you have to interpret, it does not match.
2. **Scope.** Same country, product, plan, year? "Free plan" and "paid plan" are different claims. A 2021 statistic is not a 2026 fact.
3. **Units and base.** Percent of what? Per user or per account? Monthly or annual? Revenue or profit?
4. **Arithmetic.** Recompute every sum, average and percentage. A claim that "you save $120 a year" must survive: unit price × frequency, minus any fee.
5. **Currency and rounding.** Which currency, converted at what rate, rounded how? "$30" from "₩39,000" needs a rate and a date.

## Step 4 — Decide per claim

| Action | Use when | What the rewrite looks like |
|---|---|---|
| **KEEP** | T1/T2 and all five checks pass | no change; put the source in the footnote or inline link |
| **REWRITE** | The fact is right but the wording overreaches | "cuts work by 70%" → "cut our own 5-run test from 40 to 12 minutes (method below)" |
| **SOFTEN** | The number is a projection, not a measurement | label it: "estimate", "projection", "our assumption", with the basis in one clause |
| **DELETE** | No source, or the source does not support it | remove the sentence; do not replace it with a vaguer version of the same claim |
| **HOLD** | Load-bearing and unresolvable right now | keep the draft unpublished; list exactly what is needed (which document, from whom) |

**Load-bearing** = if this claim is false, the buyer's reason to buy disappears, or the seller has broken a rule. Load-bearing claims can never be deleted quietly; they are either evidenced or the draft is held.

## Step 5 — Output

```
CLAIM AUDIT — <document> — <date> — auditor: <agent>

| # | Claim (verbatim) | Type | Evidence | Grade | Check | Action |
|---|---|---|---|---|---|---|
| 1 | "saves 10 hours a week" | Number | none | — | fails quote match | DELETE |
| 2 | "$39 one-time, free updates" | Price | seller's own page, 2026-12-13 | T2 | matches | KEEP |

Summary
  Claims found        17
  Kept                 9
  Rewritten            3
  Softened             2
  Deleted              3
  Held                 1   ← load-bearing

Top 3 load-bearing claims and their state
  1. … (KEEP, T1, link)
  2. … (SOFTEN, estimate, basis given)
  3. … (HOLD — needs the platform's current fee page)

Verdict: PUBLISH | REVISE | HOLD
```

**Verdict rule**

- **PUBLISH** — every load-bearing claim is T1/T2 or explicitly labeled as an estimate, and no deleted claim was load-bearing.
- **REVISE** — issues are confined to non-load-bearing claims or wording; fix and re-audit in one pass.
- **HOLD** — any load-bearing claim is unsupported, or two sources contradict each other and neither is clearly authoritative.

Then hand back the edited draft, not just the table. A table of problems without the rewritten text is half the job.

## Staleness defaults

Use these unless the user has their own rule. Say which one you applied.

| Claim type | Max age before re-check |
|---|---|
| Price, stock, discount | 7 days |
| Platform policy, fees, eligibility | 90 days |
| Market statistic, survey | 12 months |
| Competitor's feature or price | 30 days |
| Law, regulation, tax rule | 12 months, or immediately on any announced change |

## Worked example

Draft line: *"Our $29 template pack saves freelancers 10 hours a week — it's the #1 rated pack on Gumroad, and users earn back the price in a day."*

| # | Claim | Type | Evidence | Grade | Check | Action |
|---|---|---|---|---|---|---|
| 1 | "$29 template pack" | Price | seller's listing | T2 | matches | KEEP |
| 2 | "saves freelancers 10 hours a week" | Number, causal | none | — | no source | DELETE |
| 3 | "#1 rated pack on Gumroad" | Superlative | none | — | cannot be verified; ranking changes hourly | DELETE |
| 4 | "users earn back the price in a day" | Promise | none | — | would be an earnings claim | DELETE |

Rewritten: *"Ten templates for client proposals, scoping and invoices, in one $29 pack. [What it replaces, one concrete sentence, no time or earnings claim.]"*

The honest version is shorter. That is normal: deleting unsupported claims usually improves the page, because the remaining sentences are the ones a buyer can check.

## Rules and refusals

1. **Never invent a citation, a page, a date, or a study.** If it cannot be opened, it does not exist for this audit.
2. **Never cite an AI summary as a source**, including your own earlier answer in the session.
3. **Do not launder a claim into an opinion to keep it** ("many people feel it saves 10 hours") — that is the same unsupported number with a shrug.
4. **Testimonials need permission and identity checks.** A quote attributed to a real person requires the seller to confirm the person exists and said it, in writing. Otherwise it becomes "a customer told us", with the customer's permission on record.
5. **Do not average away a failure.** If one of three tests failed, the claim reports the failure, not the average of the other two.
6. **Report your own limits.** If you could not open a source, say which one and why. "Unverified, needs a human" is a valid audit result; a fabricated pass is not.
7. **Money claims get the calculator.** Any per-sale, margin, savings or earnings statement should be run through a fee-aware computation (see `net-proceeds-calculator`), not estimated in prose.

## Common failure modes

- The source is another content site quoting a number that originally came from nowhere.
- The statistic is real but about a different market, plan, or year.
- The percentage is right but the base is missing ("up 40%" — of what?).
- The comparison uses the competitor's old price.
- The arithmetic is right but the conclusion is wrong ("$39 once" compared to "$9 a month" without a time horizon).
- A guarantee is stated as a capability ("works with every agent").
- A testimonial is edited into a promise the person never made.
