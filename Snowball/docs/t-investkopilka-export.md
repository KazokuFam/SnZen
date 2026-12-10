# Export prepare: `T_Инвесткопилка` → Dzen `И_Т_Копилка`

Generated: **2026-12-10 13:57 Europe/Moscow**

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-17 «Выгрузка T_Инвесткопилка» |
| Snowball portfolio | `T_Инвесткопилка` |
| portfolioId | `8c555f9f-ae80-4b9b-872b-4f6640b396c4` |
| Dzen account | `И_Т_Копилка` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-investkopilka.xlsx` |
| Ops rows | **669** |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** |
| Tags on invest ops | **132/132** start with `#Assets #ETF #TRUR` |
| Ready for load | **loaded** 2026-12-10 14:50 Europe/Moscow — see `t-investkopilka-load.md` |

## Merchants (exact names)

| Instrument | Контрагент |
|---|---|
| `TRUR` | `TRUR Вечный портфель` |

## Summary by type (xlsx vs live Dzen)

Live = backup `dzenanalytics-backup-2026-12-07_23-29-54` on `И_Т_Копилка` (533 transfers + 4 НДФЛ; **0** invest).  
Δ = Dzen − Snowball.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 0.00 | 0.00 | 0.00 |
| Актив (покупка) | 10 424.59 | 0.00 | -10 424.59 |
| Комиссия | 0.00 | 0.00 | 0.00 |
| Дивиденды | 0.00 | 0.00 | 0.00 |
| Купоны | 0.00 | 0.00 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 109.00 | 109.00 | 0.00 |
| Перевод | 10 568.32 | 10 568.32 | 0.00 |
| **Σ** | **21 101.91** | **10 677.32** | **-10 424.59** |

On load, expect transfers + НДФЛ skipped as already in Dzen; post **132** TRUR buys.

## Asset-level (qty from holdings)

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| TRUR | 1390 | 10 424.59 / 0 / -10 424.59 | — | — | — | — | — | — |

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash in from Tinkoff) | 533 |
| Инвестиции / Актив (buys) | 132 |
| Госуслуги / НДФЛ | 4 |
| **Σ** | **669** |

## Ready checklist

- [x] Snowball API cache (`agent-tools-t-investkopilka`)
- [x] Synth CSV (665 rows: 533 CASH_IN + 132 BUY); no STOCK_AS_DIVIDEND
- [x] Merchants mapped (`TRUR Вечный портфель`); **0** new / **0** yellow
- [x] Tags refreshed (TRUR ensure-row); invest comments tagged
- [x] External accruals: none
- [x] Type + asset reconcile in this report
- [x] Account-map row appended
- [x] Loaded — see `docs/t-investkopilka-load.md` (Δ=0)

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-investkopilka.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_T_Инвесткопилка_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-investkopilka`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
