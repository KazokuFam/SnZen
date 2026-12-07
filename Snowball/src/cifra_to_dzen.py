#!/usr/bin/env python3
"""Build Dzen-Money import XLSX for the ЦИFРА (Snowball) portfolio.

Sources:
  - Snowball MCP transaction dumps (JSON pages under --api-cache)
  - Snowball CSV export (Event/Note, buys, cash flows, amortisation)
  - Dzen XLSX template (accounts/categories/counterparties)

Bond amortisation (UI «Амортизация») must land in «Инвестиции / Погашение»,
not «Инвестиции / Купоны». Snowball's transaction list often labels both as
Dividend; distinguish via CSV Event/Note (DRAW/REDM/Амортиз…) and, when notes
are missing, same-day dual bond dividends (larger per-share price = amort).
"""

from __future__ import annotations

import argparse
import csv
import glob
import io
import json
import re
import shutil
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import openpyxl

ACCOUNT = "И_Цифра"
EXTERNAL_CASH = "Tinkoff"
CAT_COUPON = "Инвестиции / Купоны"
CAT_DIV = "Инвестиции / Дивиденды"
CAT_REDEEM = "Инвестиции / Погашение"
CAT_ASSET = "Инвестиции / Актив"
CAT_FEE = "Инвестиции / Комиссия"
CAT_TAX = "Госуслуги  / НДФЛ"

DRAW_RE = re.compile(
    r"\bDRAW\b|Амортизац|погашен\w*\s+основного\s+долга|частичн\w*\s+досрочн\w*\s+погашен",
    re.I,
)
INTR_RE = re.compile(r"\bINTR\b|купонн\w*\s+доход", re.I)
REDM_RE = re.compile(r"\bREDM\b|Погашение облигаций", re.I)
ISIN_RE = re.compile(r"\b((?:SU|RU)[A-Z0-9]{8,})\b")
TAG_RE = re.compile(r"#([A-Z0-9]{2,})")


def money(x) -> float:
    if x is None or x == "":
        return 0.0
    if isinstance(x, str):
        x = x.replace("\xa0", "").replace(" ", "").replace(",", ".")
    return round(float(x) + 1e-9, 2)


def num(x) -> float:
    """Parse a number without 2-decimal rounding (unit prices can be 1.236, 0.2852, …)."""
    if x is None or x == "":
        return 0.0
    if isinstance(x, str):
        x = x.replace("\xa0", "").replace(" ", "").replace(",", ".")
    return float(x)


def trade_body(price, qty, nkd=0.0) -> float:
    """Snowball trade body: full-precision price×qty (+ NKD×qty), round once at the end."""
    return money(num(price) * num(qty) + num(nkd) * num(qty))


def parse_csv_date(s: str) -> datetime:
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def parse_api_date(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=None)


def load_api_transactions(api_cache: Path) -> dict[str, list[dict]]:
    buckets: dict[tuple[str, int], list[dict]] = {}
    for path in glob.glob(str(api_cache / "*.txt")):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        txs = data.get("transactions") or []
        if not txs or not isinstance(txs[0], dict) or "type" not in txs[0]:
            continue
        typ = txs[0]["type"]
        page = data.get("page")
        if page is None:
            continue
        buckets[(typ, int(page))] = txs
    by_type: dict[str, list[dict]] = defaultdict(list)
    for (typ, _page), txs in sorted(buckets.items()):
        by_type[typ].extend(txs)
    return by_type


def load_csv_rows(csv_path: Path) -> list[dict]:
    with csv_path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_holdings(holdings_path: Path | None) -> tuple[dict[str, str], dict[str, str]]:
    asset: dict[str, str] = {}
    names: dict[str, str] = {}
    if not holdings_path or not holdings_path.exists():
        return asset, names
    data = json.load(open(holdings_path, encoding="utf-8"))
    for h in data.get("holdings") or []:
        ticker = h.get("ticker")
        if not ticker:
            continue
        asset[ticker] = h.get("assetType") or ""
        names[ticker] = h.get("name") or ticker
    return asset, names


