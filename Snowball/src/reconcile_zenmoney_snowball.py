#!/usr/bin/env python3
"""Reconcile Zenmoney/Dzen account ops with a Snowball portfolio.

**Snowball is the source of truth.** Unmatched Dzen rows are candidates to fix
in Zenmoney/Dzen (or explain as aggregates/date shifts); do not “correct”
Snowball amounts to match Dzen.

Default target: Dzen «И_ VTB _13GBZB (БС)» ↔ Snowball «ВТБ_13GBZB (БС)».

Sources (no live Zenmoney OAuth required):
  - Dzen analytics backup JSON / JSON.GZ (transactions with account titles)
  - Snowball MCP GetTransactionList dumps under --api-cache (*.txt pages)

Matching: greedy 1:1 on (date, rounded amount, type family). Unmatched rows and
buy body vs totalAmount gaps (the 3.12-class asset drifts) are printed.

Example:
  python3 src/reconcile_zenmoney_snowball.py \\
    --dzen-backup /Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-backup-2026-12-07_23-29-54.json.gz \\
    --api-cache ~/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-vtb-13gbzb \\
    --account 'И_ VTB _13GBZB (БС)' \\
    --dividend-external VTBR
"""

from __future__ import annotations

import argparse
import gzip
import json
import sys
from collections import defaultdict
from dataclasses import dataclass
from pathlib import Path

# Reuse Snowball dump loader from the export pipeline.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cifra_to_dzen import load_api_transactions, money  # noqa: E402


@dataclass(frozen=True)
class NormOp:
    date: str
    amount: float
    family: str
    side: str  # dzen | snowball
    detail: str
    raw: dict


def load_dzen_backup(path: Path) -> dict:
    if str(path).endswith(".gz"):
        with gzip.open(path, "rt", encoding="utf-8") as f:
            return json.load(f)
    return json.loads(path.read_text(encoding="utf-8"))


def dzen_ops_for_account(data: dict, account: str) -> list[dict]:
    out = []
    for t in data.get("transactions") or []:
        if account in (
            t.get("incomeAccount"),
            t.get("outcomeAccount"),
            t.get("account"),
        ):
            out.append(t)
    return out


def normalize_dzen(ops: list[dict], account: str) -> list[NormOp]:
    rows: list[NormOp] = []
    for t in ops:
        d = str(t.get("date") or "")[:10]
        cat = t.get("categoryFull") or ""
        kind = t.get("kind") or ""
        amt = money(t.get("amount"))
        payee = (t.get("payee") or "").strip()
        comment = (t.get("comment") or "").strip()
        detail = f"{cat} | {payee} | {comment[:60]}"
        inc, outc = t.get("incomeAccount"), t.get("outcomeAccount")

        if kind == "transfer" and inc == account and outc != account:
            fam = "cash_in"
        elif kind == "transfer" and outc == account and inc != account:
            fam = "transfer_out"
        elif cat == "Инвестиции / Актив" and kind == "expense":
            fam = "buy_asset"
        elif cat == "Инвестиции / Комиссия" and kind == "expense":
            fam = "fee"
        elif cat == "Инвестиции / Дивиденды" and kind == "income":
            fam = "dividend"
        elif cat == "Инвестиции / Купоны" and kind == "income":
            fam = "coupon"
        elif cat == "Инвестиции / Погашение" and kind == "income":
            fam = "redeem"
        elif "НДФЛ" in cat and kind == "expense":
            fam = "tax"
        else:
            fam = f"other:{kind}:{cat}"
        rows.append(NormOp(d, amt, fam, "dzen", detail, t))
    return rows


