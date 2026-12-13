---
name: net-proceeds-calculator
description: Computes what a seller actually keeps from each sale after platform commission, payment processing, refunds, ad spend and payout costs, then returns the expected net per checkout, break-even units, the price floor for a target margin and a three-row sensitivity table. Use when setting or changing a price, comparing two marketplaces or two sales channels, planning a discount or bundle, deciding whether paid traffic can pay for itself, or checking any claim of the form "we make X per sale" or "this price gives Y% margin".
license: MIT
compatibility: Any agent that reads SKILL.md. The optional helper script needs Python 3.9+ and no third-party packages.
metadata:
  version: "1.0"
  pack: checkwork
---

# Net Proceeds Calculator

## Rule zero

**A fee you did not look up is a guess, and a guess here becomes a pricing decision.** Before any number, get the fee model from the platform's own pricing page (or the invoice from a real sale). Record the URL or document and the date you read it. **When two pages of the same platform disagree — a pricing page that shows one headline number and a help article that says what that number excludes — use the detailed one and count the higher figure**, then record both. Gumroad is the live example: its pricing page says "10% + $0.50", and its fees article says that does not include card processing of 2.9% + $0.30. The seller pays 12.9% + $0.80.

If the fee model is unknown and cannot be checked now, stop at the table of assumptions and say so — do not fill the net figure with a plausible percentage.

The one exception is a fee the user gave you themselves; then mark it `[user]` rather than `[verified]`.

## When to use

- A price is being set, raised, discounted, or bundled.
- Two channels are compared (own site vs marketplace, direct vs marketplace discovery feed).
- Ad spend is being considered: "can I pay $X per click?"
- A plan, pitch, or product page contains a per-sale revenue figure that has not been taken apart.

Not for: forecasts of total monthly revenue (needs volume assumptions — see *What this skill refuses*), tax filing, or investment analysis.

## Inputs

Collect these. Ask for at most three that you cannot infer; assume the rest and label them.

| Input | Symbol | Notes |
|---|---|---|
| List price | `P` | The price on the page, before buyer-side tax |
| Discount | `d` | 0–1. Bundle and coupon discounts both go here |
| Platform commission | `f` | Percent of the transaction |
| Platform fixed fee | `c` | Per-transaction amount |
| Channel | — | Direct vs marketplace discovery. Their commission often differs |
| Refund/chargeback rate | `r` | 0–1. Use the seller's own rate if known, else 2–5% for digital goods, 5–10% for physical |
| Fee the platform keeps on a refunded order | `R_keep` | The part of the fee that is not returned when an order is refunded. Default: the whole fee (conservative). Gumroad documents that it returns its own fee and keeps the card-processing part, so there it is $0.80 on a $39 sale |
| Ad spend per sale | `A` | Cost per acquisition, not per click |
| Cost of goods | `G` | 0 for pure digital |
| Shipping/fulfilment paid by seller | `S` | 0 if buyer pays |
| Payout / currency fee | `K` | Fixed or percent charged to move money out |
| Fixed costs to recover | `F` | Only for break-even, not per-sale |
| Conversion rate | `v` | Optional, for per-visitor maths |

## The model, in order

Do not reorder these steps; the order is where most estimates go wrong.

1. **Effective price.** `P_eff = P × (1 − d)`
2. **Platform cut.** `F_plat = f × P_eff + c`
3. **Seller revenue per completed sale.** `R = P_eff − F_plat`
4. **Direct costs.** `R − G − S − K − A`
5. **Refund adjustment.** A refunded order returns the price but usually not the whole fee. So:
   `Net per checkout = (1 − r) × (R − G − S − K − A) − r × R_keep`
   `R_keep` defaults to the whole platform fee, which is the safe assumption. Lower it only when the platform's own documentation says which part is returned, and quote that document: set `refund_fee_returned = true` for a full return, or pass `refund_retains = <amount kept>` for a partial one. Gumroad is partial — it returns its own fee on the refunded portion and keeps the payment-processing part.
6. **Break-even units.** `ceil(F / Net per checkout)` — and if `Net per checkout ≤ 0`, there is no break-even; say that plainly.
7. **Price floor for a target net.** `P_floor = (target + c + G + S + K + A) / (1 − f)`, before any discount. With a discount the floor rises: divide by `(1 − f)(1 − d)`.
8. **Per-visitor value.** `Net per 100 visitors = 100 × v × Net per checkout`

## Output format

Always the same shape. Units and currency on every row. A blank source cell is a defect.