def load_dzen_payee_hints(dzen_backup: Path | None, account: str) -> dict[str, Counter]:
    hints: dict[str, Counter] = defaultdict(Counter)
    if not dzen_backup or not dzen_backup.exists():
        return hints
    data = json.load(open(dzen_backup, encoding="utf-8"))
    for t in data.get("transactions") or []:
        if account not in (t.get("account"), t.get("incomeAccount"), t.get("outcomeAccount")):
            continue
        payee = (t.get("payee") or "").strip()
        if not payee:
            continue
        comment = t.get("comment") or ""
        for tag in TAG_RE.findall(comment):
            hints[tag][payee] += 1
        for isin in ISIN_RE.findall(comment):
            hints[isin][payee] += 1
    return hints


def clean_note(note: str) -> str:
    if not note:
        return ""
    return note.replace("@*@", '"').replace("\t", " ").strip()


def index_csv(rows: list[dict]) -> dict:
    notes: dict[tuple[str, str, float], str] = {}
    amort_keys: set[tuple[str, str, float]] = set()
    repay_keys: set[tuple[str, str, float]] = set()
    # Sell lots keyed by money-rounded (date, ticker, price, qty) for API matching.
    # Each entry is (gross price×qty, nkd×qty) with full-precision unit prices.
    sell_lots: dict[tuple[str, str, float, float], list[tuple[float, float]]] = defaultdict(list)
    # Snowball «Прочее начисление» / РЕПО (CSV OTHER_INCOME or Dividend+Note).
    repo_keys: set[tuple[str, str]] = set()
    by_event: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        event = r["Event"]
        by_event[event].append(r)
        d = r["Date"][:10]
        sym = r.get("Symbol") or ""
        price = money(r.get("Price"))
        qty = money(r.get("Quantity"))
        note = clean_note(r.get("Note") or "")
        if sym and re.search(r"РЕПО", note or "", re.I) and event in ("OTHER_INCOME", "DIVIDEND"):
            repo_keys.add((d, sym))
        # Only corporate-action notes (skip OTHER_INCOME / Dividend rows that are РЕПО).
        if (
            note
            and sym
            and event in ("DIVIDEND", "AMORTISATION", "REPAYMENT")
            and not re.search(r"РЕПО", note, re.I)
        ):
            # Dividend/amort CSV: Quantity is cash total, Price is per unit.
            notes[(d, sym, price)] = note
            notes[(d, sym, qty)] = note
        if event == "AMORTISATION" and sym:
            amort_keys.add((d, sym, price))
            amort_keys.add((d, sym, qty))
        if event == "REPAYMENT" and sym:
            repay_keys.add((d, sym, price))
            repay_keys.add((d, sym, money(price * qty) if price and qty else qty))
        if event == "SELL" and sym:
            p_raw = num(r.get("Price"))
            q_raw = num(r.get("Quantity"))
            n_raw = num(r.get("NKD"))
            sell_lots[(d, sym, money(p_raw), money(q_raw))].append(
                (money(p_raw * q_raw), money(n_raw * q_raw) if n_raw else 0.0)
            )
    return {
        "notes": notes,
        "amort_keys": amort_keys,
        "repay_keys": repay_keys,
        "sell_lots": sell_lots,
        "repo_keys": repo_keys,
        "by_event": by_event,
    }


def is_face_maturity(ticker: str, price: float, commission: float, asset: dict[str, str]) -> bool:
    """Bond redemption at par often arrives as Sell @ 1000 with zero commission."""
    return is_bond(ticker, asset) and abs(price - 1000.0) < 1e-9 and commission == 0


def is_bond(ticker: str, asset: dict[str, str]) -> bool:
    if not ticker:
        return False
    if asset.get(ticker) == "Bond":
        return True
    return ticker.startswith("SU") or ticker.startswith("RU000")


def spr_hits(ticker: str, names: list[str]) -> list[str]:
    if len(ticker) <= 4:
        hits = []
        for name in names:
            if ticker in re.split(r"[\s,;/]+", name):
                hits.append(name)
        return hits
    return [n for n in names if ticker in n]


def other_tokens(name: str, ticker: str) -> list[str]:
    bad = []
    for tok in re.split(r"[\s,;/]+", name.strip()):
        if tok == ticker:
            continue
        if re.fullmatch(r"[A-Z]{1,6}", tok) or re.fullmatch(r"(?:SU|RU)[A-Z0-9]{6,}", tok):
            bad.append(tok)
    return bad


