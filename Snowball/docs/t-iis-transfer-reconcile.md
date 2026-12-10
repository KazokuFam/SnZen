# Transfer reconcile: `Т_ИИС` ↔ `И_Т_ИИС`

Generated: **2026-12-11 01:31 Europe/Moscow** (after DNA invest-OUT revert)

**Snowball = source of truth. No invented bank Перевод. No DNA OUTs on invest.**

## Screenshots bridge (after fix)

| Source | Number | Meaning |
|---|---:|---|
| Snowball UI **Перевод** | **7 267 587,11** | Cash transfers (xlsx IN) |
| Dzen UI **ПЕРЕВОДЫ +** | **+7 267 587,11** | **Net** IN − OUT (= cash IN; DNA outs removed) |
| Gap | **0** | — |

Earlier screenshot **+7 261 909,42** was IN − DNA OUT **5 677,69**; those DNA legs are **reverted**.

## Net vs gross

| Metric | Snowball | Dzen live | Δ |
|---|---:|---:|---:|
| IN | 7 267 587.11 | 7 267 587.11 | **0.00** |
| OUT | 0.00 | **0.00** | **0.00** |
| **Net** | **7 267 587.11** | **7 267 587.11** | **0.00** |

Fingerprint: **35**/35 xlsx; DNA invest OUTs **0**.

## DNA policy

- Invest: keep gross **Дивиденды + НДФЛ** — never convert invest accruals to Перевод.
- Bank: DNA matching Tinkoff incomes stay **Дивиденды** (bank-side equivalent; dual-leg Перевод invest→bank would create forbidden invest OUT).
- Misses: do not invent.

### Former convert (reverted)

| Date | Ticker | Net | Status |
|---|---|---:|---|
| 2026-10-07 | OZPH | 30.3 | reverted → Tinkoff Дивиденды |
| 2026-08-04 | VTBR | 974.65 | reverted → Tinkoff Дивиденды |
| 2026-07-23 | MOEX | 851.5 | reverted → Tinkoff Дивиденды |
| 2026-07-13 | OZPH | 15.9 | reverted → Tinkoff Дивиденды |
| 2026-06-08 | OZPH | 15.9 | reverted → Tinkoff Дивиденды |
| 2026-01-15 | OZPH | 16.9 | reverted → Tinkoff Дивиденды |
| 2025-10-09 | OZPH | 14.54 | reverted → Tinkoff Дивиденды |
| 2025-07-25 | MOEX | 1136.5 | reverted → Tinkoff Дивиденды |
| 2025-07-25 | VTBR | 2588.7 | reverted → Tinkoff Дивиденды |
| 2025-07-08 | OZPH | 16.6 | reverted → Tinkoff Дивиденды |
| 2025-06-09 | OZPH | 16.2 | reverted → Tinkoff Дивиденды |
| **Σ** | | **5677.69** | |

### DNA misses

| Date | Ticker | Gross | Tax | Net |
|---|---|---:|---:|---:|
| 2025-01-13 | OZPH | 12.6 | 2.0 | 10.6 |
| 2024-06-28 | MOEX | 867.5 | 113.0 | 754.5 |

## Mismatches beyond DNA

**None.**

## Checks

| Check | Result |
|---|---|
| Invented bank Перевод | **0** |
| DNA invest→Перевод OUT | **0** (reverted) |
| Tinkoff DNA txs | **11**/11 pure Дивиденды + merchant + comment |
| Dzen net = SB cash | **yes** |
