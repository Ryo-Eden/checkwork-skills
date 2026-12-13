#!/usr/bin/env python3
"""Net proceeds calculator for digital and physical sales.

The "gumroad_other_channel" sensitivity row only means something when one of
the two channels is Gumroad direct (10% + $0.50) and the other is Gumroad
Discover (30%). Ignore it for any other platform pair.


Standard library only. No network access, no lookups: the fee you pass in is the
fee that gets used, so the source of that fee stays the caller's responsibility.

Examples
--------
python3 proceeds.py --price 39 --preset gumroad-direct --refund-rate 0.04
python3 proceeds.py --price 39 --preset gumroad-discover --discount 0.2 --json
python3 proceeds.py --price 49 --fee-pct 0.065 --fee-fixed 0.30 --refund-rate 0.06 --cogs 4.20
python3 proceeds.py --price 29 --preset stripe --ad-cost 8 --conv 0.02 --visitors 100
"""

from __future__ import annotations

import argparse
import json
import math
import sys

PRESETS = {
    # Gumroad's pricing page shows "10% + $0.50" and its help article (article 66)
    # says that does not include card processing (2.9% + $0.30). The help article
    # is the detailed rule, so the preset carries the total: 12.9% + $0.80.
    "gumroad-direct": {"fee_pct": 0.129, "fee_fixed": 0.80,
                       "source": "gumroad.com/help/article/66: 10% + $0.50 + card 2.9% + $0.30"},
    "gumroad-discover": {"fee_pct": 0.30, "fee_fixed": 0.00,
                         "source": "gumroad.com/help/article/66: 30% flat via Discover, processing included"},
    "stripe": {"fee_pct": 0.029, "fee_fixed": 0.30, "source": "stripe.com/pricing, 2.9% + $0.30 domestic cards"},
}

OTHER_CHANNEL = (0.129, 0.80)  # Gumroad direct, for the direct <-> Discover comparison row


def money(x: float) -> str:
    return f"{x:,.2f}"


def compute(args: argparse.Namespace) -> dict:
    p_eff = args.price * (1 - args.discount)
    plat_fee = args.fee_pct * p_eff + args.fee_fixed
    revenue = p_eff - plat_fee
    net_sale = revenue - args.cogs - args.shipping - args.payout_fee - args.ad_cost

    # What the platform keeps on a refunded order: the whole fee unless it documents
    # that it returns some of it. Next to nothing documents a full return; Gumroad
    # returns its own fee and keeps the processing part, so callers pass that part.
    refund_retains = args.refund_retains
    if refund_retains is None:
        refund_retains = 0.0 if args.refund_fee_returned else plat_fee
    net_checkout = (1 - args.refund_rate) * net_sale - args.refund_rate * refund_retains

    # break-even units only when there is positive contribution
    if args.fixed_costs > 0:
        breakeven = math.ceil(args.fixed_costs / net_checkout) if net_checkout > 0 else None
    else:
        breakeven = 1 if net_checkout > 0 else None

    floor = None
    if args.target_net is not None:
        denom = (1 - args.fee_pct) * (1 - args.discount)
        if denom > 0:
            floor = (args.target_net + args.fee_fixed + args.cogs + args.shipping + args.payout_fee + args.ad_cost) / denom

    max_ad = None
    if args.margin_floor is not None:
        max_ad = net_sale + args.ad_cost - args.margin_floor * p_eff

    per_visitors = args.visitors * args.conv * net_checkout

    def sensitivity(discount=args.discount, fee_pct=args.fee_pct, fee_fixed=args.fee_fixed, refund_rate=args.refund_rate):
        pe = args.price * (1 - discount)
        pf = fee_pct * pe + fee_fixed
        ns = pe - pf - args.cogs - args.shipping - args.payout_fee - args.ad_cost
        rc = refund_retains if args.refund_retains is not None else (
            0.0 if args.refund_fee_returned else pf)
        return (1 - refund_rate) * ns - refund_rate * rc

    base = net_checkout
    sens = {
        "refund_plus_5pp": sensitivity(refund_rate=min(args.refund_rate + 0.05, 1.0)),
    }
    alt_pct, alt_fixed = (0.30, 0.0) if args.fee_pct < 0.30 else OTHER_CHANNEL
    sens["gumroad_other_channel"] = sensitivity(fee_pct=alt_pct, fee_fixed=alt_fixed)
    sens["discount_20pct"] = sensitivity(discount=min(args.discount + 0.20, 0.99))

    return {
        "inputs": {
            "price": round(args.price, 2),
            "discount": args.discount,
            "fee_pct": args.fee_pct,
            "fee_fixed": args.fee_fixed,
            "fee_source": args.fee_source or "caller supplied",
            "refund_rate": args.refund_rate,
            "ad_cost": args.ad_cost,
            "cogs": args.cogs,
            "shipping": args.shipping,
            "payout_fee": args.payout_fee,
            "fixed_costs": args.fixed_costs,
            "conversion": args.conv,
            "refund_fee_returned": args.refund_fee_returned,
            "refund_retains": args.refund_retains,
        },
        "waterfall": {
            "effective_price": round(p_eff, 2),
            "platform_commission": round(args.fee_pct * p_eff, 2),
            "platform_fixed_fee": round(args.fee_fixed, 2),
            "seller_revenue": round(revenue, 2),
            "cogs": round(args.cogs, 2),
            "shipping": round(args.shipping, 2),
            "payout_fee": round(args.payout_fee, 2),
            "ad_cost_per_sale": round(args.ad_cost, 2),
            "net_per_sale": round(net_sale, 2),
            "margin_on_price": round(net_sale / p_eff, 4) if p_eff else None,
        },
        "refund_adjusted": {
            "refund_rate": args.refund_rate,
            "fee_lost_on_refund": round(refund_retains, 2),
            "expected_net_per_checkout": round(net_checkout, 2),
        },
        "decisions": {
            "break_even_units": breakeven,
            "price_floor_for_target_net": round(floor, 2) if floor is not None else None,
            "target_net": args.target_net,
            "max_ad_spend_per_sale": round(max_ad, 2) if max_ad is not None else None,
            "margin_floor": args.margin_floor,
            "visitors_used": args.visitors,
            "net_per_visitors": round(per_visitors, 2) if args.conv else None,
        },
        "sensitivity": {k: {"net_per_checkout": round(v, 2), "change_vs_base": round(v - base, 2)} for k, v in sens.items()},
        "flags": (
            ["WARNING: net per checkout is zero or negative — no break-even exists."]
            if net_checkout <= 0
            else []
        ),
    }


