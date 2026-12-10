# Load + reconcile: `Т_Облигации` ↔ `И_Т_Облигации`

Generated: **2026-12-10 22:29 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Tracker | SNO-19 «Выгрузка Т_Облигации» |
| Snowball portfolio | `Т_Облигации` (`019bb886-0c07-7e29-afce-104f42e31def`) |
| Dzen account | `И_Т_Облигации` (`e6509031-8879-40c5-9bd2-61e29513fb69`) |
| External cash | `Tinkoff` (`56446950-a56e-41ef-8e07-6e5dc4e2b8e1`) |
| Snowball SoT | `dzenanalytics-import-2026-12-10-t-bonds.xlsx` (**639** loadable; **10** `DO_NOT_LOAD`; **1** zero-amount skip) |
| Dzen | Zenmoney MCP live (**794** ops; was **87**) |
| Merchants created | **0** |
| Tags refresh | **133** counterparties; **2525** tagged / **2705** invest txs |
| Posted this load | **555** created (250 + 305 resume) |
| Skipped | **84** already in Dzen + **10** DO_NOT_LOAD + **1** amt=0 |
| DNA convert | **152**/153 nets → Перевод Σ **21 250.94**; misses **[{'date': '2025-06-26', 'ticker': 'IRAO', 'gross': 70.75, 'tax': 9.0, 'net': 61.75, 'payee': 'Интер РАО IRAO', 'comment': '#Assets #Stocks #IRAO', 'cat': 'Инвестиции / Дивиденды'}]** |
| Errors / blockers | batch6 amt=0 retry OK; merchants **0** |

## Summary by type

Snowball = xlsx loadable (+ DNA matched nets in Перевод). Δ = Dzen − Snowball.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 8 222.40 | 8 222.40 | **0.00** |
| Актив (покупка) | 283 601.19 | 293 898.29 | **10 297.10** |
| Комиссия | 234.35 | 238.43 | **4.08** |
| Дивиденды | 70.75 | 70.75 | **0.00** |
| Купоны | 44 694.32 | 44 694.32 | **0.00** |
| Погашение | 35 633.20 | 35 633.20 | **0.00** |
| НДФЛ | 3 500.00 | 3 500.00 | **0.00** |
| Перевод | 361 134.53 | 361 234.53 | **100.00** |
| **Σ** | **737 090.74** | **747 491.92** | **10 401.18** |

## Material Δ explained

| Δ | Amount | Cause |
|---|---:|---|
| Актив (покупка) | **+10 297,10** | Dzen-only pre-existing **2025-02-17** `GLRX Глоракс` buy (`aed5981b-…`) — not in Snowball SoT |
| Комиссия | **+4,08** | Same day GLRX fee (`fd25937f-…`) |
| Перевод | **+100,00** | Pre-existing **2026-03-11** IN from `И_Т_Акции` (`c0e0aed2-…`, stocks Cash_Out left as-is) |

Loadable xlsx fingerprint **639/639**. Coupons / redeem / NDFL / div / sells: **Δ 0**.

## Discrepancy ops (Δ ≠ 0)

| Дата | Тикер | Тип | Сумма | Сторона |
|---|---|---|---:|---|
| 2025-02-17 | GLRX | Актив (покупка) | 10 297,10 | Dzen-only — pre-existing (`aed5981b-…`); not in Snowball SoT |
| 2025-02-17 | GLRX | Комиссия | 4,08 | Dzen-only — same-day fee (`fd25937f-…`) |
| 2026-03-11 | — | Перевод | 100,00 | Dzen-only — IN from `И_Т_Акции` Cash_Out (`c0e0aed2-…`) |
| 2025-06-26 | IRAO | DNA→Перевод (net) | 61,75 | Gap — invest gross+НДФЛ OK; no matching Tinkoff income to convert |

These four rows fully explain type Δ: покупка **+10 297,10**, комиссия **+4,08**, перевод **+100**. Coupons / redeem / NDFL / div / sells: **0**. Fingerprint loadable xlsx **639/639**.

## Gaps / leftovers

Fingerprint: xlsx matched **639/639**; Snowball-only **0**; Dzen-only **3** (includes DNA transfers counted separately in SoT + any pre-existing).

### DNA misses (not converted — no matching Tinkoff income)

| Date | Ticker | Gross | Tax | Net | Note |
|---|---|---:|---:|---:|---|
| 2025-06-26 | IRAO | 70.75 | 9.00 | 61.75 | kept gross+НДФЛ on invest; bank income missing/mismatched |

### Dzen-only non-transfer: **2**

