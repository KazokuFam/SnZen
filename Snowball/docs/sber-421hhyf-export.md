# Export + reconcile: `Сбер_421HHYF (Инвесткопилка)` → Dzen xlsx

Generated: **2026-12-10 00:40 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Snowball portfolio | `Сбер_421HHYF (Инвесткопилка)` |
| portfolioId | `6ff0599b-bd06-46ee-8e3b-6b17a6a42c95` |
| Dzen account | `И_Сбер_копилка` (not `И_Сбер_421HHZ3`) |
| External cash | `Сбер` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-sber-421hhyf.xlsx` |
| Ops rows | **66** |
| Missing payees / new merchants | **0** |
| Tags refreshed | yes (2026-12-10 00:40 Europe/Moscow) |
| Merchants created | **0** |
| Snowball cash | **14.03** |
| Dzen live ops | **22** |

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

Transfers already match. Buys/fees not yet in Dzen — ready to load from xlsx. No merchant blockers.

## Asset-level table

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| SAFE | 665 | 10 983.45/0.00/-10 983.45 | — | — | — | 2.54/0.00/-2.54 | — | — |

## Merchant match

| Instrument | Dzen merchant | Created |
|---|---|---|
| SAFE | `SAFE Фонд Консервативный смарт` | no (existing; Margo) |

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash in from Сбер) | 22 |
| Инвестиции / Актив (buys) | 22 |
| Инвестиции / Комиссия | 22 |
| **Σ** | **66** |

## Sources

- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-sber-421hhyf`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHYF_(Инвесткопилка)_2026-12-10.csv`
- Template: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx` (+ `SAFE Фонд Консервативный смарт` directory row for this export)
- Tags: `docs/snowball-dzen-counterparty-tags.md`
