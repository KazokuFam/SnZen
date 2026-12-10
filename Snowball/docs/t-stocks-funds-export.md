# Export prepare: `Т_Акции, фонды` → Dzen `И_Т_Акции`

Generated: **2026-12-10 17:26 Europe/Moscow** (re-export after Margo corrections)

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
| Missing payees / new merchants | **4** (blocker) |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** detected |
| Ready for load | **NO** — create 4 merchants; wait «Загружай» |

## Corrections reflected in this re-export

Snowball API re-pulled 2026-12-10 17:25 Europe/Moscow (`transactionCount=304`).

| Op Margo listed | Status in current Snowball |
|---|---|
| 2023-02-02 Cash_Out −9 592.81 balance adj | **Removed** from portfolio (no longer in API) |
| 2023-02-02 Buy SBERP 71×157.97 balance adj | **Removed** from portfolio |
| 2026-10-23 Sale SBERP 71 @0 «Перевод в Сбер» | **Present** — now marked `DO_NOT_LOAD\|ASSET_XFER` (was skipped before because proceeds=0) |

## Blocker: missing Dzen merchants

Never create. Still missing (backup + template):

| Need | Suggested Контрагент |
|---|---|
| `TATNP` | `Татнефть TATNP` |
| `MAGN` | `ММК MAGN` |
| `ETLN` | `Эталон ETLN` |
| `TKVM` | `Квадратные метры TKVM` |

Xlsx still produced with these rows yellow/`NEW` in missing list; do not load until merchants exist.

## DO_NOT_LOAD — full list (12)

Orange rows; column **Проверка**. Auto-detect via notes matching `корректировк*` / `Перевод активов` / `Перевод денег` / `Перевод в …`.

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
| 2023-02-02 | Перевод (Cash_In ~0) | 0.00 | `BALANCE_ADJ` | корректировки баланса по этой валюте (6.1e-07) |

## Summary by type (loadable xlsx vs live Dzen)

Live = backup `dzenanalytics-backup-2026-12-07_23-29-54` on `И_Т_Акции`.  
Δ = Dzen − Snowball loadable. `DO_NOT_LOAD` excluded from Snowball side.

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

Перевод Δ −1 000: backup ends 2026-12-07 vs later Cash_In in Snowball.

## Asset-level (qty from holdings; loadable S / Dzen≈0 / Δ)

| Asset | qty | buy S/D/Δ | sell S/D/Δ | notes |
|---|---:|---|---|---|
| MTSS | 260 | 48 939.50 / 0 / −… | present | |
| IRAO | 7700 | loadable buys only | transfer-in 1600 is DO_NOT_LOAD | |
| SBERP | 0 | real buys loadable | **71 @0 transfer DO_NOT_LOAD** | |
| TATNP | 30 | 15 780 / 0 / −… | — | merchant missing |
| MAGN | 50 | 1 218 / 0 / −… | — | merchant missing |
| ETLN | 0 | buy+sell loadable | — | merchant missing |
| TKVM | 180 | 657 / 0 / −… | — | merchant missing |
| UNAC | 1000 | — | — | only transfer buy → DO_NOT_LOAD |
| Bonds (1017J5/1053W3/C2L4/26233) | 0 | buys loadable | transfer sells DO_NOT_LOAD | |

## Xlsx composition

| | n |
|---|---:|
| Loadable | 398 |
| `DO_NOT_LOAD\|ASSET_XFER` | 9 |
| `DO_NOT_LOAD\|CASH_XFER` | 1 |
| `DO_NOT_LOAD\|BALANCE_ADJ` | 2 |
| **Σ** | **410** |

## Ready checklist

- [x] Re-fetched Snowball API cache after Margo corrections
- [x] Synth CSV + `DO_NOT_LOAD` (incl. SBERP «Перевод в Сбер» @0)
- [x] Zero-proceeds transfer sells no longer dropped
- [ ] Merchants TATNP/MAGN/ETLN/TKVM — still missing
- [x] Type reconcile in this report
- [x] Account-map row refreshed
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Акции_фонды_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-stocks-funds`
- PR: https://github.com/KazokuFam/SnZen/pull/3