| Date | Kind | Amount | Payee | Comment |
|---|---|---:|---|---|
| 2025-02-17 | fee | 4.08 | GLRX Глоракс | 001Р-03 10 шт |
| 2025-02-17 | buy | 10 297.10 | GLRX Глоракс | 001Р-03 10 шт |

Dzen-only transfers (likely DNA + pre-existing cash): **1**. DNA matched **152**.

## Asset-level table (qty from Snowball holdings)

Amounts: Snowball / Dzen / Δ. DNA transfers omitted from per-asset (no merchant).

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| GLRX | — | 0/10297.1/10297.1 | — | — | — | 0/4.08/4.08 | — | — |
| IRAO | 500 | 6524.9/6524.9/0 | — | 70.75/70.75/0 | — | 2.62/2.62/0 | 9/9/0 | — |
| RU000A1017J5 | 47 | — | — | — | 4190.05/4190.05/0 | — | 218/218/0 | — |
| RU000A102952 | 1 | 900.47/900.47/0 | — | — | 99.72/99.72/0 | 0.35/0.35/0 | 9/9/0 | — |
| RU000A1053W3 | 0 | — | — | — | 663.1/663.1/0 | — | — | 19000/19000/0 |
| RU000A106EZ0 | 0 | 6738.13/6738.13/0 | — | — | 690.2/690.2/0 | 2.68/2.68/0 | 60/60/0 | 7000/7000/0 |
| RU000A106HB4 | 0 | 3792.32/3792.32/0 | — | — | 235.36/235.36/0 | 1.5/1.5/0 | 26/26/0 | 4000/4000/0 |
| RU000A106JC8 | 50 | 14954.1/14954.1/0 | 1120/1120/0 | — | 1757.8/1757.8/0 | 6.3/6.3/0 | 78/78/0 | — |
| RU000A107W48 | 9 | 9055.18/9055.18/0 | — | — | 604.01/604.01/0 | 3.57/3.57/0 | 63/63/0 | — |
| RU000A10ATR2 | 10 | 10297.1/10297.1/0 | — | — | 5062.2/5062.2/0 | 4.08/4.08/0 | 270/270/0 | — |
| RU000A10B7W1 | 2 | 2282.56/2282.56/0 | — | — | 362.52/362.52/0 | 0.9/0.9/0 | 40/40/0 | — |
| RU000A10BVW6 | 0 | 3952.93/3952.93/0 | 3080.32/3080.32/0 | — | 283.5/283.5/0 | 2.79/2.79/0 | — | — |
| RU000A10C2L4 | 6 | — | — | — | 1635.06/1635.06/0 | — | 117/117/0 | — |
| RU000A10C3F4 | 6 | 6000/6000/0 | — | — | 1255.14/1255.14/0 | 9/9/0 | 83/83/0 | 1911/1911/0 |
| RU000A10C8T4 | 8 | 7972.73/7972.73/0 | — | — | 653.79/653.79/0 | 3.18/3.18/0 | 71/71/0 | — |
| RU000A10CFK2 | 10 | 10021/10021/0 | — | — | 1946.8/1946.8/0 | 2/2/0 | 134/134/0 | 3722.2/3722.2/0 |
| RU000A10CKY3 | 6 | 5980.38/5980.38/0 | — | — | 1157.2/1157.2/0 | 6.79/6.79/0 | 80/80/0 | — |
| RU000A10CLX3 | 20 | 20000.9/20000.9/0 | — | — | 4502.16/4502.16/0 | 23.37/23.37/0 | 320/320/0 | — |
| RU000A10CMQ5 | 7 | 7000/7000/0 | — | — | 1466.85/1466.85/0 | 10.5/10.5/0 | 117/117/0 | — |
| RU000A10CMR3 | 2 | 16118.9/16118.9/0 | — | — | 1307.06/1307.06/0 | 24.18/24.18/0 | 103/103/0 | — |
| RU000A10CR50 | 15 | 15000/15000/0 | — | — | 3265.8/3265.8/0 | 22.5/22.5/0 | 241/241/0 | — |
| RU000A10D4V8 | 2 | 2050.32/2050.32/0 | — | — | 258.86/258.86/0 | 0.82/0.82/0 | 33/33/0 | — |
| RU000A10DA41 | 23 | 22872.9/22872.9/0 | — | — | 4411.37/4411.37/0 | 31.15/31.15/0 | 356/356/0 | — |
| RU000A10DS74 | 31 | 31707.7/31707.7/0 | — | — | 1062.27/1062.27/0 | 12.59/12.59/0 | 121/121/0 | — |
| RU000A10E655 | 10 | 9996.8/9996.8/0 | — | — | 1685/1685/0 | 9.5/9.5/0 | 176/176/0 | — |
| RU000A10EC63 | 13 | 13138.8/13138.8/0 | — | — | 1421.2/1421.2/0 | 5.22/5.22/0 | 177/177/0 | — |
| RU000A10EQD0 | 0 | 4013.23/4013.23/0 | 4022.08/4022.08/0 | — | 216.96/216.96/0 | 3.2/3.2/0 | 27/27/0 | — |
| RU000A10FQV9 | 18 | 18230/18230/0 | — | — | 801.36/801.36/0 | 7.23/7.23/0 | 83/83/0 | — |
| RU000A10FWZ8 | 10 | 9954.5/9954.5/0 | — | — | 443.7/443.7/0 | 3.97/3.97/0 | 53/53/0 | — |
| SIBN6P2 Газпром Нефть купон 6,16¥ до 16. | — | 22130.4/22130.4/0 | — | — | 2281.84/2281.84/0 | 33.2/33.2/0 | — | — |
| SU26233RMFS5 | 14 | 2294.92/2294.92/0 | — | — | 973.44/973.44/0 | 0.91/0.91/0 | 44/44/0 | — |
| UNAC | 0 | 620/620/0 | — | — | — | 0.25/0.25/0 | — | — |

