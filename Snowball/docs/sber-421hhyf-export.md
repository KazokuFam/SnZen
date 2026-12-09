# Export + reconcile: `Сбер_421HHYF (Инвесткопилка)` → Dzen xlsx

Generated: **2026-12-10 00:39 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Snowball portfolio | `Сбер_421HHYF (Инвесткопилка)` |
| portfolioId | `6ff0599b-bd06-46ee-8e3b-6b17a6a42c95` |
| Dzen account | `И_Сбер_копилка` (not `И_Сбер_421HHZ3`) |
| External cash | `Сбер` |
| Path | **BLOCKED** — NAS xlsx not written |
| Draft (tmp only) | `/tmp/dzenanalytics-import-2026-12-10-sber-421hhyf.BLOCKED.xlsx` (**66** ops) |
| Synth CSV | `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHYF_(Инвесткопилка)_2026-12-10.csv` |
| Missing payees / new merchants | **1** — **stopped** (never create) |
| Tags refreshed | yes (2026-12-10 00:39 Europe/Moscow) |
| Merchants created | **0** |
| Snowball cash | **14.03** |
| Dzen live ops | **22** |

## STOP — missing merchants

| Ticker | Would-be payee | Status |
|---|---|---|
| SAFE | `БПИФ Первая Консерватив SAFE` | **MISSING** in Dzen `search_merchants` / template directory (only unrelated `Safe Travels`) |

Create a Dzen merchant containing ticker `SAFE` (e.g. bare `SAFE` or `SAFE БПИФ Первая Консерватив`), then resume export.

## Summary by type

Pre-load: Snowball API SoT vs live Dzen `И_Сбер_копилка`.

| Актив (продажа) | 0.00 | 0.00 | 0.00 |
| Актив (покупка) | 10 983.45 | 0.00 | -10 983.45 ** |
| Комиссия | 2.54 | 0.00 | -2.54 ** |
| Дивиденды | 0.00 | 0.00 | 0.00 |
| Купоны | 0.00 | 0.00 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 0.00 | 0.00 | 0.00 |
| Перевод | 11 000.00 | 11 000.00 | 0.00 |
| **Σ** | **21 985.99** | **11 000.00** | **-10 985.99** |

## Material gaps (Dzen − Snowball)

Dzen lags / differs until SAFE merchant exists and xlsx is loaded. Catch-up blocked.

## Asset-level table

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| SAFE | 665 | 10 983.45/0.00/-10 983.45 | — | — | — | 2.54/0.00/-2.54 | — | — |

## Merchant match

| Instrument | Existing Dzen merchant | Created |
|---|---|---|
| SAFE | — | **no (stopped)** |

## Xlsx composition (draft only; not on NAS)

| Type / category | n |
|---|---:|
| Перевод (cash in from Сбер) | 22 |
| Инвестиции / Актив (buys) | 22 |
| Инвестиции / Комиссия | 22 |
| **Σ** | **66** |

## Sources

- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-sber-421hhyf`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHYF_(Инвесткопилка)_2026-12-10.csv`
- Template: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