def payee_for(
    ticker: str,
    spr_names: list[str],
    dzen_payee: dict[str, Counter],
    hname: dict[str, str],
) -> str:
    if not ticker:
        return ""
    hits = spr_hits(ticker, spr_names)
    clean = [h for h in hits if not other_tokens(h, ticker)]
    pool = clean or hits
    if len(pool) == 1:
        return pool[0]
    if len(pool) > 1:
        descriptive = [h for h in pool if h.strip() != ticker]
        if len(descriptive) == 1:
            return descriptive[0]
        if descriptive:
            return sorted(descriptive, key=lambda s: (len(s), s))[0]
        return ticker
    hist = dzen_payee.get(ticker)
    if hist:
        return hist.most_common(1)[0][0]
    nm = hname.get(ticker)
    if nm and ticker not in nm:
        return f"{nm} {ticker}"
    return nm or ticker


def shares_of(price: float, qty: float) -> float | None:
    if price <= 0 or qty <= 0:
        return None
    n = round(qty / price)
    if n <= 0:
        return None
    if abs(n * price - qty) <= max(0.05, 0.002 * qty):
        return float(n)
    return None


def classify_payout_gap(qty: float, profit: float, commission: float = 0.0) -> tuple[str | None, float]:
    """Split quantity−profit on a Dividend row into NDFL vs commission.

    Russian NDFL on securities is withheld in whole rubles. A kopeck-level
    gap (often equal to Snowball's commission field) is broker commission /
    rounding, not tax.
    """
    raw = money(qty - profit) if qty > profit else 0.0
    if raw < 0.01:
        return None, 0.0
    if abs(raw - round(raw)) < 1e-9 and raw >= 1.0:
        return CAT_TAX, raw
    # Prefer explicit commission when it explains the gap.
    if commission > 0 and abs(raw - money(commission)) < 0.005:
        return CAT_FEE, money(commission)
    return CAT_FEE, raw


def is_repo_other_accrual(
    *,
    date: str,
    ticker: str,
    price: float,
    qty: float,
    total: float,
    profit: float,
    commission: float,
    note: str,
    repo_keys: set[tuple[str, str]],
) -> bool:
    """Snowball «Прочее начисление» / РЕПО (API still types these as Dividend)."""
    if (date, ticker) in repo_keys:
        return True
    if re.search(r"РЕПО", note or "", re.I):
        return True
    if price == 0 and total == 0:
        return True
    # After CSV cutoff: tiny totalAmount + commission crumbs, profit ≈ qty − commission.
    if (
        commission > 0
        and profit > 0
        and qty > 0
        and abs(qty - commission - profit) < 0.015
        and total > 0
        and total <= max(0.05, commission * 3)
    ):
        return True
    return False


def note_for(csv_idx: dict, date: str, ticker: str, price: float, qty: float) -> str:
    notes = csv_idx["notes"]
    for key in ((date, ticker, price), (date, ticker, qty)):
        if key in notes:
            return notes[key]
    return ""


def classify_bond_income(
    *,
    date: str,
    ticker: str,
    price: float,
    qty: float,
    note: str,
    csv_idx: dict,
    sibling_prices: list[float],
) -> str:
    """Return CAT_REDEEM or CAT_COUPON for a bond cash credit."""
    if (date, ticker, price) in csv_idx["amort_keys"] or (date, ticker, qty) in csv_idx["amort_keys"]:
        return CAT_REDEEM
    if DRAW_RE.search(note or ""):
        return CAT_REDEEM
    if REDM_RE.search(note or ""):
        return CAT_REDEEM
    if INTR_RE.search(note or ""):
        return CAT_COUPON
    # Same calendar day, same bond, multiple Dividend rows: larger per-share = amort.
    if sibling_prices and len(sibling_prices) >= 2:
        hi = max(sibling_prices)
        lo = min(sibling_prices)
        if hi > lo * 1.5 and abs(price - hi) < 1e-6:
            return CAT_REDEEM
        if abs(price - lo) < 1e-6:
            return CAT_COUPON
    return CAT_COUPON


def synthetic_draw_comment(payee: str, price: float, fix_date: str | None = None) -> str:
    who = payee or "Эмитент"
    # Keep DRAW marker so re-classification from comment alone stays robust.
    fix = f" Дата фиксации реестра: {fix_date}." if fix_date else ""
    return (
        f'{who}, Тип КД: DRAW Частичное досрочное погашение основного долга.'
        f"{fix} Размер выплаты на 1 цб (в руб.) - {price:.2f}"
    )


