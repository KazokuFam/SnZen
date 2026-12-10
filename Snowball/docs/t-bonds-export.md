# Export prepare: `Т_Облигации` → Dzen `И_Т_Облигации`

Generated: **2026-12-10 22:22 Europe/Moscow** (comments: tags + Snowball Note only; no invented «Выплата на 1 цб»)

**Snowball UI = source of truth. Loaded 2026-12-10 22:29 Europe/Moscow — see `docs/t-bonds-load.md`.**

| | |
|---|---|
| Tracker | SNO-19 «Выгрузка Т_Облигации» |
| Snowball portfolio | `Т_Облигации` |
| portfolioId | `019bb886-0c07-7e29-afce-104f42e31def` |
| Dzen account | `И_Т_Облигации` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-bonds.xlsx` |
| Ops rows | **650** (**640** loadable + **10** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| Col «Начисляется на другой счет» | **153** × `Да` (`qty>profit` proxy) |
| External auto-transfer tickers | **none** |
| Ready for load | **loaded** |

## Fix: comments (same as Т_Акции)

**Комментарий = Dzen tags + Snowball Примечание as-is.** Remove only our synthetic «Выплата на 1 цб… / К зачислению…». Never strip a real Note (even if it says «на 1 цб»).

- Coupons on this portfolio: Snowball Note empty → tags only, e.g. `#Assets #Bonds #ГТЛК #RU000A10CR50`
- Non-empty Notes (10 CSV rows, mostly DNL): still after tags, e.g. `#Assets #Bonds #SIBN #RU000A1017J5 [DO_NOT_LOAD|ASSET_XFER] Перевод активов`

## Fix: Амортизация → Погашение

Cash-denominated same-day dual API `Dividend` rows (`price=0`) were both booked as **Купоны**. Larger cash `qty` is Snowball **Амортизация** → Dzen **Инвестиции / Погашение**; smaller = купон.

| | Before | After | SB UI |
|---|---:|---:|---:|
| Купоны + Дивиденды | 50 327.52 + 70.75 | **44 694.32 + 70.75 = 44 765.07** | Начисления **44 765.07** |
| Погашение | 30 000.00 | **35 633.20** (= 30 000 + **5 633.20** amort) | Погашение 30 000 + Амортизация **5 633.20** |

Amort rows (6): CFK2 1330.60 / 1213.90 / 1177.70 + C3F4 786.84 / 616.14 / 508.02.

## Excel pivot vs SB — remaining gaps (DNL)

**Accruals / redeem now match SB** on loadable rows. Other pivot gaps come from including orange `DO_NOT_LOAD` rows (or from SB showing all buys/sells including transfers).

| Bucket | SB UI / API | Xlsx loadable | Xlsx + DNL | Why |
|---|---:|---:|---:|---|
| Начисления | 44 765.07 | 44 765.07 | 44 765.07 | fixed |
| Амортизация | 5 633.20 | (in Погашение) | (in Погашение) | Dzen has no separate «Амортизация»; maps to Погашение |
| Погашение | 30 000.00 | 35 633.20 | 35 633.20 | SB splits amort vs full redeem; xlsx combines both in Погашение |
| Покупка | 351 353.09 | 283 601.19 | 351 353.09 | DNL bond buys 67 751.90 (asset xfer) |
| Продажа (актив) | … | 8 222.40 | 13 819.00 | DNL IRAO+UNAC sells 5 596.60 |
| Cash / прочее | … | — | +67 751.90 gain, −7 745.55 expense, −100 xfer | DNL cash companions + balance adj |

**Pivot tip:** filter out `Проверка` starting with `DO_NOT_LOAD` (or orange rows) before comparing to SB type totals for load. Full-sheet pivot reincludes transfer/adjust noise.

## Merchants (exact live names)

| Instrument | Контрагент |
|---|---|
| `RU000A10BVW6` | `RU000A10BVW6` |
| `SIBN6P2` | `SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027` (Купоны) |
| `UNAC` | `UNAC Объединенная авиастроительная корпорация` |

## DO_NOT_LOAD (10)

| Date | Type | Контрагент | Amount | Flag |
|---|---|---|---:|---|
| 2026-03-11 | Перевод Cash_In | — | 100.00 | `CASH_XFER` |
| 2025-07-18 | Cash_Expense | — | 5 596.60 | `ASSET_XFER` |
| 2025-07-18 | Cash_Gain | — | 67 751.90 | `ASSET_XFER` |
| 2025-07-18 | Актив UNAC sell | UNAC Объединенная… | 527.00 | `ASSET_XFER` |
| 2025-07-18 | Актив IRAO sell | Интер РАО IRAO | 5 069.60 | `ASSET_XFER` |
| 2025-07-18 | Актив buy ×4 bonds | (coupon merchants) | 67 751.90 | `ASSET_XFER` |
| 2025-07-18 | Cash_Expense | — | 2 148.95 | `BALANCE_ADJ` |

## Summary by type (xlsx loadable)

| Тип | Snowball (xlsx loadable) | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 8 222.40 | 0 | −8 222.40 |
| Актив (покупка) | 283 601.19 | 0 | −283 601.19 |
| Комиссия | 234.35 | 0 | −234.35 |
| Дивиденды | 70.75 | 0 | −70.75 |
| Купоны | 44 694.32 | 0 | −44 694.32 |
| Погашение | 35 633.20 | 0 | −35 633.20 |
| НДФЛ | 3 500.00 | 0 | −3 500.00 |
| Перевод | 339 883.59 | 0 | −339 883.59 |
| **Σ** | **715 840.00** | **0** | **−715 840.00** |

## Ready checklist

- [x] Merchants 0 missing; SIBN → Купоны
- [x] Амортизация → Погашение; Начисления = SB 44 765.07
- [x] Comments: tags then Note (no ticker stuff)
- [x] DO_NOT_LOAD (10); col «Начисляется на другой счет» 153 Да
- [x] Load — 2026-12-10 22:29 Europe/Moscow

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-bonds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Облигации_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-bonds`
- PR: https://github.com/KazokuFam/SnZen/pull/4