def render_columns(title: str, rows: list[tuple[str, str]]) -> list[str]:
    width = max(len(k) for k, _ in rows) + 2
    out = [title]
    for k, v in rows:
        out.append(f"  {k:<{width}}{v:>12}")
    return out


def print_human(r: dict) -> None:
    i, w, ra, de, se = r["inputs"], r["waterfall"], r["refund_adjusted"], r["decisions"], r["sensitivity"]
    print(f"NET PROCEEDS — price ${money(i['price'])} — fee {i['fee_pct']*100:.2f}% + ${money(i['fee_fixed'])}")
    print(f"  fee source: {i['fee_source']}")
    print()
    print("\n".join(render_columns("Waterfall (per completed sale)", [
        ("Price", money(i["price"])),
        ("Discount", f"{i['discount']*100:.0f}%"),
        ("Platform commission", money(w["platform_commission"])),
        ("Platform fixed fee", money(w["platform_fixed_fee"])),
        ("Seller revenue", money(w["seller_revenue"])),
        ("COGS / shipping / payout", money(i["cogs"] + i["shipping"] + i["payout_fee"])),
        ("Ad cost per sale", money(w["ad_cost_per_sale"])),
        ("Net per sale", money(w["net_per_sale"])),
        ("Margin on price", f"{w['margin_on_price']*100:.1f}%" if w["margin_on_price"] is not None else "n/a"),
    ])))
    print()
    print("\n".join(render_columns("Refund-adjusted", [
        ("Refund rate", f"{ra['refund_rate']*100:.1f}%"),
        ("Fee lost on refunded order", money(ra["fee_lost_on_refund"])),
        ("Expected net per checkout", money(ra["expected_net_per_checkout"])),
    ])))
    print()
    be = de["break_even_units"]
    rows = [
        ("Break-even units", str(be) if be is not None else "none"),
        ("Price floor (target net)", money(de["price_floor_for_target_net"]) if de["price_floor_for_target_net"] is not None else "n/a"),
        ("Max ad spend per sale", money(de["max_ad_spend_per_sale"]) if de["max_ad_spend_per_sale"] is not None else "n/a"),
        (f"Net per {de['visitors_used']} visitors", money(de["net_per_visitors"]) if de["net_per_visitors"] is not None else "n/a"),
    ]
    print("\n".join(render_columns("Decisions", rows)))
    print()
    print("Sensitivity")
    for k, v in se.items():
        print(f"  {k:<22}{money(v['net_per_checkout']):>12}   ({v['change_vs_base']:+.2f})")
    for f in r["flags"]:
        print(f"\n{f}")


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description="Net proceeds per sale and per checkout.")
    ap.add_argument("--price", type=float, required=True)
    ap.add_argument("--preset", choices=sorted(PRESETS), help="fee preset; overrides fee flags")
    ap.add_argument("--fee-pct", type=float, default=0.10, help="commission as a fraction, e.g. 0.065")
    ap.add_argument("--fee-fixed", type=float, default=0.50, help="fixed fee per transaction")
    ap.add_argument("--discount", type=float, default=0.0)
    ap.add_argument("--refund-rate", type=float, default=0.0)
    ap.add_argument("--refund-fee-returned", action="store_true",
                    help="platform returns its whole fee on refunded orders (off by default: conservative)")
    ap.add_argument("--refund-retains", type=float, default=None,
                    help="amount the platform keeps per refunded order, e.g. 0.80 for card processing only; "
                         "overrides --refund-fee-returned")
    ap.add_argument("--ad-cost", type=float, default=0.0, help="cost per acquisition, not per click")
    ap.add_argument("--cogs", type=float, default=0.0)
    ap.add_argument("--shipping", type=float, default=0.0, help="fulfilment paid by the seller")
    ap.add_argument("--payout-fee", type=float, default=0.0)
    ap.add_argument("--fixed-costs", type=float, default=0.0)
    ap.add_argument("--target-net", type=float, default=None)
    ap.add_argument("--margin-floor", type=float, default=None,
                    help="fraction of price to keep after ads, e.g. 0.30")
    ap.add_argument("--conv", type=float, default=0.0, help="conversion rate, e.g. 0.02")
    ap.add_argument("--visitors", type=int, default=100)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    if args.price <= 0:
        ap.error("--price must be greater than zero")
    for name in ("discount", "refund_rate"):
        if not 0 <= getattr(args, name) < 1:
            ap.error(f"--{name.replace('_', '-')} must be between 0 and 1")

    args.fee_source = None
    if args.preset:
        pre = PRESETS[args.preset]
        args.fee_pct, args.fee_fixed, args.fee_source = pre["fee_pct"], pre["fee_fixed"], pre["source"]

    result = compute(args)
    if args.json:
        print(json.dumps(result, indent=2, ensure_ascii=False))
    else:
        print_human(result)
    return 0


if __name__ == "__main__":
    sys.exit(main())
