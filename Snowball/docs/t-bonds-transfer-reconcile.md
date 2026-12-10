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