def dividend_comment(ticker: str, price: float, qty: float, profit: float, note: str, cat: str, payee: str) -> str:
    if note:
        return note
    if cat == CAT_REDEEM:
        return synthetic_draw_comment(payee, price)
    n = shares_of(price, qty)
    if n:
        return (
            f"{ticker}. Выплата на 1 цб {price:.2f} руб., {n:g} шт. "
            f"Начислено {qty:.2f}, к зачислению {profit:.2f}"
        )
    return f"{ticker}. Выплата на 1 цб {price:.2f} руб. К зачислению {profit:.2f}"


def restore_dropdowns(template: Path, out: Path) -> None:
    with zipfile.ZipFile(template) as z:
        orig = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
    start = orig.find("<extLst>")
    end = orig.find("</extLst>")
    if start < 0 or end < 0:
        return
    ext = orig[start : end + len("</extLst>")]
    buf = io.BytesIO()
    with zipfile.ZipFile(out, "r") as zin, zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "xl/worksheets/sheet1.xml":
                text = data.decode("utf-8")
                text = text.replace(
                    '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
                    '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                    'xmlns:xr="http://schemas.microsoft.com/office/spreadsheetml/2014/revision">',
                    1,
                )
                if "<extLst>" not in text:
                    text = text.replace("</worksheet>", ext + "</worksheet>", 1)
                data = text.encode("utf-8")
            zout.writestr(item, data)
    out.write_bytes(buf.getvalue())


