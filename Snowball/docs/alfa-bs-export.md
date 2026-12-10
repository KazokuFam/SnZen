# Export prepare: `Альфа_11348798 (БС)` → Dzen `И_Альфа_БС`

Generated: **2026-12-10 11:54 Europe/Moscow**

**Snowball = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-15 «Выгрузка Альфа_БС» |
| Snowball portfolio | `Альфа_11348798 (БС)` |
| portfolioId | `0197e6f9-ee64-7d33-a84e-de84133a3c82` |
| Dzen account | `И_Альфа_БС (RUR) 30601810800131348798` |
| Dzen account id | `41b195c4-35c9-4867-a482-93a4a9851c82` |
| External cash | `Альфа-банк` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-bs.xlsx` |
| Ops rows | **59** |
| Missing payees / new merchants | **0** |
| Tags refreshed | yes (2026-12-10 11:50 Europe/Moscow; 2304 invest txs / 2066 tagged) |
| Merchants created | **0** (Margo-created; mapped only) |
| Snowball cash | **337.82** |
| Dzen live ops | **16** |
| Ready for load | **yes** (wait for «Загружай») |

## Summary by type

Pre-load: Snowball API SoT vs live Dzen `И_Альфа_БС`. Buy = `totalAmount − commission`. Sell in xlsx = `totalAmount + commission` (gross body; fee separate). Coupons vs dividends by `assetType`.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 165.85 | 94.47 | -71.38 |
| Актив (покупка) | 5 568.98 | 984.57 | -4 584.41 |
| Комиссия | 5.57 | 1.17 | -4.40 |
| Дивиденды | 177.12 | 0.00 | -177.12 |
| Купоны | 443.94 | 0.00 | -443.94 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 27.00 | 0.00 | -27.00 |
| Перевод | 5 000.00 | 5 034.38 | 34.38 |
| **Σ** | **11 388.46** | **6 114.59** | **-5 273.87** |

Dzen lags Snowball (partial history). Xlsx matches Snowball type totals (sell gross; coupons include two CZB9 rows that had blank price/total).

## Material gaps (Dzen − Snowball)

| Date | Amount | Issue |
|---|---:|---|
| 2026-04-20 | 34.38 | Dzen **Перевод** from `Альфа-банк` («Акция в подарок…»); Snowball **Sell BLNG** |
| 2025-12-03 | 24.98 | Dzen sell payee `CBOM МКБ`; Snowball **Sell MSNG** |
| 2025-10-28 / 12-03 | 17.32 + 11.97 | Dzen SGZH sells under typo merchant **`SGHZ`** |
| — | — | No Dzen coupons / IRAO·VTBR divs / NDFL / bond+IRAO buys |

## Asset-level table

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| RU000A10EA08 | 2 | 2000.00/0.00/-2000.00 | — | — | 288.54/0.00/-288.54 | — | — | — |
| IRAO | 500 | 1428.50/0.00/-1428.50 | — | 128.57/0.00/-128.57 | — | 4.29/0.00/-4.29 | 17.00/0.00/-17.00 | — |
| AKHT | 5 | 539.75/539.75/0.00 | — | — | — | — | — | — |
| VTBR | 5 | 390.00/390.00/0.00 | — | 48.55/0.00/-48.55 | — | 1.17/1.17/0.00 | 6.00/0.00/-6.00 | — |
| AKMP | 50 | 54.82/54.82/0.00 | — | — | — | — | — | — |
| RU000A10CZB9 | 0 | 1003.45/0.00/-1003.45 | 36.89/0.00/-36.89 | — | 155.40/0.00/-155.40 | 0.11/0.00/-0.11 | — | — |
| AFKS | 0 | 16.34/0.00/-16.34 | 12.52/12.52/0.00 | — | — | — | — | — |
| MAGE | 0 | 15.00/0.00/-15.00 | 14.50/14.50/0.00 | — | — | — | — | — |
| SGZH | 0 | 39.63/0.00/-39.63 | 29.29/29.29/0.00 | — | — | — | — | — |
| MSNG | 0 | 29.51/0.00/-29.51 | 24.98/24.98/0.00 | — | — | — | — | — |
| CBOM | 0 | 14.39/0.00/-14.39 | 13.18/13.18/0.00 | — | — | — | — | — |
| BLNG | 0 | 37.59/0.00/-37.59 | 34.38/0.00/-34.38 | — | — | — | — | — |

## Merchant match

| Instrument | Dzen merchant | Created |
|---|---|---|
| MSNG | `MSNG Мосэнерго` | no (Margo) |
| RU000A10CZB9 | `RU000A10CZB9 EUTR купон 17,26 до 07.09.2030 12 в год` | no (Margo) |
| RU000A10EA08 | `RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год` | no (Margo) |
| AFKS | `АФК Система AFKS` | no |
| AKHT | `AKHT БПИФ Альфа Капитал ИТ Лидеры` | no |
| AKMP | `AKMP БПИФ Альфа Денежный рынок Плюс` | no |
| BLNG | `BLNG Белон` | no |
| CBOM | `CBOM МКБ` | no |
| IRAO | `Интер РАО IRAO` | no |
| MAGE | `MAGE` | no |
| SGZH | `Сегежа SGZH` | no |
| VTBR | `ВТБ VTBR` | no |

## Xlsx composition

| Type / category | n |
|---|---:|
| Перевод (cash in from Альфа-банк) | 5 |
| Инвестиции / Актив (buys) | 15 |
| Инвестиции / Актив (sells) | 8 |
| Инвестиции / Комиссия | 5 |
| Инвестиции / Дивиденды | 2 |
| Инвестиции / Купоны | 21 |
| Госуслуги / НДФЛ | 3 |
| **Σ** | **59** |

## Ready-for-load checklist

- [x] Snowball portfolio + Dzen account resolved
- [x] API cache + synth CSV on NAS
- [x] Merchants mapped (exact Margo names); **0** new
- [x] Tags refreshed + invest comments prefixed
- [x] NAS xlsx written
- [x] Account-map row appended
- [x] Type + asset reconcile vs live Dzen
- [ ] Wait for «Загружай»

## Load flags (when approved)

```text
python3 src/cifra_to_dzen.py \
  --csv "/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11348798_(БС)_2026-12-10.csv" \
  --api-cache ".../agent-tools-alfa-bs" \
  --holdings ".../agent-tools-alfa-bs/holdings.txt" \
  --account "И_Альфа_БС (RUR) 30601810800131348798" \
  --external-cash "Альфа-банк" \
  --cash-payee "" \
  --auto-dividend-external "Альфа-банк" \
  --tags-map docs/snowball-dzen-counterparty-tags.md \
  --skip-amort-check \
  --out "/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-bs.xlsx"
```

## Sources

- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-bs`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11348798_(БС)_2026-12-10.csv`
- Working template (+ directory rows): `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-alfa-bs-template.xlsx`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
