# Tags fix: `И_Сбер_421C6YE` invest comments

Generated: **2026-12-10 01:17 Europe/Moscow**

All invest ops (buy/sell/coupon/redeem/fee/ndfl/div) must start with `#Assets …`.

| | |
|---|---|
| Tags refreshed | yes (116 rows) |
| Export | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-sber-421c6ye.xlsx` — invest comments tagged |
| Dzen updates | **15** comments prefixed |
| Already tagged | **243** |
| Still missing | **0** |
| Merchants created | **0** |

## BJ02

- Redeem + fee now use `#Assets #Bonds #ALRS #RU000A10BJ02` at comment start.
- Export `cifra_to_dzen.py` applies tags via `--tags-map` on all invest cats including Погашение and Комиссия.

## Sources

- Tags: `docs/snowball-dzen-counterparty-tags.md`
- Code: `src/cifra_to_dzen.py` (`apply_invest_comment_tags`)
