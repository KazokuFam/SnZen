# Export fix: `Сбер_421C6YE` vs Snowball UI

Generated: **2026-12-10 00:58 Europe/Moscow**

**Snowball UI = source of truth.** Fixed xlsx matches UI type totals (Δ=0). **Do not load** until prior bad preload is rolled back.

## Bugs found

| Bug | Effect vs UI | Fix |
|---|---|---|
| API `Sell` BJ02 @7499.95 treated as Актив sell (`is_face_maturity` only @1000) | sell +22499.85 / redeem −22499.85 | CSV `REPAYMENT` keys + `is_bond_maturity_sell` via `bondMaturityDate` |
| API `Buy` STOCK_AS_DIVIDEND RU000A1099U0 49.28 | buy +49.28 | Index CSV `STOCK_AS_DIVIDEND`; skip matching API buys |
| `CASH_GAIN` mapped to «Инвестиции / Комиссия» income | fee +2.32 | Uncategorised Доход («Прочий доход») |
| Synth CSV from API labeled REPAYMENT as SELL | same redeem miss | Regenerated with official Snowball CSV `…_23.10.2026.csv` |

## UI vs fixed export

| Type | Snowball UI | Export | Δ |
|---|---:|---:|---:|
| buy | 361513.27 | 361513.27 | 0.00 |
| sell | 15924.90 | 15924.90 | 0.00 |
| fee | 391.43 | 391.43 | 0.00 |
| accruals (coupons+div+tax) | 48150.86 | 48150.86 | 0.00 |
| tax | 5266.00 | 5266.00 | 0.00 |
| deposits | 315904.59 | 315904.59 | 0.00 |
| other income | 2.32 | 2.32 | 0.00 |
| redeem | 25499.85 | 25499.85 | 0.00 |

## Pivot (Dzen cats on fixed xlsx)

| | |
|---|---:|
| НДФЛ | 5266.00 |
| Актив income (sell) | 15924.90 |
| Актив expense (buy) | 361513.27 |
| Дивиденды | 2312.32 |
| Комиссия (expense) | 391.43 |
| Купоны | 40572.54 |
| Погашение | 25499.85 |
| Перевод | 315904.59 |
| Прочий доход (uncat) | 2.32 |
| Ops rows | **268** |

## Load status

**Paused / blocked.** A preload from the bad xlsx already ran earlier this session (`posted=234`, `skipped=35`, Dzen after=285). Fixed file is on NAS; **rollback bad posts before reload**.

Bad archive: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-sber-421c6ye.BAD-preload.xlsx`

## Paths

| | |
|---|---|
| Fixed xlsx | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-sber-421c6ye.xlsx` (mtime 2026-12-10 00:57:49 Europe/Moscow) |
| CSV SoT | `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421C6YE (Облигации)_23.10.2026.csv` |
| Code | `Snowball/src/cifra_to_dzen.py` |
