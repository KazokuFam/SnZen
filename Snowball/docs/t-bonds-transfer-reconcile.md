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

## Transfer totals bridge — 2026-12-10 22:47 Europe/Moscow

**Apples ≠ oranges.** Dzen «ПЕРЕВОДЫ **+199 514,65**» is **net** (IN − OUT). Snowball pivot columns **280 274,59** and **59 609** are **gross sides**, and **59 609** is only the one native cash withdrawal — it does **not** include DNA→Перевод outs.

### What each number is

| Number | Meaning |
|---|---|
| SB **280 274,59** | Gross **IN** to `Т_Облигации` / xlsx Перевод with credit=`И_Т_Облигации` (top-ups from cash accounts) |
| SB **59 609** | Gross **OUT** native only — single `2025-05-23` «Вывод ДС…» invest→Tinkoff |
| DNA **21 250,94** | **152** external coupon nets converted on load to invest→Tinkoff Перевод (were bank Купоны in Dzen before; **not** a Snowball «Перевод» pivot column) |
| Dzen **+199 514,65** | UI **net** transfers on `И_Т_Облигации` = all IN − all OUT (includes DNA outs + the +100 from `И_Т_Акции`) |

### Exact bridge → Dzen +199 514,65

| Component | Amount | in Dzen? | in SB pivot? |
|---|---:|:---:|:---:|
| SB IN (top-ups) | +280 274,59 | yes | yes (280 274,59) |
| SB native OUT (2025-05-23) | −59 609,00 | yes | yes (59 609) |
| DNA→Перевод OUT (152) | −21 250,94 | yes | **no** (were coupons on bank, not SB Перевод) |
| **SB comparable net** | **+199 414,65** | — | — |
| Dzen-only IN from `И_Т_Акции` | +100,00 | yes | no (DNL Cash_In not loaded; stocks Cash_Out) |
| IRAO DNA miss 61,75 | 0 | no (not invented) | no |
| **Dzen UI ПЕРЕВОДЫ** | **+199 514,65** | yes | — |

```
280 274,59 − 59 609 − 21 250,94 = 199 414,65
199 414,65 + 100 = 199 514,65  ← Dzen
```

Why `280 374,59 − 59 609` fails: that mixes **Dzen IN** (already +100) with **SB OUT without DNA**, so it still skips **−21 250,94**.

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

## DNA bank convert v2 — 2026-12-10 23:21 Europe/Moscow

Converted **152** Tinkoff incomes → Перевод invest→Tinkoff · Σ **21 250.94**. Invest accruals **152/152** kept. Miss: IRAO **61,75**. Transfer net now **199 514.65**. Details: [t-bonds-dna-bank-convert.md](t-bonds-dna-bank-convert.md).
