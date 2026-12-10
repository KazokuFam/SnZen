# Transfer reconcile: `Т_ИИС` ↔ `И_Т_ИИС`

Generated: **2026-12-11 01:29 Europe/Moscow**

**Snowball = source of truth. No invented bank Перевод.**

## Screenshots bridge

| Source | Number | Meaning |
|---|---:|---|
| Snowball UI **Перевод** | **7 267 587,11** | Cash transfers abs (loadable xlsx IN; **0** OUT in SoT cash) |
| Dzen UI **ПЕРЕВОДЫ +** | **+7 261 909,42** | **Net** = IN − OUT (not gross abs) |
| Gap SB − Dzen UI | **5 677,69** | Exactly DNA bank convert OUT Σ |

```
Dzen net  7 261 909,42  =  IN 7 267 587,11  −  OUT 5 677,69 (DNA×11)
Snowball  7 267 587,11  =  cash Перевод only (DNA dividends stay Дивиденды in SB)
```

## Net vs gross

| Metric | Snowball SoT | Dzen live | Δ |
|---|---:|---:|---:|
| IN | 7 267 587.11 | 7 267 587.11 | **0.00** |
| OUT | 0.00 (+ DNA expected 5 677.69 after convert) | 5 677.69 | **0.00** vs DNA matched |
| **Net (IN−OUT)** | 7 267 587.11 | **7 261 909.42** | −5 677.69 (= DNA OUT) |
| Abs (IN+OUT) | 7 267 587.11 | 7 273 264.80 | +5 677.69 (= DNA OUT) |

Fingerprint: xlsx transfers **35** + DNA OUT **11** = **46** Dzen ops; matched **46/46**; Dzen-only **0**; Snowball-only **0**.

## DNA bank conversions (11)

Invest accruals kept as **Дивиденды + НДФЛ**. Matching Tinkoff incomes mutated → Перевод `И_Т_ИИС`→`Tinkoff`.

| Date | Ticker | Gross | Tax | Net |
|---|---|---:|---:|---:|
| 2026-10-07 | OZPH | 34.3 | 4.0 | 30.3 |
| 2026-08-04 | VTBR | 1116.65 | 142.0 | 974.65 |
| 2026-07-23 | MOEX | 978.5 | 127.0 | 851.5 |
| 2026-07-13 | OZPH | 18.9 | 3.0 | 15.9 |
| 2026-06-08 | OZPH | 18.9 | 3.0 | 15.9 |
| 2026-01-15 | OZPH | 18.9 | 2.0 | 16.9 |
| 2025-10-09 | OZPH | 16.54 | 2.0 | 14.54 |
| 2025-07-25 | MOEX | 1305.5 | 169.0 | 1136.5 |
| 2025-07-25 | VTBR | 2941.7 | 353.0 | 2588.7 |
| 2025-07-08 | OZPH | 19.6 | 3.0 | 16.6 |
| 2025-06-09 | OZPH | 18.2 | 2.0 | 16.2 |
| **Σ** | | | | **5677.69** |

## DNA misses (not converted — do not invent)

Invest gross+НДФЛ OK on `И_Т_ИИС`. No matching Tinkoff Доход → **no** bank Перевод created.

| Date | Ticker | Gross | Tax | Net |
|---|---|---:|---:|---:|
| 2025-01-13 | OZPH | 12.6 | 2.0 | 10.6 |
| 2024-06-28 | MOEX | 867.5 | 113.0 | 754.5 |
| **Σ** | | | | **765.10** |

If those bank incomes appear later, convert in place; until then they correctly stay out of Перевод.

## Mismatches beyond DNA

**None.** No Dzen-only / Snowball-only transfer ops outside xlsx cash + DNA matched nets.

## Checks

| Check | Result |
|---|---|
| Invented bank Перевод | **0** |
| DNA invest→Перевод on invest side | **never** (gross+НДФЛ kept) |
| Dzen UI net = IN − DNA OUT | **yes** (= screenshot) |
| SB UI = Dzen IN | **yes** |
