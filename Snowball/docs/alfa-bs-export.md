# Export prepare: `Альфа_11348798 (БС)` → Dzen `И_Альфа_БС`

Generated: **2026-12-10 12:15 Europe/Moscow**

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-15 «Выгрузка Альфа_БС» |
| Snowball portfolio | `Альфа_11348798 (БС)` |
| portfolioId | `0197e6f9-ee64-7d33-a84e-de84133a3c82` |
| Dzen account | `И_Альфа_БС (RUR) 30601810800131348798` |
| External cash | `Альфа-банк` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-bs.xlsx` |
| Ops rows | **59** |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| Ready for load | **yes** (wait for «Загружай») |

## Answer: buy gap = «Выплата в виде акций» / STOCK_AS_DIVIDEND

**Yes.** File Buy was **152.46** high because seven API `Buy` rows are gift/stock-as-dividend lots. Snowball UI counts them in **Начисления (Accruals)**, not Buy.

| Ticker | Date | Valuation (`totalAmount`) |
|---|---|---:|
| SGZH | 2025-07-23 | 22.83 |
| MAGE | 2025-07-23 | 15.00 |
| AFKS | 2025-07-23 | 16.34 |
| CBOM | 2025-07-29 | 14.39 |
| SGZH | 2025-08-27 | 16.80 |
| MSNG | 2025-08-27 | 29.51 |
| BLNG | 2026-01-14 | 37.59 |
| **Σ** | | **152.46** |

| Card | Before fix | After fix | Snowball UI |
|---|---:|---:|---:|
| Buy | 5 568.98 | **5 416.52** | **5 416.52** |
| Accruals (div+coupon) | 621.06 | **773.52** | **773.52** |
| Sell | 165.85 | 165.85 | 165.85 |
| Fee | 5.57 | 5.57 | 5.57 |
| Tax | 27.00 | 27.00 | 27.00 |
| Deposit | 5 000.00 | 5 000.00 | 5 000.00 |

NKD on bond buy CZB9 is only **+3.45** inside the paid-buy total — **not** the 152.46 gap.

## Summary by type (xlsx vs live Dzen)

| Тип | Snowball UI / xlsx | Dzen live | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 165.85 | 94.47 | -71.38 |
| Актив (покупка) | 5 416.52 | 984.57 | -4 431.95 |
| Комиссия | 5.57 | 1.17 | -4.40 |
| Дивиденды | 329.58 | 0.00 | -329.58 |
| Купоны | 443.94 | 0.00 | -443.94 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 27.00 | 0.00 | -27.00 |
| Перевод | 5 000.00 | 5 034.38 | 34.38 |
| **Σ** | **11 388.46** | **6 114.59** | **-5 273.87** |

Дивиденды 329.58 = cash divs 177.12 + STOCK_AS_DIVIDEND 152.46.

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash in from Альфа-банк) | 5 |
| Инвестиции / Актив (buys, paid only) | 8 |
| Инвестиции / Актив (sells) | 8 |
| Инвестиции / Комиссия | 5 |
| Инвестиции / Дивиденды (cash + stock-as-div) | 9 |
| Инвестиции / Купоны | 21 |
| Госуслуги / НДФЛ | 3 |
| **Σ** | **59** |

## Fix

- Synth CSV: gift buys → `STOCK_AS_DIVIDEND` + Note `Выплата в виде акций` (`DoNotAdjustCash=True`)
- `cifra_to_dzen.py`: skip those from Buy; book under Дивиденды at API `totalAmount`; C6YE `profit==totalAmount` API signature still detected

## Sources

- API cache: `…/agent-tools-alfa-bs`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11348798_(БС)_2026-12-10.csv`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
