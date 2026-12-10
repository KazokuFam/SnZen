# Export prepare: `Т_Акции, фонды` → Dzen `И_Т_Акции`

Generated: **2026-12-10 15:05 Europe/Moscow**

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-18 «Выгрузка Т_Акции фонды» |
| Snowball portfolio | `Т_Акции, фонды` |
| portfolioId | `019bb881-f5c3-75d4-99c7-dc9621d3fa7f` |
| Dzen account | `И_Т_Акции` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Ops rows | **411** (399 loadable + **12** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **4** (blocker — see below) |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** detected |
| Ready for load | **NO** — create 4 merchants, then re-prepare; wait «Загружай» |

## Blocker: missing Dzen merchants

Never create. Please add (or confirm exact names) in Dzen, then re-run prepare:

| Need (instrument) | Suggested Контрагент | Why |
|---|---|---|
| `TATNP` | `Татнефть TATNP` | Buy 2026-12-07; must contain ticker (not АЗС «Татнефть») |
| `MAGN` | `ММК MAGN` | Buy 2025-11-17 |
| `ETLN` | `Эталон ETLN` | Buy/Sell 2026 |
| `TKVM` | `Квадратные метры TKVM` | Buys 2025-03 |

## DO_NOT_LOAD — transfers & balance adjustments

Orange rows in xlsx; column **Проверка** = `DO_NOT_LOAD|…`. **Not in load set.**

### Balance adjustments (Margo)

| Date | Snowball | Amount | Flag | Note |
|---|---|---:|---|---|
| 2023-02-02 | Cash_Out / Withdrawal RUB | 9 592.81 | `BALANCE_ADJ` | корректировки баланса по этой валюте |
| 2023-02-02 | Buy SBERP 71 × 157.97 | 11 215.87 | `BALANCE_ADJ` | корректировки баланса по этому активу |
| 2025-07-18 | Cash_Expense | 4.02 | `BALANCE_ADJ` | Корректировка баланса на 03.06.2026 |

### Asset / cash transfers

| Date | Kind | Instrument / cash | Amount | Flag | Note |
|---|---|---|---:|---|---|
| 2025-07-18 | Sell | `RU000A1017J5` ×47 | 36 880.90 | `ASSET_XFER` | Перевод активов (→ likely Сбер / bonds) |
| 2025-07-18 | Sell | `RU000A1053W3` ×19 | 18 867.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Sell | `RU000A10C2L4` ×6 | 6 066.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Sell | `SU26233RMFS5` ×10 | 5 938.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Cash_Expense | RUB | 67 751.90 | `ASSET_XFER` | Перевод активов (bond companion) |
| 2025-07-18 | Buy | `UNAC` ×1000 | 527.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Cash_Gain | RUB | 5 596.60 | `ASSET_XFER` | Перевод активов IRAO и UNAC |
| 2025-08-18 | Buy | `IRAO` ×1600 | 5 069.60 | `ASSET_XFER` | Перевод активов |
| 2026-03-11 | Cash_Out | RUB | 100.00 | `CASH_XFER` | Перевод денег между счетами |

Screenshot phrase «Перевод в Сбер» is not a separate Snowball note in the capital CSV; the 2025-07-18 bond outs are the matching asset transfers out of this portfolio.

**Skip Σ in prepare file:** buys 16 812.47 + sells 67 751.90 + cash adj/xfer 9 696.83 (incl. 9 592.81 + 100 + 4.02) + cash companions 73 348.50 (gain/expense legs already listed).

## Summary by type (loadable xlsx vs live Dzen)

Live = backup `dzenanalytics-backup-2026-12-07_23-29-54` on `И_Т_Акции` (**200** ops).  
Δ = Dzen − Snowball loadable. Excludes `DO_NOT_LOAD` rows from Snowball side.

| Тип | Snowball (loadable) | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 63 582.24 | 0.00 | -63 582.24 |
| Актив (покупка) | 339 185.76 | 100 738.34 | -238 447.42 |
| Комиссия | 147.35 | 65.33 | -82.02 |
| Дивиденды | 157.76 | 3.51 | -154.25 |
| Купоны | 10 588.62 | 8 249.50 | -2 339.12 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 1 622.00 | 820.00 | -802.00 |
| Перевод | 299 807.98 | 298 807.98 | -1 000.00 |
| **Σ** | **715 091.71** | **408 684.66** | **-306 407.05** |

Перевод Δ −1 000: backup ends 2026-12-07; Snowball still has a later +1 000 Cash_In.

## Asset-level (qty from holdings; loadable S / Dzen 0 / Δ)

Top instruments (Dzen invest side mostly empty → Δ ≈ −Snowball):

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ |
|---|---:|---|---|---|---|---|
| MTSS | 260 | 48 939.50 / 0 / -48 939.50 | 1 846 / 0 / -1 846 | — | — | 19.58 / 0 / -19.58 |
| RU000A1017J5 | 0 | 36 927.61 / 0 / -36 927.61 | — | — | 5 277.68 / 0 / -5 277.68 | 14.67 / 0 / -14.67 |
| RU000A1053W3 | 0 | 29 743.62 / 0 / -29 743.62 | 13 384 / 0 / -13 384 | — | 4 641.70 / 0 / -4 641.70 | 13.11 / 0 / -13.11 |
| RUAL | 480 | 22 728.35 / 0 / -22 728.35 | 6 934.50 / 0 / -6 934.50 | — | — | 15.17 / 0 / -15.17 |
| IRAO | 7700 | 19 799.70 / 0 / -19 799.70 | 5 109.42 / 0 / -5 109.42 | — | — | 9.69 / 0 / -9.69 |
| MOEX | 120 | 18 550 / 0 / -18 550 | 794.60 / 0 / -794.60 | — | — | 7.42 / 0 / -7.42 |
| TATNP | 30 | 15 780 / 0 / -15 780 | — | — | — | 6.31 / 0 / -6.31 |
| TMOS | 2272 | 12 992.45 / 0 / -12 992.45 | — | — | — | — |

Bond buys stay in loadable history; transfer **sells** are `DO_NOT_LOAD` (positions left this Snowball account without a real market sell).

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash, loadable) | 107 |
| Перевод / cash `DO_NOT_LOAD` | 2 |
| Инвестиции / Актив (loadable) | 142 |
| Инвестиции / Актив `DO_NOT_LOAD` | 8 |
| Инвестиции / Комиссия | 106 |
| Инвестиции / Дивиденды | 23 |
| Инвестиции / Купоны | 17 |
| Госуслуги / НДФЛ | 4 |
| Uncategorised cash gain/expense `DO_NOT_LOAD` | 2 |
| **Σ** | **411** |

## Ready checklist

- [x] Snowball API cache (`agent-tools-t-stocks-funds`)
- [x] Synth CSV with transfer/adj Notes
- [x] `DO_NOT_LOAD` flags (orange + Проверка) for transfers + balance adj
- [ ] Merchants: **4 missing** — stop
- [ ] Tags refresh after merchants exist
- [x] Type + asset reconcile in this report
- [x] Account-map row appended
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Акции_фонды_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-stocks-funds`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
