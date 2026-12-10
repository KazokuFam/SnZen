# Export prepare: `Альфа_11375658 (ИИС)` → Dzen `И_Альфа_ИИС`

Generated: **2026-12-10 12:40 Europe/Moscow**

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-16 «Выгрузка Альфа_ИИС» |
| Snowball portfolio | `Альфа_11375658 (ИИС)` |
| portfolioId | `0197e6fb-32ec-7621-bbc9-5d73cd8072ef` |
| Dzen account | `И_Альфа_ИИС (RUR) 30601810900131375658` |
| External cash | `Альфа-банк` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-iis.xlsx` |
| Ops rows | **80** |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** (cash matches) |
| Tags on invest ops | **73/73** start with `#Assets` |
| Ready for load | **loaded** 2026-12-10 12:58 Europe/Moscow — see `alfa-iis-load.md` |

## Merchants (exact names)

| ISIN | Контрагент |
|---|---|
| `RU000A10C6W2` | `RU000A10C6W2 Абрау` |
| `RU000A10CCG7` | `RU000A10CCG7 Каршеринг Руссия` |
| `RU000A10CJ92` | `RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год` |
| `RU000A10DZK8` | `RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год` |
| `RU000A10EC63` | `RU000A10EC63 Брусника купон 18,7 до 10.02.2029 12 в год` |
| `RU000A10FWA1` | `RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год` |

## Summary by type (xlsx vs live Dzen)

Δ = Dzen − Snowball. Live = backup `dzenanalytics-backup-2026-12-07_23-29-54` (11 ops on account).

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 1 822.00 | 0.00 | -1 822.00 |
| Актив (покупка) | 9 961.47 | 3 000.00 | -6 961.47 |
| Комиссия | 17.12 | 0.00 | -17.12 |
| Дивиденды | 0.00 | 0.00 | 0.00 |
| Купоны | 1 580.22 | 12.74 | -1 567.48 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 0.00 | 0.00 | 0.00 |
| Перевод | 7 100.00 | 7 100.00 | 0.00 |
| **Σ** | **20 480.81** | **10 112.74** | **-10 368.07** |

Live Dzen only has early transfers + 3 first buys + 1 coupon; rest not loaded yet.

## Asset-level (qty from holdings; Snow / Dzen / Δ)

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| RU000A10C6W2 | 1 | 1000 / 1000 / 0 | — | — | 203.84 / 12.74 / -191.10 | — | — | — |
| RU000A10CCG7 | 0 | 1973.50 / 1000 / -973.50 | 1822 / 0 / -1822 | — | 195.00 / 0 / -195.00 | 8.28 / 0 / -8.28 | — | — |
| RU000A10CJ92 | 2 | 1958.75 / 1000 / -958.75 | — | — | 476.76 / 0 / -476.76 | 2.83 / 0 / -2.83 | — | — |
| RU000A10DZK8 | 2 | 2020.24 / 0 / -2020.24 | — | — | 351.78 / 0 / -351.78 | — | — | — |
| RU000A10EC63 | 2 | 2008.98 / 0 / -2008.98 | — | — | 299.20 / 0 / -299.20 | 6.01 / 0 / -6.01 | — | — |
| RU000A10FWA1 | 1 | 1000 / 0 / -1000 | — | — | 53.64 / 0 / -53.64 | — | — | — |

Note: live CJ92 buy (2025-08-26) used wrong merchant `RU000A100Q35 ПР-Лизинг` — fix on load/reconcile.

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash in from Альфа-банк) | 7 |
| Инвестиции / Актив (buys) | 8 |
| Инвестиции / Актив (sells) | 1 |
| Инвестиции / Комиссия | 4 |
| Инвестиции / Купоны | 60 |
| **Σ** | **80** |

## Ready checklist

- [x] Snowball API cache (`agent-tools-alfa-iis`)
- [x] Synth CSV (76 rows); no STOCK_AS_DIVIDEND
- [x] Merchants mapped (exact names); **0** new / **0** yellow
- [x] Tags refreshed (C6W2/CCG7/CJ92/DZK8/FWA1 rows); invest comments tagged
- [x] External accruals: none
- [x] Type + asset reconcile in this report
- [x] Account-map row appended
- [x] Loaded — see `docs/alfa-iis-load.md` (Δ=0)

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-iis.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11375658_(ИИС)_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-iis`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
