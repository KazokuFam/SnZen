# Export + reconcile: `Сбер_421HHZ3 (Акции)` → Dzen xlsx

Generated: **2026-12-10 00:20 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Snowball portfolio | `Сбер_421HHZ3 (Акции)` |
| portfolioId | `3314fe8e-07c0-432f-9505-dae7d3e3b311` |
| Dzen account | `И_Сбер_421HHZ3` (not `И_Сбер_копилка`) |
| External cash | `Сбер` |
| Path | **BLOCKED** — NAS xlsx not written |
| Draft (tmp only) | `/tmp/dzenanalytics-import-2026-12-10-sber-421hhz3.BLOCKED.xlsx` (**67** ops) |
| Synth CSV | `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHZ3_(Акции)_2026-12-10.csv` |
| Missing payees / new merchants | **2** — **stopped** (never create) |
| Tags refreshed | yes (2026-12-10 00:20 Europe/Moscow) |
| Snowball cash | **4 576.79** |
| Dzen live ops | **27** |

## STOP — missing merchants

| Ticker | Would-be payee | Status |
|---|---|---|
| SBRB | `SBRB ETF RUB Corporate Bond` | **MISSING** in Dzen `search_merchants` / template directory |
| SBLB | `БПИФ Первая Долгосроч. гособлиг. SBLB` | **MISSING** in Dzen `search_merchants` / template directory |

Also: **GLRX** stock resolves today to coupon merchant `RU000A10ATR2 GLRX купон…` instead of existing `GLRX Глоракс` — fix map/resolver before load even after SBRB/SBLB exist.

## Summary by type

Pre-load: Snowball API SoT vs live Dzen `И_Сбер_421HHZ3`.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 4 568.70 | 0.00 | -4 568.70 ** |
| Актив (покупка) | 54 985.88 | 10 849.00 | -44 136.88 ** |
| Комиссия | 23.24 | 6.97 | -16.27 ** |
| Дивиденды | 2 820.52 | 787.84 | -2 032.68 ** |
| Купоны | 0.00 | 0.00 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 419.00 | 0.00 | -419.00 ** |
| Перевод | 34 665.00 | 33 665.00 | -1 000.00 ** |
| **Σ** | **97 482.34** | **45 308.81** | **-52 173.53** |

## Material gaps (Dzen − Snowball)

Dzen lags Snowball across buys/sells/divs/fees/transfers (account partially posted historically). Full catch-up blocked until missing ETF merchants exist.

## Asset-level table

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| GLRX | 0 | 9 658.00/0.00/-9 658.00 | 4 568.70/0.00/-4 568.70 | — | — | 8.13/0.00/-8.13 | — | — |
| SBER | 23 | 6 358.70/0.00/-6 358.70 | — | 378.88/0.00/-378.88 | — | 3.82/0.00/-3.82 | 56.00/0.00/-56.00 | — |
| SBERP | 127 | 37 259.64/10 849.00/-26 410.64 | — | 2 441.64/787.84/-1 653.80 | — | 11.29/6.97/-4.32 | 363.00/0.00/-363.00 | — |
| SBLB | 60 | 725.54/0.00/-725.54 | — | — | — | — | — | — |
| SBRB | 55 | 984.00/0.00/-984.00 | — | — | — | — | — | — |

## Merchant match

| Instrument | Existing Dzen merchant | Created | Notes |
|---|---|---|---|
| SBER / SBERP | `Сбербанк SBER SBERP` | no | ok |
| GLRX | `GLRX Глоракс` (exists) | no | resolver currently picks wrong coupon merchant |
| SBRB | — | **no (stopped)** | missing |
| SBLB | — | **no (stopped)** | missing |

## Xlsx composition (draft only; not on NAS)

| Type / category | n |
|---|---:|
| Перевод (cash in from Сбер) | 14 |
| Инвестиции / Актив (buys) | 26 |
| Инвестиции / Актив (sells) | 1 |
| Инвестиции / Комиссия | 18 |
| Инвестиции / Дивиденды | 4 |
| Инвестиции / НДФЛ | 4 |
| **Σ** | **67** |

## Sources

- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-sber-421hhz3`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHZ3_(Акции)_2026-12-10.csv`
- Template: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx`
- Tags: `docs/snowball-dzen-counterparty-tags.md` (refreshed)
