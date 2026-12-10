# Export prepare: `Т_Акции, фонды` → Dzen `И_Т_Акции`

Generated: **2026-12-10 17:32 Europe/Moscow** (merchants remapped after Margo create)

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-18 «Выгрузка Т_Акции фонды» |
| Snowball portfolio | `Т_Акции, фонды` |
| portfolioId | `019bb881-f5c3-75d4-99c7-dc9621d3fa7f` |
| Dzen account | `И_Т_Акции` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Ops rows | **410** (**398** loadable + **12** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** |
| Ready for load | **yes** (wait for «Загружай») |

## Merchants (exact live Zenmoney names)

| Ticker | Контрагент | xlsx rows |
|---|---|---:|
| `TATNP` | `TATNP Татнефть` | 2 |
| `MAGN` | `MAGN ММК` | 2 |
| `ETLN` | `ETLN Эталон` | 4 |
| `TKVM` | `TKVM Квадратные метры` | 2 |

Verified via Zenmoney `search_merchants` (exact match). Never created.

## DO_NOT_LOAD — full list (12)

Unchanged from prior re-export. Orange + Проверка column.

| Date | Type in xlsx | Amount | Flag | Note |
|---|---|---:|---|---|
| 2026-10-23 | Доход / Актив (SBERP ×71 @0) | 0.00 | `ASSET_XFER` | Перевод в Сбер |
| 2026-03-11 | Перевод (Cash_Out) | 100.00 | `CASH_XFER` | Перевод денег между счетами |
| 2025-08-18 | Расход / Актив (IRAO ×1600) | 5 069.60 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A1017J5 ×47) | 36 880.90 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A1053W3 ×19) | 18 867.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A10C2L4 ×6) | 6 066.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (SU26233RMFS5 ×10) | 5 938.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (UNAC ×1000) | 527.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход (Cash_Gain) | 5 596.60 | `ASSET_XFER` | Перевод активов IRAO и UNAC |
| 2025-07-18 | Расход (Cash_Expense) | 67 751.90 | `ASSET_XFER` | Перевод активов (bond companion) |
| 2025-07-18 | Расход (Cash_Expense) | 4.02 | `BALANCE_ADJ` | Корректировка баланса на 03.06.2026 |
| 2023-02-02 | Перевод (Cash_In ~0) | 0.00 | `BALANCE_ADJ` | корректировки баланса по этой валюте |

## Summary by type (loadable xlsx vs live Dzen)

Live = backup `dzenanalytics-backup-2026-12-07_23-29-54` on `И_Т_Акции`.  
Δ = Dzen − Snowball loadable.

| Тип | Snowball (loadable) | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 42 773.56 | 0.00 | -42 773.56 |
| Актив (покупка) | 339 185.76 | 100 738.34 | -238 447.42 |
| Комиссия | 147.35 | 65.33 | -82.02 |
| Дивиденды | 157.76 | 3.51 | -154.25 |
| Купоны | 10 588.62 | 8 249.50 | -2 339.12 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 1 622.00 | 820.00 | -802.00 |
| Перевод | 299 807.98 | 298 807.98 | -1 000.00 |
| **Σ** | **694 283.03** | **408 684.66** | **-285 598.37** |

## Xlsx composition

| | n |
|---|---:|
| Loadable | 398 |
| `DO_NOT_LOAD\|ASSET_XFER` | 9 |
| `DO_NOT_LOAD\|CASH_XFER` | 1 |
| `DO_NOT_LOAD\|BALANCE_ADJ` | 2 |
| **Σ** | **410** |

## Ready checklist

- [x] Snowball API cache (post-correction)
- [x] DO_NOT_LOAD flags (12) incl. SBERP «Перевод в Сбер»
- [x] Merchants mapped exact live names; **0** new / **0** yellow
- [x] Type reconcile in this report
- [x] Account-map row refreshed
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Акции_фонды_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-stocks-funds`
- PR: https://github.com/KazokuFam/SnZen/pull/3
