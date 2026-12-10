# HHZ3 external bank dividends → transfers: `И_Сбер_421HHZ3` → `Сбер`

Generated: **2026-12-10 01:45 Europe/Moscow**

Same rule as 421C6YE: bank-side Дивиденды income on `Сбер` matching Snowball `Сбер_421HHZ3` net → **Перевод** from `И_Сбер_421HHZ3`. Tags/comment kept. Merchants created: **0**. No invented amounts.

| | |
|---|---|
| Converted | **4** |
| Σ | **2 820.52** |
| Still missing (no bank match — left) | **6** SB payouts (SBRB + one SBERP 20 668.10) |

Note: HHZ3 CSV has `DoNotAdjustCash=False` for SBER/SBERP, but cash landed on `Сбер` as Дивиденды; Margo approved convert. Invest account already had **net** income + separate НДФЛ (not gross); left unchanged.

## Converted

| Date | Ticker | Amount (net) | SB gross (qty) | Before | After | id |
|---|---|---:|---:|---|---|---|
| 2025-08-04 | `SBER` | 182.04 | 209.04 | Доход/Дивиденды on Сбер | Перевод И_Сбер_421HHZ3 → Сбер | `4ba62e59-4cc1-4b9f-a94f-e4adbf5b860f` |
| 2025-08-04 | `SBERP` | 605.80 | 696.80 | Доход/Дивиденды on Сбер | Перевод И_Сбер_421HHZ3 → Сбер | `4fd56d10-259a-4fca-80d4-46d12d87b414` |
| 2026-08-04 | `SBER` | 196.84 | 225.84 | Доход/Дивиденды on Сбер | Перевод И_Сбер_421HHZ3 → Сбер | `b371205b-adad-4623-bdfb-016b7c6ad14b` |
| 2026-08-04 | `SBERP` | 1 835.84 | 2 107.84 | Доход/Дивиденды on Сбер | Перевод И_Сбер_421HHZ3 → Сбер | `fffe7878-61f1-45a4-96cd-7e6a892413c4` |

## 2026-08-04 on Сбер (after)

| Amount | From | Kind | Portfolio |
|---:|---|---|---|
| 97.92 | И_Сбер_421C6YE | Перевод | 421C6YE |
| 196.84 | И_Сбер_421HHZ3 | Перевод | HHZ3 |
| 1 213.68 | И_Сбер_421C6YE | Перевод | 421C6YE |
| 1 835.84 | И_Сбер_421HHZ3 | Перевод | HHZ3 |

## Not converted (no matching bank income)

| Date | Ticker | SB net | Reason |
|---|---|---:|---|
| 2026-02-08 | `SBRB` | 19.25 | No Сбер income for this amount — do not invent |
| 2026-02-08 | `SBRB` | 15.13 | No Сбер income for this amount — do not invent |
| 2026-02-08 | `SBRB` | 4.13 | No Сбер income for this amount — do not invent |
| 2026-02-09 | `SBRB` | 30.25 | No Сбер income for this amount — do not invent |
| 2026-09-11 | `SBRB` | 0.61 | No Сбер income for this amount — do not invent |
| 2026-10-23 | `SBERP` | 20 668.10 | No Сбер income for this amount — do not invent |

## Rule reminder

Never create bank-side Перевод when the matching amount is missing or mismatched on `Сбер`.
