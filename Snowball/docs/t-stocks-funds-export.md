# Export prepare: `Т_Акции, фонды` → Dzen `И_Т_Акции`

Generated: **2026-12-10 17:39 Europe/Moscow** (comment/note-after-tags fix)

**Snowball UI = source of truth. Prepare-only — do not load until Margo says «Загружай».**

| | |
|---|---|
| Tracker | SNO-18 «Выгрузка Т_Акции фонды» |
| Snowball portfolio | `Т_Акции, фонды` |
| portfolioId | `019bb881-f5c3-75d4-99c7-dc9621d3fa7f` |
| Dzen account | `И_Т_Акции` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` |
| Ops rows | **410** (**398** loadable + **12** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **0** |
| Merchants created | **0** |
| STOCK_AS_DIVIDEND | **0** |
| External payouts | **none** |
| Ready for load | **yes** (wait for «Загружай») |

## Почему Примечание «не после тегов»?

**Bug (fixed):** buy/sell/fee rows hardcoded `comment = ticker`, so after `#Assets …` the free-text slot was the ticker (`… #IRAO IRAO`), and Snowball `Note` was ignored except on `DO_NOT_LOAD` via `flag_do_not_load`.

**Correct mapping now:**

1. Body = Snowball **Примечание** (`Note`) when non-empty; else empty.
2. `apply_invest_comment_tags` prefixes `#Assets …` → `#tags… <Примечание>`.
3. Dividends/coupons already used `Note` (or synthetic payout text) — unchanged.
4. Cash_In/Out already used `Note` — unchanged.

**This portfolio’s synth CSV:** only **12** rows have `Note` (all transfers/balance adj → `DO_NOT_LOAD`). Ordinary buys/sells have empty Note → comments are **tags only** (e.g. `#Assets #Stocks #TATNP`). API cache has no note field, so empty Notes are a data limit of the synth CSV, not a second code drop.

### Examples (rebuilt xlsx)

| Case | Комментарий |
|---|---|
| Buy IRAO (no Note) | `#Assets #Stocks #IRAO` |
| Sell SBERP transfer | `#Assets #Stocks #Сбербанк #SBERP [DO_NOT_LOAD\|ASSET_XFER] Перевод в Сбер` |
| Buy IRAO transfer | `#Assets #Stocks #IRAO [DO_NOT_LOAD\|ASSET_XFER] Перевод активов` |
| Dividend TPAY | `#Assets #ETF #TPAY TPAY. Выплата на 1 цб …` (synthetic; CSV Note empty) |

Code: `trade_comment()` + buy/sell paths in `src/cifra_to_dzen.py`.

## Merchants (exact live Zenmoney names)

| Ticker | Контрагент | xlsx rows |
|---|---|---:|
| `TATNP` | `TATNP Татнефть` | 2 |
| `MAGN` | `MAGN ММК` | 2 |
| `ETLN` | `ETLN Эталон` | 4 |
| `TKVM` | `TKVM Квадратные метры` | 2 |

Never created.

## DO_NOT_LOAD — full list (12)

Unchanged. Orange + Проверка. Notes after tags (no trailing ticker).

| Date | Type in xlsx | Amount | Flag | Note |
|---|---|---:|---|---|
| 2026-10-23 | Доход / Актив (SBERP ×71 @0) | 0.00 | `ASSET_XFER` | Перевод в Сбер |
| 2026-03-11 | Перевод (Cash_Out) | 100.00 | `CASH_XFER` | Перевод денег между счетами |
| 2025-08-18 | Расход / Актив (IRAO ×1600) | 5 069.60 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A1017J5 ×47) | 36 880.90 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A1053W3 ×19) | 18 867.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (RU000A10C2L4 ×6) | 6 066.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход / Актив (SU26233RMFS5 ×10) | 5 938.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Расход / Актив (UNAC ×1000) | 527.00 | `ASSET_XFER` | Перевод активов |
| 2025-07-18 | Доход (Cash_Gain) | 5 596.60 | `ASSET_XFER` | Перевод активов IRAO и UNAC |
| 2025-07-18 | Расход (Cash_Expense) | 67 751.90 | `ASSET_XFER` | Перевод активов (bond companion) |
| 2025-07-18 | Расход (Cash_Expense) | 4.02 | `BALANCE_ADJ` | Корректировка баланса на 03.06.2026 |
| 2023-02-02 | Перевод (Cash_In ~0) | 0.00 | `BALANCE_ADJ` | корректировки баланса по этой валюте |

## Ready checklist

- [x] DO_NOT_LOAD (12) incl. SBERP «Перевод в Сбер»
- [x] Merchants exact live names; **0** new
- [x] Comment = tags + Snowball Note (no ticker stuffing)
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_Акции_фонды_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-stocks-funds`
- PR: https://github.com/KazokuFam/SnZen/pull/3