## Notes

- DO_NOT_LOAD **10** never posted.
- Zero-amount buy `RU000A106JC8` 2026-06-08 skipped (API min 0.01).
- Invented «Выплата на 1 цб…К зачислению» in live Dzen comments: **0**.
- Amortization booked as Погашение.

## Transfer reconcile (Перевод) — 2026-12-10 22:43 Europe/Moscow

Snowball SoT = xlsx loadable Перевод (**83**, Σ **339 883.59**) + DNA→Tinkoff (**152**, Σ **21 250.94**). DO_NOT_LOAD cash/asset xfers **not** in SoT for Dzen.

| Metric | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Перевод abs | 361 134.53 | 361 234.53 | **100.00** |
| IN | 280 274.59 | 280 374.59 | **100.00** |
| OUT | 80 859.94 | 80 859.94 | **0.00** |

Fingerprint: matched **235**/235 · Snowball-only **0** · Dzen-only **1** · wrong source account **5**.

### Mismatch table

| Дата | Сумма | Snowball | Dzen | Δ / reason |
|---|---:|---|---|---|
| 2026-03-11 | 100,00 | *(not in loadable SoT — DO_NOT_LOAD\|CASH_XFER Cash_In)* | IN `И_Т_Акции`→`И_Т_Облигации` (`c0e0aed2-…`) | **+100** Dzen-only — stocks Cash_Out left as-is |
| 2025-06-26 | 61,75 | DNA expected OUT→Tinkoff (IRAO net) | *(no matching Tinkoff Купоны/Дивиденды)* | **miss** — not invented; invest gross+НДФЛ OK |
| 2025-10-22 | 14 000,00 | IN `Tinkoff`→invest (xlsx) | IN `Т_Сейф`→invest | amount OK · **source ≠ xlsx** |
| 2025-08-18 | 1 528,29 | IN `Tinkoff`→invest (xlsx) | IN `Т_Сейф`→invest | amount OK · **source ≠ xlsx** |
| 2025-02-17 | 11 000,00 | IN `Tinkoff`→invest (xlsx) | IN `Т_Сейф`→invest | amount OK · **source ≠ xlsx** |
| 2025-07-18 | 30 045,00 | IN `Tinkoff`→invest (xlsx) | IN `S7 – Tinkoff`→invest | amount OK · **source ≠ xlsx** |
| 2025-05-23 | 60 090,00 | IN `Tinkoff`→invest (xlsx) | IN `S7 – Tinkoff`→invest | amount OK · **source ≠ xlsx** |

### Checks

| Check | Result |
|---|---|
| DNA converted | **152**/153 OUT→Tinkoff · Σ **21 250,94** · OUT Δ **0** |
| Double-posts | **none** (0 Snowball-only after match) |
| DO_NOT_LOAD cash/asset on Dzen as Перевод | **none** (Cash_In 100 not loaded; asset xfers stay orange) |
| Native xlsx OUT | **1** · matches Dzen |
| Native xlsx IN | **82** · all present; **5** live from `Т_Сейф` / `S7 – Tinkoff` not plain `Tinkoff` |

