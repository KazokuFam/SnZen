# Load + reconcile: `Т_Акции, фонды` ↔ `И_Т_Акции`

Load **2026-12-10 18:18** · Cash_Out posted **18:31** · reconfirm **2026-12-10 18:44 Europe/Moscow**

**Snowball = source of truth.** Full narrative: store `docs/t-stocks-funds-load.md`.

| | |
|---|---|
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Posted | **228** · skipped already **191** · DO_NOT_LOAD **12** (then Cash_Out 100 posted later) |
| Dzen now | **420** ops |
| Merchants created | **0** |

## Type Δ now (reconfirm 18:44)

Expected = loadable xlsx **419** + posted Cash_Out **100** (still orange in xlsx). Fingerprint **420**/420 · Dzen-only **0**.

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 34 107,90 | 34 107,90 | **0** |
| Актив (покупка) | 339 185,76 | 339 185,76 | **0** |
| Комиссия | 147,35 | 147,35 | **0** |
| Дивиденды | 10 079,42 | 10 079,42 | **0** |
| Купоны | 10 588,62 | 10 588,62 | **0** |
| НДФЛ | 2 878,00 | 2 878,00 | **0** |
| Перевод (abs) | 299 907,98 | 299 907,98 | **0** |
| **Σ** | **696 895,03** | **696 895,03** | **0** |

Purchases / commissions / coupons / NDFL / transfers: **all match**. Former GLRX/TMOS/LQDT/ФНС leftovers **gone** (cleaned after load; not deleted by agent this turn).

## Перевод Cash_Out 100

| | |
|---|---|
| Posted | **2026-03-11** **100** OUT |
| Live dest | **`И_Т_Облигации`** — Margo **Нет** (leave as-is; Excel said `Tinkoff`) |
| Comment | Перевод денег между счетами. Вывод ДС по поручению клиента |
| id | `c0e0aed2-09ad-5584-ae48-9cd5c4935fd6` |

Excel abs **299 907,98** vs UI ПЕРЕВОДЫ **+299 707,98** gap **200** = abs−net on this one OUT 100 (not missing ops).

## Excel Актив pivot vs Dzen UI (orange DNL)

**2026-12-10 18:48 Europe/Moscow.** Excel includes orange `DO_NOT_LOAD|ASSET_XFER` rows in Инвестиции/Актив; Dzen UI (and load) does **not**.

| | Excel (all rows) | Loadable / Dzen UI | Gap = DNL only |
|---|---:|---:|---:|
| ДОХОДЫ (sell / Актив доход) | **101 859,80** | **34 107,90** | **+67 751,90** |
| РАСХОДЫ (buy / Актив расход) | **344 782,36** | **339 185,76** | **+5 596,60** |

### Transfer sells **2025-07-18** (Σ **67 751,90**)

| Дата | Ticker / ISIN | Amount | Контрагент | Comment |
|---|---|---:|---|---|
| 2025-07-18 | `RU000A1017J5` | 36 880,90 | RU000A1017J5 SIBN… | ASSET_XFER Перевод активов |
| 2025-07-18 | `RU000A1053W3` | 18 867,00 | RU000A1053W3 | ASSET_XFER Перевод активов |
| 2025-07-18 | `RU000A10C2L4` | 6 066,00 | RU000A10C2L4 Сэтл… | ASSET_XFER Перевод активов |
| 2025-07-18 | `SU26233RMFS5` | 5 938,00 | ОФЗ 26233… | ASSET_XFER Перевод активов |
| 2026-10-23 | `SBERP` | 0,00 | Сбербанк SBER SBERP | ASSET_XFER Перевод в Сбер |

### Transfer buys UNAC / IRAO (Σ **5 596,60**)

| Дата | Ticker | Amount | Контрагент | Comment |
|---|---|---:|---|---|
| 2025-07-18 | `UNAC` | 527,00 | Об.авиастр.корп. UNAC | ASSET_XFER Перевод активов |
| 2025-08-18 | `IRAO` | 5 069,60 | Интер РАО IRAO | ASSET_XFER Перевод активов |

**Every** Excel-only Актив buy/sell vs live Dzen is in the two tables above (7 orange rows). Market buys/sells match Dzen.

## «Начисляется на другой счёт» → bank Перевод

**2026-12-10 19:14 Europe/Moscow.** Sber-style: keep gross Дивиденды (+НДФЛ) on invest; convert matching Tinkoff Дивиденды → Перевод `И_Т_Акции`→`Tinkoff`; preserve comment. Never invent.

| | |
|---|---|
| SB nets (21) | Σ **8 665,66** (export doc) |
| Matched Tinkoff date+net | **21**/21 |
| Converted | **21** |
| Misses | **0** |

### Type reconcile after convert

| Тип | Snowball SoT | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа/покупка) | 34 107,90 / 339 185,76 | same | **0** |
| Комиссия / Купоны / НДФЛ | 147,35 / 10 588,62 / 2 878 | same | **0** |
| Дивиденды (gross invest) | 10 079,42 | 10 079,42 | **0** |
| Перевод abs | 299 907,98+8 665,66 | **308 573,64** | **0** |

## Historical Dzen-only (at load 18:18 — no longer present)

Were pre-existing; removed after load. Audit: TMOS/GLRX buys+fees, LQDT fee, GLRX coupon, ФНС НДФЛ — see store doc.
