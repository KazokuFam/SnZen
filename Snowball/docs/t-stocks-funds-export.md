# Export prepare: `Т_Акции, фонды` → Dzen `И_Т_Акции`

Generated: **2026-12-10 18:12 Europe/Moscow** (DNL payees + stock-div→Дивиденды + НДФЛ crumbs)

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Ops rows | **431** (**419** loadable + **12** `DO_NOT_LOAD`) |
| New merchants | **0** |
| Ready for load | **yes** (wait for «Загружай») |

## Fixes

1. DO_NOT_LOAD Контрагент kept from Snowball when present (`Об.авиастр.корп. UNAC`); never create.
2. 21 false-«РЕПО» stock dividends → `Дивиденды` (gross) + `НДФЛ` crumbs. **No РЕПО on this account.**
3. НДФЛ **2 878** = Tax API 1 622 + crumbs 1 256 (= SB `Налог`).

## Tax crumbs 1 256

| Date | Ticker | Gross | Net | Withheld |
|---|---|---:|---:|---:|
| 2025-07-22 | MTSS | 700,00 | 616,00 | 84,00 |
| 2025-07-25 | VTBR | 511,60 | 449,60 | 62,00 |
| 2025-07-25 | MOEX | 522,20 | 454,20 | 68,00 |
| 2025-11-05 | EUTR | 81,80 | 70,80 | 11,00 |
| 2026-01-29 | EUTR | 91,70 | 79,70 | 12,00 |
| 2026-06-24 | IRAO | 771,42 | 672,42 | 99,00 |
| 2026-07-13 | KZOS | 57,00 | 50,00 | 7,00 |
| 2026-07-15 | LSRG | 156,00 | 136,00 | 20,00 |
| 2026-07-15 | MRKV | 212,00 | 184,00 | 28,00 |
| 2026-07-23 | MOEX | 391,40 | 340,40 | 51,00 |
| 2026-07-24 | MTSS | 1 400,00 | 1 230,00 | 170,00 |
| 2026-07-31 | SNGSP | 110,50 | 96,50 | 14,00 |
| 2026-08-04 | DOMRF | 1 234,40 | 1 073,40 | 161,00 |
| 2026-08-04 | RTKMP | 271,00 | 238,00 | 33,00 |
| 2026-08-04 | SBERP | 2 446,60 | 2 131,60 | 315,00 |
| 2026-08-04 | TRNFP | 408,34 | 359,34 | 49,00 |
| 2026-08-04 | VTBR | 291,30 | 254,30 | 37,00 |
| 2026-08-13 | T | 50,60 | 43,60 | 7,00 |
| 2026-10-14 | BTBR | 46,10 | 40,10 | 6,00 |
| 2026-10-15 | T | 75,20 | 65,20 | 10,00 |
| 2026-10-16 | GMKN | 92,50 | 80,50 | 12,00 |
| **Σ** | | **9 921,66** | **8 665,66** | **1 256,00** |

## «Начисляется на другой счёт» / UI dotted underline

Checked **2026-12-10 19:08 Europe/Moscow**. Portfolio `019bb881-f5c3-75d4-99c7-dc9621d3fa7f`.

### Field reality
| Source | Field | Status |
|---|---|---|
| CSV import/export | `DoNotAdjustCash` | Documented = UI flag, but **Dec-10 broker exports are broken**: DIVIDEND/COUPON emit `False` + `FeeTax=0` even when UI is set. Proven: Сбер_421C6YE same coupon 2025-06-04 SU26238 — Oct CSV `True`/`FeeTax=9`, Dec CSV `False`/`FeeTax=0`. |
| Transactions list API | *(absent)* | Dividend objects only have `date,ticker,type,price,quantity,totalAmount,currency,commission,profit` — **no** DoNotAdjustCash. |
| UI | dotted amount | Margo: = «Начисляется на другой счёт». Shows **net** (`profit`). |

**Proxy used here:** API Dividend with `quantity` (gross) > `profit` (net). Matches UI examples (GMKN +80,50 / T +65,20 / BTBR +40,10). CSV DNA ignored for accruals.

### All such ops (21) — Date · Ticker · gross / net / tax

| Date | Ticker | Gross `quantity` | Net `profit` (=UI) | Tax |
|---|---|---:|---:|---:|
| 2025-07-22 | MTSS | 700,00 | 616,00 | 84,00 |
| 2025-07-25 | MOEX | 522,20 | 454,20 | 68,00 |
| 2025-07-25 | VTBR | 511,60 | 449,60 | 62,00 |
| 2025-11-05 | EUTR | 81,80 | 70,80 | 11,00 |
| 2026-01-29 | EUTR | 91,70 | 79,70 | 12,00 |
| 2026-06-24 | IRAO | 771,42 | 672,42 | 99,00 |
| 2026-07-13 | KZOS | 57,00 | 50,00 | 7,00 |
| 2026-07-15 | LSRG | 156,00 | 136,00 | 20,00 |
| 2026-07-15 | MRKV | 212,00 | 184,00 | 28,00 |
| 2026-07-23 | MOEX | 391,40 | 340,40 | 51,00 |
| 2026-07-24 | MTSS | 1 400,00 | 1 230,00 | 170,00 |
| 2026-07-31 | SNGSP | 110,50 | 96,50 | 14,00 |
| 2026-08-04 | DOMRF | 1 234,40 | 1 073,40 | 161,00 |
| 2026-08-04 | RTKMP | 271,00 | 238,00 | 33,00 |
| 2026-08-04 | SBERP | 2 446,60 | 2 131,60 | 315,00 |
| 2026-08-04 | TRNFP | 408,34 | 359,34 | 49,00 |
| 2026-08-04 | VTBR | 291,30 | 254,30 | 37,00 |
| 2026-08-13 | T | 50,60 | 43,60 | 7,00 |
| 2026-10-14 | BTBR | 46,10 | **40,10** | 6,00 |
| 2026-10-15 | T | 75,20 | **65,20** | 10,00 |
| 2026-10-16 | GMKN | 92,50 | **80,50** | 12,00 |
| **Σ** | | **9 921,66** | **8 665,66** | **1 256,00** |

Other DIVIDEND/COUPON (40): `profit=quantity`, CSV DNA False — no UI-net/tax crumb pattern.  
CSV `DoNotAdjustCash=True` still only the 12 asset/cash xfer + bal-adj rows (→ orange DO_NOT_LOAD), not these accruals.

Full narrative: store `docs/t-stocks-funds-export.md`.
