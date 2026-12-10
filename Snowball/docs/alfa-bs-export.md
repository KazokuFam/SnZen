# Export prepare: `Альфа_11348798 (БС)` → Dzen `И_Альфа_БС`

Generated: **2026-12-10 11:34 Europe/Moscow**

**Snowball = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-15 «Выгрузка Альфа_БС» |
| Snowball portfolio | `Альфа_11348798 (БС)` |
| portfolioId | `0197e6f9-ee64-7d33-a84e-de84133a3c82` |
| Dzen account | `И_Альфа_БС (RUR) 30601810800131348798` |
| Dzen account id | `41b195c4-35c9-4867-a482-93a4a9851c82` |
| External cash | `Альфа-банк` (`631ece10-8738-4f7e-8b2b-80f86df559da`) |
| NAS xlsx | **not written** (merchant blockers) |
| Synth CSV | `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Альфа_11348798_(БС)_2026-12-10.csv` (52 rows) |
| API cache | `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-alfa-bs` |
| Snowball cash | **337.82** |
| Dzen balance | **4 197.88** |
| Snowball txs | **52** |
| Dzen live ops | **16** |
| Missing payees (block load) | **3** (ops) + 4 holdings-only |
| Merchants created | **0** (never create) |
| Ready for load | **no** |

## Open payee issues (stop)

Directory is SoT; no merchants created. Export/xlsx stopped until these exist:

| Instrument | Type | Ops in Snowball | Directory status |
|---|---|---|---|
| `MSNG` | Stock · МосЭнерго | Buy + Sell | **Missing.** `МосЭнергоСбыт*` is utility, not the issuer. |
| `RU000A10CZB9` | Bond · ЕвроТранс БО-001Р-08 | Buy + Sell + coupons | **Missing** ISIN coupon-format. `ЕвроТранс EUTR` is stock-only. Maturity 2030-09-07. |
| `RU000A10EA08` | Bond · Софтлайн 002Р-02 | Buy + coupons (open 2) | **Missing** ISIN coupon-format. Maturity 2028-12-20. |

Holdings-only (0 shares, 0 ops — not load blockers, still absent):

| Instrument | Note |
|---|---|
| `MAGN` | ММК — no issuer merchant (`MAGNIT*` = retail) |
| `UPRO` | Юнипро |
| `SLEN` | Сахалинэнерго |
| `RU000A10BVW6` | ЕвроТранс 01 — no ISIN merchant |

## Merchant match (OK — existing only)

| Instrument | Dzen merchant | Created |
|---|---|---|
| AFKS | `АФК Система AFKS` | no |
| AKHT | `AKHT БПИФ Альфа Капитал ИТ Лидеры` | no |
| AKMP | `AKMP БПИФ Альфа Денежный рынок Плюс` | no |
| BLNG | `BLNG Белон` | no |
| CBOM | `CBOM МКБ` | no |
| IRAO | `Интер РАО IRAO` | no |
| MAGE | `MAGE` | no |
| SGZH | `Сегежа SGZH` | no |
| VTBR | `ВТБ VTBR` | no |

## Summary by type

Pre-load: Snowball API SoT vs live Dzen `И_Альфа_БС`. Buy = `totalAmount − commission` (NKD kept on bond buy). Coupons vs dividends by `assetType`. NDFL = dividend `quantity − profit` + Tax txs.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 165.74 | 94.47 | -71.27 |
| Актив (покупка) | 5 568.98 | 984.57 | -4 584.41 |
| Комиссия | 5.57 | 1.17 | -4.40 |
| Дивиденды | 177.12 | 0.00 | -177.12 |
| Купоны | 443.94 | 0.00 | -443.94 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 27.00 | 0.00 | -27.00 |
| Перевод | 5 000.00 | 5 034.38 | 34.38 |
| **Σ** | **11 388.35** | **6 114.59** | **-5 273.76** |

Dzen lags Snowball (partial history). Material notes under gaps.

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

## Gaps / live Dzen quirks

| Date | Amount | Issue |
|---|---:|---|
| 2026-04-20 | 34.38 | Dzen **Перевод** from `Альфа-банк` («Акция в подарок…»); Snowball **Sell BLNG** 34.38 |
| 2025-12-03 | 24.98 | Dzen sell payee `CBOM МКБ`; Snowball **Sell MSNG** 24.98 |
| 2025-10-28 / 12-03 | 17.32 + 11.97 | Dzen SGZH sells under typo merchant **`SGHZ`** (not `Сегежа SGZH`) |
| — | — | No Dzen coupons / IRAO·VTBR divs / NDFL / later buys (bonds, IRAO top-ups) |

## Ready-for-load checklist

- [x] Snowball portfolio + Dzen account resolved
- [x] API cache + synth CSV on NAS
- [x] External cash `Альфа-банк` confirmed
- [x] Type + asset reconcile vs live Dzen
- [ ] **Merchants for MSNG, RU000A10CZB9, RU000A10EA08** (Margo creates in directory)
- [ ] Refresh tags map after new merchants
- [ ] Generate `dzenanalytics-import-2026-12-10-alfa-bs.xlsx`
- [ ] Append account-map xlsx path / row count
- [ ] Wait for «Загружай»

## Planned load flags (after payees)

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

- Template: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx`
- Tags: `docs/snowball-dzen-counterparty-tags.md`
- Account map: `docs/snowball-dzen-account-map.md`