No load bug fix applied — counterpart differences are live Dzen account labels vs xlsx `Tinkoff` default; wait for Margo.

See also: [t-bonds-transfer-reconcile.md](t-bonds-transfer-reconcile.md) — net bridge to Dzen **+199 514,65**.

## DNA convert correction — 2026-12-10 22:53 Europe/Moscow

**Rule:** DNA «на другой счёт» stays on `И_Т_Облигации` as gross Купоны/Дивиденды (+НДФЛ). Do **not** turn those into invest-side Перевод OUTs.

### Audit

| | |
|---|---|
| Invest DNA Перевод OUTs we had created | **152** · Σ **21 250,94** |
| Same tx ids | former Tinkoff incomes converted to `И_Т_Облигации`→`Tinkoff` |
| Invest accruals at audit | **152/152** still present (gross+НДФЛ untouched) |
| Fix | **reverted** all 152 → Tinkoff pure `Купоны`/`Дивиденды` income · merchants restored · **0** errors |
| After fix: DNA xfers on invest | **0** |

### Transfer bridge after fix

Dzen «ПЕРЕВОДЫ» is still **net** (IN − OUT). No DNA outs.

| Component | Amount | in Dzen? | in SB pivot? |
|---|---:|:---:|:---:|
| SB / xlsx IN (top-ups) | +280 274,59 | yes | yes |
| SB native OUT (2025-05-23) | −59 609,00 | yes | yes |
| DNA outs | 0 | no (reverted) | no |
| **Comparable net** | **+220 665,59** | — | — |
| Dzen-only IN from `И_Т_Акции` | +100,00 | yes | no |
| **Dzen ПЕРЕВОДЫ net** | **+220 765,59** | yes | — |

```
280 274,59 − 59 609 + 100 = 220 765,59
```

IRAO DNA miss **61,75**: still no bank convert (correct — never invent).

## Актив gap — 2026-12-10 23:01 Europe/Moscow

Snowball UI «Инвестиции / Актив»: Доход **13 819** + Расход **351 353,09** = **365 172,09**.  
Dzen on `И_Т_Облигации`: ДОХОДЫ **8 222,40** / РАСХОДЫ **293 898,29**.

### Bridge

| | Snowball | − DNL ASSET_XFER | + Dzen-only | = Dzen |
|---|---:|---:|---:|---:|
| Продажи (доход) | 13 819,00 | −5 596,60 | 0 | **8 222,40** |
| Покупки (расход) | 351 353,09 | −67 751,90 | +10 297,10 | **293 898,29** |

### Every mismatched Актив op

| Дата | Тикер | Тип | Snowball | Dzen | Δ |
|---|---|---|---:|---:|---:|
| 2025-07-18 | RU000A1017J5 | покупка | 36 880,90 | — | −36 880,90 DO_NOT_LOAD\|ASSET_XFER |
| 2025-07-18 | RU000A1053W3 | покупка | 18 867,00 | — | −18 867,00 DO_NOT_LOAD\|ASSET_XFER |
| 2025-07-18 | RU000A10C2L4 | покупка | 6 066,00 | — | −6 066,00 DO_NOT_LOAD\|ASSET_XFER |
| 2025-07-18 | SU26233RMFS5 | покупка | 5 938,00 | — | −5 938,00 DO_NOT_LOAD\|ASSET_XFER |
| 2025-07-18 | IRAO | продажа | 5 069,60 | — | −5 069,60 DO_NOT_LOAD\|ASSET_XFER |
| 2025-07-18 | UNAC | продажа | 527,00 | — | −527,00 DO_NOT_LOAD\|ASSET_XFER |
| 2025-02-17 | GLRX | покупка | — | 10 297,10 | **+10 297,10** Dzen-only pre-existing |

Σ DNL buys **67 751,90** + DNL sells **5 596,60** explain SB − loadable.  
Σ Dzen-only buy **10 297,10** explains Dzen расход > loadable xlsx.  
Loadable fingerprint: **65/65** matched · **0** other gaps. (Zero-amount buy RU000A106JC8 2026-06-08 skipped at load — no Δ.)

Related non-Актив leftover (комиссия, not in these totals): 2025-02-17 GLRX fee **4,08** Dzen-only.

## DNA bank convert v2 — 2026-12-10 23:21 Europe/Moscow

Converted **152** Tinkoff incomes → Перевод invest→Tinkoff · Σ **21 250.94**. Invest accruals **152/152** kept. Miss: IRAO **61,75**. Transfer net now **199 514.65**. Details: [t-bonds-dna-bank-convert.md](t-bonds-dna-bank-convert.md).