def build_rows(
    *,
    by_type: dict[str, list[dict]],
    csv_idx: dict,
    asset: dict[str, str],
    hname: dict[str, str],
    spr_names: list[str],
    dzen_payee: dict[str, Counter],
) -> list[dict]:
    groups: list[tuple[datetime, int, str, list[dict]]] = []

    def add_group(date: datetime, rank: int, ticker: str, rows: list[dict]) -> None:
        groups.append((date, rank, ticker or "", rows))

    # Precompute sibling bond dividend prices by day.
    bond_day_prices: dict[tuple[str, str], list[float]] = defaultdict(list)
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        if not is_bond(ticker, asset):
            continue
        d = str(t["date"])[:10]
        bond_day_prices[(d, ticker)].append(money(t.get("price")))

    # --- Dividends / coupons / amortisation / РЕПО other-accrual ---
    api_repo_emitted: set[tuple[str, str]] = set()
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        price = money(t.get("price"))
        qty = money(t.get("quantity"))
        total = money(t.get("totalAmount"))
        profit = money(t.get("profit"))
        commission = money(t.get("commission"))
        who = payee_for(ticker, spr_names, dzen_payee, hname)
        note = note_for(csv_idx, d, ticker, price, qty)

        if is_repo_other_accrual(
            date=d,
            ticker=ticker,
            price=price,
            qty=qty,
            total=total,
            profit=profit,
            commission=commission,
            note=note,
            repo_keys=csv_idx.get("repo_keys") or set(),
        ):
            amt = profit if profit > 0 else (qty if qty > 0 else total)
            if amt <= 0:
                continue
            rows = [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": CAT_ASSET,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": who,
                    "comment": "РЕПО",
                }
            ]
            if commission >= 0.01:
                rows.append(
                    {
                        "date": date,
                        "type": "Расход",
                        "cat": CAT_FEE,
                        "debit": ACCOUNT,
                        "credit": None,
                        "amount": commission,
                        "amount_in": None,
                        "payee": who or ticker or "FFR",
                        "comment": f"Комиссия РЕПО {ticker}".strip(),
                    }
                )
            add_group(date, 0, ticker, rows)
            api_repo_emitted.add((d, ticker))
            continue

        if profit <= 0:
            if total > 0:
                profit = total
            else:
                continue

        n = shares_of(price, qty)
        gap_cat, gap_amt = (None, 0.0)
        if n is not None and qty > profit:
            gap_cat, gap_amt = classify_payout_gap(qty, profit, commission)
        if is_bond(ticker, asset):
            cat = classify_bond_income(
                date=d,
                ticker=ticker,
                price=price,
                qty=qty,
                note=note,
                csv_idx=csv_idx,
                sibling_prices=bond_day_prices.get((d, ticker), []),
            )
        else:
            cat = CAT_DIV
        comment = dividend_comment(ticker, price, qty, profit, note, cat, who)
        rows = [
            {
                "date": date,
                "type": "Доход",
                "cat": cat,
                "debit": None,
                "credit": ACCOUNT,
                "amount": profit,
                "amount_in": None,
                "payee": who,
                "comment": comment,
            }
        ]
        if gap_cat and gap_amt >= 0.01:
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": gap_cat,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": gap_amt,
                    "amount_in": None,
                    "payee": who if gap_cat == CAT_TAX else (who or ticker or "FFR"),
                    "comment": comment if gap_cat == CAT_TAX else (
                        f"Комиссия к выплате {ticker}".strip() if ticker else "Комиссия к выплате"
                    ),
                }
            )
        add_group(date, 0, ticker, rows)

    # --- Sells / full bond repayment / default ---
    sell_keys: set[tuple[str, str, float]] = set()
    sell_lot_pool: dict[tuple[str, str, float, float], list[tuple[float, float]]] = {
        k: list(v) for k, v in (csv_idx.get("sell_lots") or {}).items()
    }
    for t in by_type.get("Sell", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        price = money(t.get("price"))
        qty = money(t.get("quantity"))
        comm = money(t.get("commission"))
        note = note_for(csv_idx, d, ticker, price, qty)
        lot_key = (d, ticker, price, qty)
        pool = sell_lot_pool.get(lot_key)
        if pool:
            gross, nkd = pool.pop(0)
        else:
            # Post-CSV or unmatched: keep full API precision before final round.
            gross = trade_body(t.get("price"), t.get("quantity"))
            nkd = 0.0
        proceeds = money(gross + nkd)
        is_repay = (
            (d, ticker, price) in csv_idx["repay_keys"]
            or REDM_RE.search(note or "")
            or is_face_maturity(ticker, price, comm, asset)
            or (price == 0 and is_bond(ticker, asset))
        )

        if price == 0 and is_bond(ticker, asset):
            # Sample: defaulted bond → token income «Инвестиции / Погашение» / Дефолт.
            add_group(
                date,
                0,
                ticker,
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_REDEEM,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": 0.01,
                        "amount_in": None,
                        "payee": payee_for(ticker, spr_names, dzen_payee, hname),
                        "comment": "Дефолт",
                    }
                ],
            )
            continue

        if proceeds <= 0:
            continue

        if is_repay and price > 0:
            add_group(
                date,
                0,
                ticker,
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_REDEEM,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": proceeds,
                        "amount_in": None,
                        "payee": payee_for(ticker, spr_names, dzen_payee, hname),
                        "comment": note or f"{ticker}. Погашение {qty:g} шт. × {price:.2f}",
                    }
                ],
            )
            if comm > 0:
                sell_keys.add((d, ticker, comm))
                add_group(
                    date,
                    1,
                    ticker,
                    [
                        {
                            "date": date,
                            "type": "Расход",
                            "cat": CAT_FEE,
                            "debit": ACCOUNT,
                            "credit": None,
                            "amount": comm,
                            "amount_in": None,
                            "payee": ticker,
                            "comment": ticker,
                        }
                    ],
                )
            continue

        rows = [
            {
                "date": date,
                "type": "Доход",
                "cat": CAT_ASSET,
                "debit": None,
                "credit": ACCOUNT,
                "amount": proceeds,
                "amount_in": None,
                "payee": ticker,
                "comment": ticker,
            }
        ]
        if comm > 0:
            sell_keys.add((d, ticker, comm))
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": comm,
                    "amount_in": None,
                    "payee": ticker,
                    "comment": ticker,
                }
            )
        add_group(date, 0, ticker, rows)

    # --- Commissions ---
    for t in by_type.get("Comission", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        amt = money(t.get("totalAmount") or t.get("commission") or abs(float(t.get("profit") or 0)))
        if amt <= 0:
            continue
        if ticker and (d, ticker, amt) in sell_keys:
            continue
        if not ticker and amt == 150:
            payee, comment = "FFR", "Комиссия Брокера за ведение Брокерского счета клиента"
        elif ticker:
            payee, comment = ticker, ticker
        else:
            payee, comment = None, "Комиссия"
        add_group(
            date,
            1,
            ticker,
            [
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": amt,
                    "amount_in": None,
                    "payee": payee,
                    "comment": comment,
                }
            ],
        )

    # --- Cash out ---
    for t in by_type.get("Cash_Out", []):
        date = parse_api_date(t["date"])
        amt = money(t.get("totalAmount") or t.get("quantity"))
        add_group(
            date,
            2,
            "RUB",
            [
                {
                    "date": date,
                    "type": "Перевод",
                    "cat": None,
                    "debit": ACCOUNT,
                    "credit": EXTERNAL_CASH,
                    "amount": amt,
                    "amount_in": amt,
                    "payee": None,
                    "comment": "Вывод ДС по поручению клиента",
                }
            ],
        )

    # --- Tax / tax return ---
    for t in by_type.get("Tax", []):
        date = parse_api_date(t["date"])
        profit = money(t.get("profit"))
        if profit < 0:
            add_group(
                date,
                3,
                "",
                [
                    {
                        "date": date,
                        "type": "Расход",
                        "cat": CAT_TAX,
                        "debit": ACCOUNT,
                        "credit": None,
                        "amount": abs(profit),
                        "amount_in": None,
                        "payee": "FFR",
                        "comment": "Налоговое удержание",
                    }
                ],
            )
        elif profit > 0:
            add_group(
                date,
                3,
                "",
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_TAX,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": profit,
                        "amount_in": None,
                        "payee": "FFR",
                        "comment": "Возврат излишне удержанного НДФЛ за 2025 год"
                        if date.year >= 2025
                        else "Возврат излишне удержанного НДФЛ",
                    }
                ],
            )

    # --- Buys from CSV ---
    for r in csv_idx["by_event"].get("BUY", []):
        date = parse_csv_date(r["Date"])
        ticker = r.get("Symbol") or ""
        fee = money(r.get("FeeTax"))
        amount = trade_body(r.get("Price"), r.get("Quantity"), r.get("NKD") or 0)
        who = payee_for(ticker, spr_names, dzen_payee, hname)
        rows = [
            {
                "date": date,
                "type": "Расход",
                "cat": CAT_ASSET,
                "debit": ACCOUNT,
                "credit": None,
                "amount": amount,
                "amount_in": None,
                "payee": who,
                "comment": None,
            }
        ]
        if fee >= 0.01:
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": fee,
                    "amount_in": None,
                    "payee": who,
                    "comment": None,
                }
            )
        add_group(date, 0, ticker, rows)

    # --- Cash in from CSV ---
    for r in csv_idx["by_event"].get("CASH_IN", []):
        date = parse_csv_date(r["Date"])
        amt = money(money(r.get("Price")) * money(r.get("Quantity")) or r.get("Quantity"))
        note = clean_note(r.get("Note") or "") or "Пополнение брокерского счета"
        add_group(
            date,
            2,
            "RUB",
            [
                {
                    "date": date,
                    "type": "Перевод",
                    "cat": None,
                    "debit": EXTERNAL_CASH,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": "FFR",
                    "comment": note,
                }
            ],
        )

    # --- Cash gain (depositary fee compensation) ---
    for r in csv_idx["by_event"].get("CASH_GAIN", []):
        date = parse_csv_date(r["Date"])
        amt = money(money(r.get("Price")) * money(r.get("Quantity")) or r.get("Quantity"))
        note = clean_note(r.get("Note") or "") or "Компенсация комиссии"
        add_group(
            date,
            1,
            "",
            [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": CAT_FEE,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": "FFR",
                    "comment": note,
                }
            ],
        )

    # --- CSV OTHER_INCOME (РЕПО) not already covered by API РЕПО handling ---
    for r in csv_idx["by_event"].get("OTHER_INCOME", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        ticker = r.get("Symbol") or ""
        if (d, ticker) in api_repo_emitted:
            continue
        price = money(r.get("Price"))
        qty = money(r.get("Quantity"))
        amt = money(price * qty) if price and qty else qty
        if amt <= 0:
            continue
        note = clean_note(r.get("Note") or "") or "РЕПО"
        who = payee_for(ticker, spr_names, dzen_payee, hname)
        add_group(
            date,
            0,
            ticker,
            [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": CAT_ASSET,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": who,
                    "comment": "РЕПО" if "РЕПО" in note.upper() or note == "" else note,
                }
            ],
        )

    groups.sort(key=lambda g: (-g[0].toordinal(), g[1], g[2]))
    return [row for g in groups for row in g[3]]


