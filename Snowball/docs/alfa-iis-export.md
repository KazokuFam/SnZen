# Export prepare: `Альфа_11375658 (ИИС)` → Dzen `И_Альфа_ИИС`

Generated: **2026-12-10 12:35 Europe/Moscow**

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-16 «Выгрузка Альфа_ИИС» |
| Snowball portfolio | `Альфа_11375658 (ИИС)` |
| portfolioId | `0197e6fb-32ec-7621-bbc9-5d73cd8072ef` |
| Dzen account | `И_Альфа_ИИС (RUR) 30601810900131375658` |
| External cash | `Альфа-банк` |
| Path | **blocked** — no xlsx until merchants exist |
| Synth CSV | `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11375658_(ИИС)_2026-12-10.csv` (76 rows) |
| API cache | `…/agent-tools-alfa-iis` |
| Ops (expected) | **80** (76 CSV + 4 fee splits) |
| Missing payees / new merchants | **3** |
| Merchants created | **0** (never create) |
| STOCK_AS_DIVIDEND | **0** |
| External payouts (`auto-dividend-external`) | **none** (cash already matches) |
| Ready for load | **no** — blocked on merchants |

## Blocker: create 3 coupon-format merchants

Directory (`Справочники!Контрагенты` as of alfa-bs xlsx 2026-12-10) has no ISIN match for these bonds. **Stop.** Do not reuse same-issuer merchants with a different ISIN.

| ISIN | Snowball name | Proposed Dzen Контрагент | Why not reuse |
|---|---|---|---|
| `RU000A10CJ92` | ПР-Лизинг ООО БО 002Р-03 | `RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год` | Live Dzen buy 2025-08-26 wrongly used `RU000A100Q35 ПР-Лизинг` |
| `RU000A10DZK8` | Полипласт АО П02-БО-13 | `RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год` | `RU000A10BPN7 Полипласт…` is another issue |
| `RU000A10FWA1` | Брусника 002Р-09 | `RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год` | Separate from `RU000A10EC63 Брусника…` (002Р-06) |

Already OK in directory:

- `RU000A10C6W2 Абрау`
- `RU000A10CCG7 Каршеринг Руссия`
- `RU000A10EC63 Брусника купон 18,7 до 10.02.2029 12 в год`

After Margo creates the three names: map them in `COUNTERPARTY_MAP`, refresh tags, write `dzenanalytics-import-2026-12-10-alfa-iis.xlsx`, append account-map, then wait for «Загружай».

## Summary by type (expected xlsx vs live Dzen)

Dry-run exporter totals (Snowball SoT) vs backup `dzenanalytics-backup-2026-12-07_23-29-54` ops on `И_Альфа_ИИС` (11 ops). Δ = Dzen − Snowball.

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

Live Dzen only has early transfers + 3 first buys + 1 coupon; remaining ops not loaded yet. Buy card = body+NKD (fees split out); no gift/STOCK_AS_DIVIDEND lots.

## Asset-level (qty from holdings; Snow / Dzen / Δ)

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| RU000A10C6W2 | 1 | 1000 / 1000 / 0 | — | — | 203.84 / 12.74 / -191.10 | — | — | — |
| RU000A10CCG7 | 0 | 1973.50 / 1000 / -973.50 | 1822 / 0 / -1822 | — | 195.00 / 0 / -195.00 | 8.28 / 0 / -8.28 | — | — |
| RU000A10CJ92 | 2 | 1958.75 / 1000 / -958.75 | — | — | 476.76 / 0 / -476.76 | 2.83 / 0 / -2.83 | — | — |
| RU000A10DZK8 | 2 | 2020.24 / 0 / -2020.24 | — | — | 351.78 / 0 / -351.78 | — | — | — |
| RU000A10EC63 | 2 | 2008.98 / 0 / -2008.98 | — | — | 299.20 / 0 / -299.20 | 6.01 / 0 / -6.01 | — | — |
| RU000A10FWA1 | 1 | 1000 / 0 / -1000 | — | — | 53.64 / 0 / -53.64 | — | — | — |

## Xlsx composition (expected after merchants)

| Type / category | n |
|---|---:|
| Перевод (cash in from Альфа-банк) | 7 |
| Инвестиции / Актив (buys) | 8 |
| Инвестиции / Актив (sells) | 1 |
| Инвестиции / Комиссия | 4 |
| Инвестиции / Купоны | 60 |
| **Σ** | **80** |

## Ready checklist

- [x] Snowball API cache fetched (`agent-tools-alfa-iis`)
- [x] Synth CSV written (76 rows); no STOCK_AS_DIVIDEND
- [x] External accruals: none to convert
- [x] Type + asset reconcile drafted (prepare vs live)
- [ ] **Margo creates 3 coupon-format merchants** (table above)
- [ ] Map new merchants in `cifra_to_dzen.py` `COUNTERPARTY_MAP`
- [ ] Refresh `snowball-dzen-counterparty-tags.md` from Dzen
- [ ] Write final xlsx (0 new / 0 yellow) + append account-map
- [ ] Wait for Margo «Загружай» — **no Dzen post**

## Sources

- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-iis`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11375658_(ИИС)_2026-12-10.csv`
- Tags (refresh before load): `docs/snowball-dzen-counterparty-tags.md`