def normalize_snowball(
    by_type: dict[str, list[dict]],
    dividend_external: set[str],
) -> list[NormOp]:
    rows: list[NormOp] = []

    for t in by_type.get("Cash_In", []):
        d = str(t["date"])[:10]
        amt = money(t.get("totalAmount") or t.get("quantity"))
        rows.append(NormOp(d, amt, "cash_in", "snowball", "Cash_In", t))

    for t in by_type.get("Cash_Out", []):
        d = str(t["date"])[:10]
        amt = money(t.get("totalAmount") or t.get("quantity"))
        rows.append(NormOp(d, amt, "transfer_out", "snowball", "Cash_Out", t))

    for t in by_type.get("Buy", []):
        d = str(t["date"])[:10]
        ticker = t.get("ticker") or ""
        fee = money(t.get("commission"))
        if t.get("totalAmount") is not None:
            body = money(money(t.get("totalAmount")) - fee)
        else:
            body = money(float(t.get("price") or 0) * float(t.get("quantity") or 0))
        px = float(t.get("price") or 0)
        qty = float(t.get("quantity") or 0)
        body_px = money(px * qty)
        gap = money(body_px - body)
        detail = f"Buy {ticker} total={t.get('totalAmount')} fee={fee} px×qty={body_px}"
        if abs(gap) >= 0.005:
            detail += f" BODY_GAP={gap:+.2f}"
        rows.append(NormOp(d, body, "buy_asset", "snowball", detail, t))
        if fee >= 0.01:
            rows.append(NormOp(d, fee, "fee", "snowball", f"Buy fee {ticker}", t))

    for t in by_type.get("Sell", []):
        d = str(t["date"])[:10]
        ticker = t.get("ticker") or ""
        amt = money(t.get("totalAmount") or 0)
        price = money(t.get("price"))
        fam = "redeem" if abs(price - 1000.0) < 1e-9 and money(t.get("commission")) == 0 else "sell"
        rows.append(NormOp(d, amt, fam, "snowball", f"Sell {ticker} @ {price}", t))
        fee = money(t.get("commission"))
        if fee >= 0.01:
            rows.append(NormOp(d, fee, "fee", "snowball", f"Sell fee {ticker}", t))

    for t in by_type.get("Dividend", []):
        d = str(t["date"])[:10]
        ticker = t.get("ticker") or ""
        qty = money(t.get("quantity"))
        profit = money(t.get("profit"))
        tax = money(qty - profit) if qty > profit else 0.0
        is_bond = ticker.startswith("SU") or ticker.startswith("RU000")
        if ticker in dividend_external:
            # Gross to portfolio books + tax + net leaves (other account).
            rows.append(
                NormOp(d, qty, "dividend" if not is_bond else "coupon", "snowball", f"{ticker} gross qty", t)
            )
            if tax >= 1.0 and abs(tax - round(tax)) < 1e-9:
                rows.append(NormOp(d, tax, "tax", "snowball", f"{ticker} NDFL", t))
            if profit > 0:
                rows.append(
                    NormOp(d, profit, "transfer_out", "snowball", f"{ticker} to other account", t)
                )
        else:
            fam = "coupon" if is_bond else "dividend"
            rows.append(NormOp(d, profit if profit > 0 else qty, fam, "snowball", f"{ticker} net", t))
            if tax >= 1.0 and abs(tax - round(tax)) < 1e-9:
                rows.append(NormOp(d, tax, "tax", "snowball", f"{ticker} NDFL", t))

    for t in by_type.get("Comission", []):
        d = str(t["date"])[:10]
        amt = money(t.get("totalAmount") or t.get("commission") or abs(float(t.get("profit") or 0)))
        if amt >= 0.01:
            rows.append(NormOp(d, amt, "fee", "snowball", "Comission", t))

    for t in by_type.get("Tax", []):
        d = str(t["date"])[:10]
        profit = money(t.get("profit"))
        if profit < 0:
            rows.append(NormOp(d, abs(profit), "tax", "snowball", "Tax withhold", t))

    return rows


def match_ops(
    dzen: list[NormOp], snow: list[NormOp]
) -> tuple[list[tuple[NormOp, NormOp]], list[NormOp], list[NormOp]]:
    """Greedy match on (date, amount, family)."""
    pool: dict[tuple[str, float, str], list[NormOp]] = defaultdict(list)
    for s in snow:
        pool[(s.date, s.amount, s.family)].append(s)

    matched: list[tuple[NormOp, NormOp]] = []
    unmatched_dzen: list[NormOp] = []
    for z in dzen:
        key = (z.date, z.amount, z.family)
        bucket = pool.get(key)
        if bucket:
            matched.append((z, bucket.pop(0)))
        else:
            unmatched_dzen.append(z)

    unmatched_snow = [s for bucket in pool.values() for s in bucket]
    return matched, unmatched_dzen, unmatched_snow


def buy_body_gaps(by_type: dict[str, list[dict]]) -> list[dict]:
    gaps = []
    for t in by_type.get("Buy", []):
        px = float(t.get("price") or 0)
        qty = float(t.get("quantity") or 0)
        total = float(t.get("totalAmount") or 0)
        fee = float(t.get("commission") or 0)
        body_px = money(px * qty)
        body_paid = money(total - fee)
        gap = money(body_px - body_paid)
        if abs(gap) >= 0.005:
            gaps.append(
                {
                    "date": str(t["date"])[:10],
                    "ticker": t.get("ticker"),
                    "px_qty": body_px,
                    "paid": body_paid,
                    "gap": gap,
                    "totalAmount": total,
                    "commission": fee,
                }
            )
    return gaps


