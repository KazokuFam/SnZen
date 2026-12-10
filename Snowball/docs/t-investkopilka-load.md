# Load + reconcile: `T_Инвесткопилка` ↔ `И_Т_Копилка`

Generated: **2026-12-10 14:50 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Tracker | SNO-17 «Выгрузка T_Инвесткопилка» |
| Snowball portfolio | `T_Инвесткопилка` (`8c555f9f-ae80-4b9b-872b-4f6640b396c4`) |
| Dzen account | `И_Т_Копилка` (`f451d2a2-cca2-4002-bb47-0d88ed511da4`) |
| External cash | `Tinkoff` (`56446950-a56e-41ef-8e07-6e5dc4e2b8e1`) |
| Snowball SoT | `dzenanalytics-import-2026-12-10-t-investkopilka.xlsx` (**669** ops) |
| Dzen | Zenmoney MCP live (**669** ops) |
| Merchants created | **0** |
| Tags refresh | **126** counterparties; **2322** tagged rows (2026-12-10 14:50 Europe/Moscow) |
| Posted this load | **132** created (TRUR buys) |
| Skipped | **537** already in Dzen (533 transfers + 4 НДФЛ) |
| Errors / blockers | **0** |

## Summary by type

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 0.00 | 0.00 | 0.00 |
| Актив (покупка) | 10 424.59 | 10 424.59 | 0.00 |
| Комиссия | 0.00 | 0.00 | 0.00 |
| Дивиденды | 0.00 | 0.00 | 0.00 |
| Купоны | 0.00 | 0.00 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 109.00 | 109.00 | 0.00 |
| Перевод | 10 568.32 | 10 568.32 | 0.00 |
| **Σ** | **21 101.91** | **21 101.91** | **0.00** |

## Material gaps (Dzen − Snowball)

None — type totals match within 0.01. Untagged invest ops: **0**. Wrong merchant on buys: **0**.

## Asset-level table

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| TRUR | 1390 | 10 424.59 / 10 424.59 / 0 | — | — | — | — | — | — |

## Load detail

| Kind / category | Posted | Skipped (already in Dzen) |
|---|---:|---:|
| expense / Инвестиции / Актив | 132 | 0 |
| expense / Госуслуги / НДФЛ | 0 | 4 |
| xfer / Перевод | 0 | 533 |
| **Σ** | **132** | **537** |

Merchant: `TRUR Вечный портфель` (existing; `search_merchants` exact). Comments `#Assets #ETF #TRUR`. Merchants created: **0**.

Note: first upsert attempted **121** transfers that failed exact date-fingerprint match vs live (Snowball vs Dzen date drift, sum **2 350.03**). Those duplicates were deleted immediately; final live state keeps the pre-existing **533** transfers only.

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-investkopilka.xlsx`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-investkopilka`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_T_Инвесткопилка_2026-12-10.csv`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
- Export prepare: `docs/t-investkopilka-export.md`
