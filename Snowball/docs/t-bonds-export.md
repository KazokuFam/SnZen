# Export prepare: `Т_Облигации` → Dzen `И_Т_Облигации`

Generated: **2026-12-10 21:05 Europe/Moscow** (merchants remapped + «Начисляется на другой счет» column)

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-19 «Выгрузка Т_Облигации» |
| Snowball portfolio | `Т_Облигации` |
| portfolioId | `019bb886-0c07-7e29-afce-104f42e31def` |
| Dzen account | `И_Т_Облигации` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-bonds.xlsx` |
| Ops rows | **650** (**640** loadable + **10** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **0** |
| Merchants created | **0** (Margo created 3 in Dzen; remapped) |
| Col «Начисляется на другой счет» | **153** × `Да` (API `qty>profit` proxy; CSV DNA broken) |
| External auto-transfer tickers | **none** (`--auto-dividend-external` → `[]`; cashBalance 799.78 matches) |
| Ready for load | **yes** — wait «Загружай» |

## Merchants (exact live Zenmoney names)

| Instrument | Контрагент |
|---|---|
| `RU000A10BVW6` | `RU000A10BVW6` |
| `SIBN6P2` (holdings Custom) | `SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027` — **Купоны**, not Дивиденды |
| `UNAC` | `UNAC Объединенная авиастроительная корпорация` |

## «Начисляется на другой счет» column

Prepare flag (xlsx col L) for load-time bank-side **Перевод** candidates.

| Source | Role |
|---|---|
| CSV `DoNotAdjustCash` | Broken on Dec broker exports for accruals — not used |
| API `quantity > profit` | Proxy for UI dotted / «на другой счёт» (same as T stocks) |
| `--auto-dividend-external` | Cash recon → **0** tickers; net still matches portfolio cash |

**153** income rows (Купоны/Дивиденды) marked `Да`. On load: only convert to `Tinkoff` Перевод when net amount matches a bank receipt — do not invent bank ops. Tax crumbs (НДФЛ) stay on invest; not flagged.

## DO_NOT_LOAD — full list (10)

| Date | Type in xlsx | Контрагент | Amount | Flag | Note |
|---|---|---|---:|---|---|
| 2026-03-11 | Перевод (Cash_In) | — | 100.00 | `CASH_XFER` | Перевод денег между счетами |
| 2025-07-18 | Расход (Cash_Expense) | — | 5 596.60 | `ASSET_XFER` | Перевод активов IRAO и UNAC |
| 2025-07-18 | Доход (Cash_Gain) | — | 67 751.90 | `ASSET_XFER` | bond companion |
| 2025-07-18 | Доход / Актив (UNAC ×1000) | UNAC Объединенная авиастроительная корпорация | 527.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (IRAO ×1600) | Интер РАО IRAO | 5 069.60 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (SU26233 ×10) | ОФЗ 26233 купон… | 5 938.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (RU000A1017J5 ×47) | RU000A1017J5 SIBN купон… | 36 880.90 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (RU000A10C2L4 ×6) | RU000A10C2L4 Сэтл купон… | 6 066.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (RU000A1053W3 ×19) | RU000A1053W3 | 18 867.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход (Cash_Expense) | — | 2 148.95 | `BALANCE_ADJ` | Корректировка баланса на 03.06.2026 |

## Summary by type (xlsx loadable)

Dzen live not compared (prepare-only).

| Тип | Snowball (xlsx loadable) | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 8 222.40 | 0 | −8 222.40 |
| Актив (покупка) | 283 601.19 | 0 | −283 601.19 |
| Комиссия | 234.35 | 0 | −234.35 |
| Дивиденды | 70.75 | 0 | −70.75 |
| Купоны | 50 327.52 | 0 | −50 327.52 |
| Погашение | 30 000.00 | 0 | −30 000.00 |
| НДФЛ | 3 500.00 | 0 | −3 500.00 |
| Перевод | 339 883.59 | 0 | −339 883.59 |
| **Σ** | **715 840.00** | **0** | **−715 840.00** |

Accruals 50 327.52 + 70.75 = **50 398.27** (= API Dividend lines). SIBN6P2 moved from Дивиденды → **Купоны** (Σ 2 281.84). Only remaining Дивиденды = IRAO 70.75.

## Asset-level (loadable; qty = holdings)

| Asset | qty | buy | sell | div | coupon | fee | ndfl | redeem |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| RU000A10DS74 | 31 | 31 707.66 | — | — | 1 062.27 | 12.59 | 121.00 | — |
| RU000A10DA41 | 23 | 22 872.92 | — | — | 4 411.37 | 31.15 | 356.00 | — |
| RU000A10CLX3 | 20 | 20 000.90 | — | — | 4 502.16 | 23.37 | 320.00 | — |
| SIBN6P2 | 2 | 22 130.40 | — | — | 2 281.84 | 33.20 | — | — |
| RU000A10FQV9 | 18 | 18 230.00 | — | — | 801.36 | 7.23 | 83.00 | — |
| RU000A10CR50 | 15 | 15 000.00 | — | — | 3 265.80 | 22.50 | 241.00 | — |
| RU000A10CMR3 | 2 | 16 118.94 | — | — | 1 307.06 | 24.18 | 103.00 | — |
| RU000A106JC8 | 50 | 14 954.14 | 1 120.00 | — | 1 757.80 | 6.30 | 78.00 | — |
| RU000A10CFK2 | 10 | 10 021.00 | — | — | 5 669.00 | 2.00 | 134.00 | — |
| RU000A10ATR2 | 10 | 10 297.10 | — | — | 5 062.20 | 4.08 | 270.00 | — |
| RU000A10EC63 | 13 | 13 138.76 | — | — | 1 421.20 | 5.22 | 177.00 | — |
| RU000A10E655 | 10 | 9 996.80 | — | — | 1 685.00 | 9.50 | 176.00 | — |
| RU000A10FWZ8 | 10 | 9 954.50 | — | — | 443.70 | 3.97 | 53.00 | — |
| RU000A107W48 | 9 | 9 055.18 | — | — | 604.01 | 3.57 | 63.00 | — |
| RU000A10C3F4 | 6 | 6 000.00 | — | — | 3 166.14 | 9.00 | 83.00 | — |
| RU000A10C8T4 | 8 | 7 972.73 | — | — | 653.79 | 3.18 | 71.00 | — |
| RU000A10CMQ5 | 7 | 7 000.00 | — | — | 1 466.85 | 10.50 | 117.00 | — |
| RU000A106EZ0 | 0 | 6 738.13 | — | — | 690.20 | 2.68 | 60.00 | 7 000.00 |
| RU000A10CKY3 | 6 | 5 980.38 | — | — | 1 157.20 | 6.79 | 80.00 | — |
| IRAO | 500 | 6 524.90 | — | 70.75 | — | 2.62 | 9.00 | — |
| RU000A10BVW6 | 0 | 3 952.93 | 3 080.32 | — | 283.50 | 2.79 | — | — |
| RU000A10EQD0 | 0 | 4 013.23 | 4 022.08 | — | 216.96 | 3.20 | 27.00 | — |
| RU000A1017J5 | 47 | — | — | — | 4 190.05 | — | 218.00 | — |
| RU000A106HB4 | 0 | 3 792.32 | — | — | 235.36 | 1.50 | 26.00 | 4 000.00 |
| SU26233RMFS5 | 14 | 2 294.92 | — | — | 973.44 | 0.91 | 44.00 | — |
| RU000A10B7W1 | 2 | 2 282.56 | — | — | 362.52 | 0.90 | 40.00 | — |
| RU000A10D4V8 | 2 | 2 050.32 | — | — | 258.86 | 0.82 | 33.00 | — |
| RU000A10C2L4 | 6 | — | — | — | 1 635.06 | — | 117.00 | — |
| RU000A102952 | 1 | 900.47 | — | — | 99.72 | 0.35 | 9.00 | — |
| RU000A1053W3 | 0 | — | — | — | 663.10 | — | — | 19 000.00 |
| UNAC | 0 | 620.00 | — | — | — | 0.25 | — | — |

## Ready checklist

- [x] Merchants remapped; 0 missing / 0 created by export
- [x] SIBN6P2 → Купоны
- [x] DO_NOT_LOAD (10)
- [x] Col «Начисляется на другой счет» (153 Да via qty>profit)
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-bonds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Облигации_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-bonds`
- PR: https://github.com/KazokuFam/SnZen/pull/4
