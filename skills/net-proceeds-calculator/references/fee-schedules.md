# Fee schedules — snapshots, not gospel

Every figure here is a snapshot of a public pricing page on the date in the `checked` column. Platforms change fees without warning and add regional pricing, currency conversion, minimums and tax rules that do not appear in the headline percentage.

**Rules for this file**

1. A row marked `verified` may be used if `checked` is within 90 days. Older than that: open the page and update the row before quoting it.
2. A row marked `unverified` may **not** be quoted to a buyer or put in a pricing document. Open the page, fill the numbers, change the marker to `verified`, and put today's date.
3. Copy the *whole* fee structure, not just the percentage: fixed fee, per-item fee, listing fee, currency conversion, payout fee, minimum payout, refund treatment.
4. Put the source URL in the row. A row without a URL is deleted, not trusted.

## Verified

| Platform | Channel | Commission | Fixed fee | Other | Tax handling | Checked | Source |
|---|---|---|---|---|---|---|---|
| Gumroad | Direct link / profile | 10% + $0.50 **plus card processing 2.9% + $0.30** → total 12.9% + $0.80 | $0.50 + $0.30 | Once monthly paid sales reach $20,000, new direct sales that month are 5% + $0.50; card processing still applies on top | Merchant of record since 2025-01-01; sales tax collected and remitted by Gumroad, added on top of the seller's price at checkout | 2026-12-13 | https://gumroad.com/help/article/66-gumroads-fees (pricing page says only "10% + $0.50" — see note below) |
| Gumroad | Discover marketplace | 30% flat, processing included | — | Requires payout setup, a $100 available balance and risk review; per-product requirement of at least one real sale before it is eligible | as above | 2026-12-13 | https://gumroad.com/help/article/66-gumroads-fees |
| Stripe | Own checkout, domestic cards | 2.9% | $0.30 per successful charge | Billing 0.7% of subscription volume; invoicing 0.4% per paid invoice; Managed Payments 3.5% per transaction | Seller is the merchant; seller handles tax | 2026-12-13 | https://stripe.com/pricing |

Notes that change the arithmetic:

- **Gumroad's two pages disagree, and the seller pays the higher figure.** `gumroad.com/pricing` shows "10% + $0.50" with the tagline "no hidden fees"; the help article "Gumroad's fees" says that fee "does not include: Credit card processing (2.9% + $0.30)", and the payout settings page states the same in one line: "10% + 50¢ Gumroad fee + 2.9% + 30¢ processing fee". 12.9% + $0.80 is the number a seller's own sales CSV will show. When quoting a net figure for Gumroad, quote this one and name both sources.
- **Gumroad, buyer in Korea, 2026-12-13 (observed at checkout):** a $14 product displayed as ₩18,763 with ₩1,877 VAT added at checkout. The seller's revenue is computed on the listed price, not on the tax-inclusive total.
- **Stripe international cards** carry an additional percentage that varies by country and card. If the buyer is outside the seller's country, the 2.9% + $0.30 line is not the whole fee; check the pricing page's international section before quoting.
- **Refunds, Gumroad:** the help article is explicit — when a sale is refunded, Gumroad's own fee on the refunded portion is returned and only the payment-processing part is kept, because processors do not return it. Pass that part as `refund_retains` (0.80 on a USD sale) instead of the conservative default. For Discover sales the whole 30% is kept, since processing is inside it.
- **Refunds, everyone else:** keep the conservative default (`refund_retains` = the whole fee) until the platform's own documentation says which part comes back. A "no questions asked refund" policy on the seller's side does not mean the platform returns its fee.

## Unverified — check before use

These platforms are commonly compared with the two above. The cells are left blank on purpose: a guess here becomes a pricing decision.

| Platform | Where to check | What to copy |
|---|---|---|
| Etsy | etsy.com/legal/fees | Transaction fee, payment processing, listing fee, offsite ads rate, currency conversion |
| Shopify | shopify.com/pricing + the payment provider's page | Plan cost, card rate, third-party gateway fee |
| Apple App Store | developer.apple.com/app-store/small-business-program | 30% standard, 15% small-business tier, eligibility threshold per year |
| Google Play | play.google.com/console/about/programs | 15% / 30% tiers and the subscription rate |
| Payhip | payhip.com/pricing | Free-plan transaction fee vs paid-plan fee, PayPal/Stripe pass-through |
| Lemon Squeezy | lemonsqueezy.com/pricing | 5% + $0.50 style structure, merchant-of-record tax handling |
| Paddle | paddle.com/pricing | 5% + $0.50 style structure, tax handling |
| Patreon | support.patreon.com (pricing article) | Platform tier rate, payment processing, currency conversion, payout fee |
| Ko-fi | ko-fi.com (Gold pricing) | 0% on donations, processing pass-through, shop fee |
| Substack | substack.com (pricing/fees) | 10% platform fee, Stripe processing pass-through |
| Amazon KDP | kdp.amazon.com/en_US/help (royalty) | 35% vs 70% royalty bands, delivery cost per MB, currency |
| itch.io | itch.io/docs/creators/pricing | Open revenue share, payment processor fee |

## Payout and currency costs

Payout is the last place net proceeds leak, and it is the least documented. Record it as its own line (`payout_fee`) rather than folding it into the commission:

- Percentage charged to withdraw (bank transfer, PayPal, currency conversion spread).
- Fixed fee per payout.
- Minimum payout threshold, which delays cash even when the sale is booked.
- The exchange rate used at payout, and whether it is the platform's rate or the bank's.

If the seller's payout route is not confirmed (supported country, supported currency, fee), say so in the output's assumption block instead of entering `0.00`. A zero that is really "unknown" is the most expensive line in the table.

### Gumroad payout snapshot (checked 2026-12-13, https://gumroad.com/help/article/13-getting-paid)

- **Bank payout, no separate payout fee is stated for it.** PayPal payouts carry a 2% fee and are paid in USD; US instant payouts carry 3%. The conversion to the seller's local currency happens at the exchange rate at the time of sale, not at payout.
- **Paid only in the local currency of the payout country.** USD is not an option unless it is that country's listed currency.
- **Supported payout currencies relevant here:** Taiwan TWD (table shows a local minimum of 800), Korea KRW (local minimum 40,000). The payout settings page also states a $100 minimum balance, so both thresholds apply.
- **Bank payout day:** Wednesday for Korea and euro accounts; Tuesday for most other countries, Taiwan included. Cash therefore arrives at a fixed weekday, after a 7-day hold on weekly, monthly and quarterly schedules.
- **Verification:** Stripe KYC before the first payout, and an account review that typically wants 3–4 sales with a balance over US$100; the review can run 1–3 weeks. Buying your own product to speed it up is treated as fraud.
