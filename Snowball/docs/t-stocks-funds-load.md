# Load + reconcile: `Т_Акции, фонды` ↔ `И_Т_Акции`

Generated: **2026-12-10 18:18 Europe/Moscow** · leftovers listed **2026-12-10 18:22 Europe/Moscow**

**Snowball = source of truth.** Full narrative: store `docs/t-stocks-funds-load.md`.

| | |
|---|---|
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Posted | **228** · skipped already **191** · DO_NOT_LOAD **12** |
| Dzen | **201 → 429** ops |
| Merchants created | **0** |
| Tags refresh | **129** counterparties · **2322** tagged |

## Type Δ (Dzen − Snowball loadable)

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 34 107,90 | 34 107,90 | 0 |
| Актив (покупка) | 339 185,76 | 358 201,58 | **+19 015,82** |
| Комиссия | 147,35 | 181,67 | **+34,32** |
| Дивиденды | 10 079,42 | 10 079,42 | 0 |
| Купоны | 10 588,62 | 11 251,72 | **+663,10** |
| НДФЛ | 2 878,00 | 3 698,00 | **+820,00** |
| Перевод | 299 807,98 | 299 807,98 | 0 |
| **Σ** | **696 795,03** | **717 328,27** | **+20 533,24** |

Fingerprint (at load): **419**/419 loadable xlsx matched; **10** Dzen-only ops. Margo: «НДФЛ исправлен» (not re-fingerprinted this turn).

## Перевод — post-load Cash_Out 100

**2026-12-10 18:31 Europe/Moscow.** Margo: load former `DO_NOT_LOAD\|CASH_XFER`.

| | |
|---|---|
| Posted | **2026-03-11** **100,00** out of `И_Т_Акции` |
| Comment | Перевод денег между счетами. Вывод ДС по поручению клиента |
| Dzen id | `c0e0aed2-09ad-5584-ae48-9cd5c4935fd6` (created) |
| Merchants | **0** created |
| Tags refresh | skipped (cash xfer, no invest payee) |

### Excel abs **299 907,98** vs Dzen UI ПЕРЕВОДЫ **+299 707,98** → gap **200**

Not two missing ops. **One** 100 ₽ outflow; Excel sums **|amounts|**, UI shows **net** (+in −out).

| Metric | Formula | Amount |
|---|---|---:|
| Excel / abs Σ | inflows + outflows | **299 907,98** |
| Dzen UI ПЕРЕВОДЫ | inflows − outflows | **+299 707,98** |
| Gap | abs − net = **2 × outflow** | **200** = 2 × **100** |

| Дата | Amount | Direction | Excel (xlsx) | Dzen live | Comment |
|---|---:|---|---|---|---|
| **2026-03-11** | **100** | **OUT** | `И_Т_Акции` → `Tinkoff` | `И_Т_Акции` → **`И_Т_Облигации`** | Вывод ДС по поручению клиента |

Inflows only (both sides): **299 807,98**. Other 100 ₽ rows are **IN** and cancel in the gap math: 2025-09-16, 2026-07-17 Tinkoff→И_Т_Акции «Пополнение…».

**Note:** live counterparty is `И_Т_Облигации` (`e6509031-…`), not Excel/`Tinkoff` (`56446950-…`) — flag for Margo; explain-only this turn.

### Abs reconcile (MCP, after post)

| | Snowball abs | Dzen abs | Δ |
|---|---:|---:|---:|
| Перевод | **299 907,98** | **299 907,98** | **0** |
| Transfer ops | 107+DNL0 | **107** | — |

## Dzen-only ops behind Δ

**Актив (покупка) +19 015,82**

| Дата | Amount | Контрагент | Comment |
|---|---:|---|---|
| 2023-07-28 | 386,70 | `TMOS` | TMOS 165 |
| 2023-09-27 | 8 861,22 | `GLRX БО-01` | Глоракс 9 |
| 2023-10-06 | 9 767,90 | `GLRX БО-01` | Глоракс 10 |

**Комиссия +34,32**

| Дата | Amount | Контрагент | Comment |
|---|---:|---|---|
| 2023-09-27 | 3,50 | `GLRX БО-01` | Глоракс 9 |
| 2023-10-06 | 3,83 | `GLRX БО-01` | Глоракс 10 |
| 2024-02-21 | 26,99 | `LQDT БПИФ Ликвидность УК ВИМ` | LQDT 20 |

**Купоны +663,10**

| Дата | Amount | Контрагент | Comment |
|---|---:|---|---|
| 2024-11-19 | 663,10 | `GLRX БО-01` | БО-01 19 * 34,9 |

**НДФЛ +820,00**

| Дата | Amount | Контрагент | Comment |
|---|---:|---|---|
| 2024-01-10 | 63,00 | `Федеральная Налоговая Служба` | 2023 |
| 2025-01-01 | 7,00 | `Федеральная Налоговая Служба` | 2024 |
| 2025-01-01 | 750,00 | `Федеральная Налоговая Служба` | 2024 |
