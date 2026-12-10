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

## Historical Dzen-only (at load 18:18 — no longer present)

Were pre-existing; removed after load (ops 429→420 with Cash_Out + cleanup). Listed for audit:

**Актив (покупка)** — 2023-07-28 TMOS 386,70 · 2023-09-27 GLRX БО-01 8 861,22 · 2023-10-06 GLRX БО-01 9 767,90

**Комиссия** — 2023-09-27 GLRX 3,50 · 2023-10-06 GLRX 3,83 · 2024-02-21 LQDT 26,99

**Купоны** — 2024-11-19 GLRX БО-01 663,10

**НДФЛ** — 2024-01-10 ФНС 63 · 2025-01-01 ФНС 7 + 750