def write_workbook(template: Path, out: Path, rows: list[dict]) -> None:
    shutil.copy(template, out)
    wb = openpyxl.load_workbook(out)
    ws = wb["Операции"]
    for row in ws.iter_rows(min_row=2, max_row=max(ws.max_row, 2), max_col=11):
        for c in row:
            c.value = None
    date_fmt = r"dd\.mm\.yyyy"
    amt_fmt = "#,##0.00"
    for i, r in enumerate(rows, start=2):
        ws.cell(i, 1, r["date"]).number_format = date_fmt
        ws.cell(i, 3, r["type"])
        if r.get("cat"):
            ws.cell(i, 4, r["cat"])
        if r.get("debit"):
            ws.cell(i, 5, r["debit"])
        if r.get("credit"):
            ws.cell(i, 6, r["credit"])
        ws.cell(i, 7, r["amount"]).number_format = amt_fmt
        if r.get("amount_in") is not None:
            ws.cell(i, 8, r["amount_in"]).number_format = amt_fmt
        if r.get("payee"):
            ws.cell(i, 9, r["payee"])
        if r.get("comment"):
            ws.cell(i, 10, r["comment"])
    wb.save(out)
    restore_dropdowns(template, out)


def run(args: argparse.Namespace) -> int:
    by_type = load_api_transactions(args.api_cache)
    csv_rows = load_csv_rows(args.csv)
    csv_idx = index_csv(csv_rows)
    asset, hname = load_holdings(args.holdings)
    dzen_payee = load_dzen_payee_hints(args.dzen_backup, ACCOUNT)

    wb_src = openpyxl.load_workbook(args.template)
    ref = wb_src["Справочники"]
    spr_names = [str(ref[f"E{r}"].value) for r in range(2, ref.max_row + 1) if ref[f"E{r}"].value]
    cats = {ref[f"D{r}"].value for r in range(2, ref.max_row + 1)}
    for needed in (CAT_COUPON, CAT_DIV, CAT_REDEEM, CAT_ASSET, CAT_FEE, CAT_TAX):
        if needed not in cats:
            raise SystemExit(f"template missing category {needed!r}")

    rows = build_rows(
        by_type=by_type,
        csv_idx=csv_idx,
        asset=asset,
        hname=hname,
        spr_names=spr_names,
        dzen_payee=dzen_payee,
    )
    write_workbook(args.template, args.out, rows)

    # Spot-check the amortisation case.
    hits = [
        r
        for r in rows
        if r["date"].date().isoformat() == "2026-11-30"
        and abs(r["amount"] - 1354.72) < 0.001
        and r["type"] == "Доход"
    ]
    coupon = [
        r
        for r in rows
        if r["date"].date().isoformat() == "2026-11-30"
        and abs(r["amount"] - 171.84) < 0.001
        and r["type"] == "Доход"
    ]
    print(f"wrote {args.out} rows={len(rows)}")
    print(
        "check 1354.72",
        [(r["cat"], (r.get("comment") or "")[:80]) for r in hits],
    )
    print(
        "check 171.84",
        [(r["cat"], (r.get("comment") or "")[:80]) for r in coupon],
    )
    redeem_n = sum(1 for r in rows if r.get("cat") == CAT_REDEEM)
    print(f"redeem_rows={redeem_n}")
    if not hits or hits[0]["cat"] != CAT_REDEEM:
        raise SystemExit("RU000A10C3F4 1354.72 was not classified as Погашение")
    if not coupon or coupon[0]["cat"] != CAT_COUPON:
        raise SystemExit("RU000A10C3F4 171.84 was not classified as Купоны")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--template",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx"),
    )
    p.add_argument(
        "--out",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07-cifra.xlsx"),
    )
    p.add_argument(
        "--csv",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_ЦИFРА_23.10.2026.csv"),
    )
    p.add_argument(
        "--api-cache",
        type=Path,
        default=Path(
            "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools"
        ),
    )
    p.add_argument(
        "--holdings",
        type=Path,
        default=Path(
            "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/"
            "agent-tools/94b26157-40e2-40f5-99ab-a3a39ae2a480.txt"
        ),
    )
    p.add_argument(
        "--dzen-backup",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-backup-2026-08-21_01-56-01.json"),
    )
    return run(p.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