```
NET PROCEEDS — <product> — <channel> — checked <date>

Inputs
  P $39.00 · d 0% · f 12.9% · c $0.80 · r 4% · R_keep $0.80 · A $0.00 · G $0.00 · K $0.00
  fee source: gumroad.com/help/article/66, read 2026-12-13

Waterfall (per completed sale)
  Price                 39.00      list
  Discount               0.00      none
  Platform commission    5.03      12.9% of 39.00 (10% + $0.50 Gumroad, 2.9% + $0.30 card)
  Platform fixed fee     0.80
  ------------------------------------------
  Seller revenue        33.17
  COGS / shipping        0.00
  Payout fee             0.00
  Ad cost per sale       0.00
  ------------------------------------------
  Net per sale          33.17
  Margin on price       85.0%

Refund-adjusted
  Refund rate            4%
  Expected net/checkout 31.81      (0.96 × 33.17) − (0.04 × 0.80)

Decisions
  Break-even units       1           fixed costs $0
  Price floor (net $25)  $29.62      before discount
  Max ad spend/sale      $21.47      to keep 30% of price after ads
  Net per 100 visitors   $63.62      2% conversion
```

Then three sensitivity rows, always the same three. Each row is computed with that row's own fee rule unless a fixed `refund_retains` was supplied:

| Test | Net per checkout | Change vs base |
|---|---|---|
| Refund rate +5pp | 30.11 | −1.70 |
| Move to the other Gumroad channel (direct ↔ Discover) | 25.74 | −6.07 |
| 20% discount | 25.29 | −6.52 |

## Worked example

$39 digital pack, direct channel, 12.9% + $0.80, 4% refunds, no ads, Gumroad's own refund rule ($0.80 kept).

- `F_plat = 5.03 + 0.80 = 5.83`; `R = 33.17`
- `Net per checkout = 0.96 × 33.17 − 0.04 × 0.80 = 31.84 − 0.03 = 31.81`
- Same product through Discover at 30%: `R = 27.30`; it keeps the whole $11.70 fee on a refund, so `Net per checkout = 0.96 × 27.30 − 0.04 × 11.70 = 26.21 − 0.47 = 25.74`. **The gap between the channels is $6.07 per checkout, not the 20 points of headline rate.**
- Add $8.00 ad spend per sale on the direct channel: `33.17 − 8.00 = 25.17`, margin 64.5%. To keep 30% of price after ads, max spend is `33.17 − 11.70 = 21.47`.

Twenty percent discount, direct: `P_eff = 31.20`, `F_plat = 4.02 + 0.80 = 4.82`, `Net per checkout = 0.96 × 26.38 − 0.04 × 0.80 = 25.32 − 0.03 = 25.29`. The discount costs $6.52 of net per checkout — state that as the discount's price, not as "20% off".

## Rules

1. **One currency.** Convert once, at a named rate and date, and keep the original in a note. Never mix.
2. **Tax stays outside the waterfall** when the platform is a merchant of record; the buyer pays tax on top. When the seller is the merchant, subtract tax from `P` *before* commission, because commission is usually charged on the tax-inclusive amount.
3. **Show the fee on refunded orders.** That line is the whole point of the conservative default.
4. **Round at the end, not per row.** Keep cents internally; a 1-cent rounding per row turns into a $1 difference per 100 sales.
5. **Never state a per-sale net as monthly income.** If the user asks for monthly, run it per sale, then multiply by a volume they supplied and label the result `projection`.
6. **Negative is an answer.** If net per checkout is below zero, or a channel cannot pay for its own ads, report that first, before the table.
7. **The price floor is not a price.** It is the point where the business earns nothing. Recommend a price above it only with a reason (positioning, comparison anchor, willingness to pay), and say which reason you used.

## What this skill refuses

- Quoting a commission percentage with no source and no date.
- Turning an assumed conversion rate into a revenue forecast.
- Comparing two platforms when one fee model is unverified — in that case present both as ranges and name the missing fact.
- Hiding a channel that loses money in an average across channels. Report channels separately.

## Helper script

`scripts/proceeds.py` (standard library only) does the arithmetic:

```
python3 scripts/proceeds.py --price 39 --preset gumroad-direct --refund-rate 0.04 --refund-retains 0.80
python3 scripts/proceeds.py --price 39 --preset gumroad-discover --discount 0.2 --json
python3 scripts/proceeds.py --price 49 --fee-pct 0.065 --fee-fixed 0.30 --refund-rate 0.06 --cogs 4.20
```

Presets: `gumroad-direct` is 12.9% + $0.80 (10% + $0.50 plus card 2.9% + $0.30), `gumroad-discover` is 30% flat, `stripe` is 2.9% + $0.30. `--refund-retains` fixes the amount kept on a refunded order; leave it out for the conservative default (the whole fee), and note that a fixed value also applies to the sensitivity rows.

It prints the waterfall and the three sensitivity rows. The "other channel" row compares Gumroad direct with Gumroad Discover; ignore it for any other platform pair. It does not look anything up: the fee you pass is the fee it uses, so the source of that fee is still your responsibility.

Fee snapshots and the list of platforms that must be checked before use: `references/fee-schedules.md`.
