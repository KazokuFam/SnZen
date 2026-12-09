# Snowball «Начисляется на другой счёт»: Сбер_421C6YE

Generated: **2026-12-10 01:31 Europe/Moscow**

Source: Snowball export CSV flag `DoNotAdjustCash=True` (= UI «Начисляется на другой счёт»)  joined to live API `Dividend` txs (`quantity`=gross  `profit`=net). Two post-CSV bond coupons (BGH8 2026-11-17  BPP2 2026-11-23) included as external (same series; cash landed on bank).

| | Gross (Всего получено) | Net (к зачислению / profit) | Gap (НДФЛ) | n |
|---|---:|---:|---:|---:|
| **Купоны** | **40 011.41** | **35 088.41** | **4 923.00** | 110 |
| **Дивиденды** | **2 655.32** | **2 312.32** | **343.00** | 4 |
| **Итого** | **42 666.73** | **37 400.73** | **5 266.00** | 114 |

## By ticker (external only)

| Ticker | Kind | n | Gross | Net | Gap |
|---|---|---:|---:|---:|---:|
| `RU000A10BPP2` | coupon | 15 | 14 134.64 | 12 668.64 | 1 466.00 |
| `RU000A10BPN7` | coupon | 18 | 13 582.08 | 11 492.08 | 2 090.00 |
| `RU000A10BGH8` | coupon | 15 | 7 827.06 | 6 909.06 | 918.00 |
| `SBERP` | div | 2 | 2 437.88 | 2 123.88 | 314.00 |
| `SU26238RMFS4` | coupon | 4 | 1 274.40 | 1 119.40 | 155.00 |
| `RU000A10BJ02` | coupon | 8 | 1 043.49 | 908.49 | 135.00 |
| `RU000A10AHU1` | coupon | 3 | 813.60 | 777.60 | 36.00 |
| `RU000A10EC63` | coupon | 8 | 448.80 | 411.80 | 37.00 |
| `RU000A1060Y4` | coupon | 3 | 304.29 | 264.29 | 40.00 |
| `RU000A10D2Y6` | coupon | 14 | 235.90 | 215.90 | 20.00 |
| `RU000A10CR50` | coupon | 15 | 217.72 | 198.72 | 19.00 |
| `SBER` | div | 2 | 217.44 | 188.44 | 29.00 |
| `RU000A10D4V8` | coupon | 7 | 129.43 | 122.43 | 7.00 |

## Notes

- Gross = API `quantity` (UI «Всего получено»); net = API `profit` (after withholding).
- Gap **5 266.00** = portfolio `dividendTaxPaid` / Tax txs — matches external gross−net.
- **Not** counted as external: 11 early coupons on BGH8/BJ02/BPP2 with `DoNotAdjustCash=False` (Σ gross=net **5 434.85**), and ETF `RU000A1099U0` 49.28 (no flag).
- CSV SoT dated 23.10.2026; live API used for amounts through 2026-12-09.
