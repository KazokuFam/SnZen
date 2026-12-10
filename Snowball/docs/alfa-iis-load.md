# Load + reconcile: `Альфа_11375658 (ИИС)` ↔ `И_Альфа_ИИС`

Generated: **2026-12-10 12:58 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Tracker | SNO-16 «Выгрузка Альфа_ИИС» |
| Snowball portfolio | `Альфа_11375658 (ИИС)` (`0197e6fb-32ec-7621-bbc9-5d73cd8072ef`) |
| Dzen account | `И_Альфа_ИИС (RUR) 30601810900131375658` (`3956d092-1639-4440-874e-2e64a38dc359`) |
| External cash | `Альфа-банк` |
| Snowball SoT | `dzenanalytics-import-2026-12-10-alfa-iis.xlsx` (**80** ops) |
| Dzen | Zenmoney MCP live (**80** ops) |
| Merchants created | **0** |
| Tags refresh | **126** counterparties (live invest leafs + IIS ensure-rows) |
| Posted this load | **69** created |
| Updated | **4** (tags on early buys/coupon + CJ92 merchant `RU000A100Q35` → `RU000A10CJ92…`) |
| Skipped | **7** already in Dzen (transfers) |
| Errors / blockers | **0** |

## Summary by type

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 1 822.00 | 1 822.00 | 0.00 |
| Актив (покупка) | 9 961.47 | 9 961.47 | 0.00 |
| Комиссия | 17.12 | 17.12 | 0.00 |
| Дивиденды | 0.00 | 0.00 | 0.00 |
| Купоны | 1 580.22 | 1 580.22 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 0.00 | 0.00 | 0.00 |
| Перевод | 7 100.00 | 7 100.00 | 0.00 |
| **Σ** | **20 480.81** | **20 480.81** | **0.00** |

## Material gaps (Dzen − Snowball)

None — type totals match within 0.01. Untagged invest ops: **0**. Wrong-ISIN `RU000A100Q35` on account: **0** after update.

## Asset-level table

Per ticker/ISIN: Snowball SoT vs Dzen. Qty from Snowball holdings.

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| RU000A10C6W2 | 1 | 1000/1000/0 | — | — | 203.84/203.84/0 | — | — | — |
| RU000A10CCG7 | 0 | 1973.50/1973.50/0 | 1822/1822/0 | — | 195.00/195.00/0 | 8.28/8.28/0 | — | — |
| RU000A10CJ92 | 2 | 1958.75/1958.75/0 | — | — | 476.76/476.76/0 | 2.83/2.83/0 | — | — |
| RU000A10DZK8 | 2 | 2020.24/2020.24/0 | — | — | 351.78/351.78/0 | — | — | — |
| RU000A10EC63 | 2 | 2008.98/2008.98/0 | — | — | 299.20/299.20/0 | 6.01/6.01/0 | — | — |
| RU000A10FWA1 | 1 | 1000/1000/0 | — | — | 53.64/53.64/0 | — | — | — |

## Load detail

| Kind / category | Posted | Skipped (already in Dzen) | Updated |
|---|---:|---:|---:|
| expense / Инвестиции / Актив | 5 | 0 | 3 |
| income / Инвестиции / Актив | 1 | 0 | 0 |
| expense / Инвестиции / Комиссия | 4 | 0 | 0 |
| income / Инвестиции / Купоны | 59 | 0 | 1 |
| xfer / Перевод | 0 | 7 | 0 |
| **Σ** | **69** | **7** | **4** |

Merchants: existing only (`search_merchants` exact name). Comments prefixed `#Assets #Bonds #Issuer #ISIN`. Merchants created: **0**.

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-iis.xlsx`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-iis`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11375658_(ИИС)_2026-12-10.csv`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
- Export prepare: `docs/alfa-iis-export.md`
