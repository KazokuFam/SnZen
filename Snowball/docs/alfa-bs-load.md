# Load + reconcile: `Альфа_11348798 (БС)` ↔ `И_Альфа_БС`

Generated: **2026-12-10 12:20 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Tracker | SNO-15 «Выгрузка Альфа_БС» |
| Snowball portfolio | `Альфа_11348798 (БС)` (`0197e6f9-ee64-7d33-a84e-de84133a3c82`) |
| Dzen account | `И_Альфа_БС (RUR) 30601810800131348798` (`41b195c4-35c9-4867-a482-93a4a9851c82`) |
| External cash | `Альфа-банк` |
| Snowball SoT | `dzenanalytics-import-2026-12-10-alfa-bs.xlsx` (**59** ops) |
| Dzen | Zenmoney MCP live (**59** ops) |
| Merchants created | **0** |
| Tags refresh | **129** counterparties (from 2065/2263 tagged inv txs) |
| Posted this load | **52** created |
| Skipped | **7** already in Dzen (5 transfers + 2 sells) |
| Post-load cleanup | deleted **6** gift-promo leftovers + **4** untagged plugin buy/fee dups (date+1); restored **1** MAGE sell that had been skipped-then-deleted |
| Errors / blockers | **0** |

## Summary by type

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 165.85 | 165.85 | 0.00 |
| Актив (покупка) | 5 416.52 | 5 416.52 | 0.00 |
| Комиссия | 5.57 | 5.57 | 0.00 |
| Дивиденды | 329.58 | 329.58 | 0.00 |
| Купоны | 443.94 | 443.94 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 27.00 | 27.00 | 0.00 |
| Перевод | 5 000.00 | 5 000.00 | 0.00 |
| **Σ** | **11 388.46** | **11 388.46** | **0.00** |

## Material gaps (Dzen − Snowball)

None — type totals match within 0.01.

## Asset-level table

Per ticker/ISIN: Snowball SoT vs Dzen. Qty from Snowball holdings.

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| (НДФЛ без тикера) | 0 | — | — | — | — | — | 4.00/4.00/0.00 | — |
| AFKS | 0 | — | 12.52/12.52/0.00 | 16.34/16.34/0.00 | — | — | — | — |
| AKHT | 5 | 539.75/539.75/0.00 | — | — | — | — | — | — |
| AKMP | 50 | 54.82/54.82/0.00 | — | — | — | — | — | — |
| BLNG | 0 | — | 34.38/34.38/0.00 | 37.59/37.59/0.00 | — | — | — | — |
| CBOM | 0 | — | 13.18/13.18/0.00 | 14.39/14.39/0.00 | — | — | — | — |
| IRAO | 500 | 1 428.50/1 428.50/0.00 | — | 128.57/128.57/0.00 | — | 4.29/4.29/0.00 | 17.00/17.00/0.00 | — |
| MAGE | 0 | — | 14.50/14.50/0.00 | 15.00/15.00/0.00 | — | — | — | — |
| MSNG | 0 | — | 24.98/24.98/0.00 | 29.51/29.51/0.00 | — | — | — | — |
| RU000A10CZB9 | 0 | 1 003.45/1 003.45/0.00 | 37.00/37.00/0.00 | — | 155.40/155.40/0.00 | 0.11/0.11/0.00 | — | — |
| RU000A10EA08 | 2 | 2 000.00/2 000.00/0.00 | — | — | 288.54/288.54/0.00 | — | — | — |
| SGZH | 0 | — | 29.29/29.29/0.00 | 39.63/39.63/0.00 | — | — | — | — |
| VTBR | 5 | 390.00/390.00/0.00 | — | 48.55/48.55/0.00 | — | 1.17/1.17/0.00 | 6.00/6.00/0.00 | — |

Дивиденды **329.58** = cash divs **177.12** + STOCK_AS_DIVIDEND gift lots **152.46** (booked under Дивиденды, not Buy).

## Load detail

| Kind / category | Posted | Skipped (already in Dzen) |
|---|---:|---:|
| expense / Инвестиции / Актив | 8 | 0 |
| income / Инвестиции / Актив | 6 | 2 |
| expense / Инвестиции / Комиссия | 5 | 0 |
| income / Инвестиции / Дивиденды | 9 | 0 |
| income / Инвестиции / Купоны | 21 | 0 |
| expense / Госуслуги / НДФЛ | 3 | 0 |
| xfer / Перевод | 0 | 5 |
| **Σ** | **52** | **7** |

Merchants: existing only (search/match). Comments prefixed `#Assets #Class #Issuer #Instrument`. Merchants created: **0**.

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-bs.xlsx`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-bs`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11348798_(БС)_2026-12-10.csv`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
- Export prepare: `docs/alfa-bs-export.md`