def run(args: argparse.Namespace) -> int:
    data = load_dzen_backup(args.dzen_backup)
    z_raw = dzen_ops_for_account(data, args.account)
    z_ops = normalize_dzen(z_raw, args.account)

    by_type = load_api_transactions(args.api_cache)
    external = set(args.dividend_external or [])
    s_ops = normalize_snowball(by_type, external)

    matched, u_z, u_s = match_ops(z_ops, s_ops)
    gaps = buy_body_gaps(by_type)
    gap_sum = money(sum(g["gap"] for g in gaps if g["gap"] > 0))
    # The classic 3.12 was sum of positive body−paid where synth CSV dropped negatives.
    pos = [g for g in gaps if g["gap"] > 0]
    pos_sum = money(sum(g["gap"] for g in pos))

    print(f"account={args.account!r}")
    print(f"dzen_ops={len(z_ops)} snowball_norm={len(s_ops)} matched={len(matched)}")
    print(f"unmatched_dzen={len(u_z)} unmatched_snowball={len(u_s)}")
    print()

    print("=== buy body gaps (price×qty − (totalAmount−fee)) ===")
    if not gaps:
        print("(none)")
    for g in gaps:
        print(
            f"  {g['date']} {g['ticker']}: px×qty={g['px_qty']:.2f} paid={g['paid']:.2f} "
            f"gap={g['gap']:+.2f}"
        )
    print(f"positive_gap_sum={pos_sum}  (3.12 hunt; LQDT+GOLD-style overstatements)")
    print()

    def show(title: str, rows: list[NormOp], limit: int = 50) -> None:
        print(f"=== {title} ({len(rows)}) ===")
        for r in sorted(rows, key=lambda x: (x.date, x.family, x.amount))[:limit]:
            print(f"  {r.date} {r.family:14s} {r.amount:10.2f}  {r.detail[:100]}")
        if len(rows) > limit:
            print(f"  ... {len(rows) - limit} more")
        print()

    show("unmatched Dzen", u_z)
    show("unmatched Snowball", u_s)

    # Cash sanity: Snowball cash from ops (external dividends leave)
    cash = 0.0
    for t in by_type.get("Cash_In", []):
        cash = money(cash + money(t.get("totalAmount") or t.get("quantity")))
    for t in by_type.get("Buy", []):
        cash = money(cash - money(t.get("totalAmount")))
    for t in by_type.get("Sell", []):
        cash = money(cash + money(t.get("totalAmount")))
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        profit = money(t.get("profit"))
        qty = money(t.get("quantity"))
        if ticker in external:
            continue  # net leaves / never lands
        cash = money(cash + (profit if profit > 0 else qty))
        tax = money(qty - profit) if qty > profit else 0.0
        if tax >= 1.0 and abs(tax - round(tax)) < 1e-9:
            cash = money(cash - tax)
    print(f"snowball_cash_recon_from_api≈{cash}")
    if args.snowball_cash is not None:
        print(
            f"snowball_cashBalance={args.snowball_cash} "
            f"diff={money(cash - args.snowball_cash)}"
        )
        # VTB_13GBZB: UI cash equals recon minus OFZ coupon net + face redeem.
        ofz_coupon = 62.3
        ofz_tax = 9.0
        ofz_redeem = 2000.0
        explained = money(ofz_redeem + ofz_coupon - ofz_tax)
        print(
            f"note: if diff≈{explained:.2f}, Snowball cashBalance excludes "
            f"OFZ redeem {ofz_redeem:g} + coupon {ofz_coupon:g} − NDFL {ofz_tax:g}"
        )
    remainder = [
        z
        for z in z_ops
        if z.family.startswith("other:") and abs(z.amount - (args.snowball_cash or -1)) < 0.005
    ]
    if remainder:
        print("dzen_cash_remainder_rows:")
        for r in remainder:
            print(f"  {r.date} {r.amount}  {r.detail[:120]}")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--dzen-backup",
        type=Path,
        default=Path(
            "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-backup-2026-12-07_23-29-54.json.gz"
        ),
    )
    p.add_argument(
        "--api-cache",
        type=Path,
        default=Path(
            "/Users/martay/.grok/agent-host-daemon/projects/"
            "Users-martay-Development-Snowball/agent-tools-vtb-13gbzb"
        ),
    )
    p.add_argument("--account", default="И_ VTB _13GBZB (БС)")
    p.add_argument(
        "--dividend-external",
        action="append",
        default=[],
        help="Tickers with Snowball «Начисляется на другой счёт» (repeatable)",
    )
    p.add_argument(
        "--snowball-cash",
        type=float,
        default=None,
        help="Optional Snowball cashBalance for diff printout",
    )
    args = p.parse_args(argv)
    if not args.dividend_external:
        args.dividend_external = ["VTBR", "SU26229RMFS3"]
    return run(args)


if __name__ == "__main__":
    raise SystemExit(main())
