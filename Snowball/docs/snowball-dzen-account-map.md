# Snowball ↔ Dzen account map

Durable mapping of Snowball portfolios to Dzen accounts and generated upload xlsx files.

**Update this file whenever a new upload xlsx is generated.**

Base folder for xlsx: `/Volumes/nas_amilena2/Активы/Дзен/`

| Snowball portfolio | portfolioId | Dzen account | xlsx path | rows | mtime (Europe/Moscow) | notes |
|---|---|---|---|---:|---|---|
| ЦИFРА | `019a6f88-c2f9-7547-af01-f18aff124b74` | `И_Цифра` | `dzenanalytics-import-2026-12-07-cifra.xlsx` | 1390 | 2026-12-08 00:50:56 | Defaults in `cifra_to_dzen.py`; external cash Tinkoff / FFR |
| ВТБ_13GBZB (БС) | `97dcb1e5-468d-4f1e-abf0-0fe83a4a37a6` | `И_ VTB _13GBZB (БС)` | `dzenanalytics-import-2026-12-07-vtb-13gbzb.xlsx` | 32 | 2026-12-09 14:06:22 | `--dividend-external VTBR=VTB_2987` + `SU26229RMFS3=VTB_2987`; cash `VTB` |
| ВТБ_ 143Y8Q (ИИС) | `0197e6ff-a6fa-7d2a-8e67-b2e0f5d434d5` | `И_VTB_143Y8Q (ИИС)` | `dzenanalytics-import-2026-12-09-vtb-143y8q-iis.xlsx` | 32 | 2026-12-09 20:42:08 | `--auto-dividend-external` → none; cash `VTB`; sell body = totalAmount+commission (BK17 1806.15); 2 new counterparties (yellow) |
| ВТБ_13GBZB/1H108 (Инвесткопилка) | `934cd76e-aac4-4728-8308-0bd7fc9add2f` | `И_VTB_ 1H108 (копилка)` | `dzenanalytics-import-2026-12-09-vtb-1h108.xlsx` | 41 | 2026-12-09 23:21:51 | cash `VTB`; LQDT only; merchants 0 new |
| Сбер_421HHZ3 (Акции) | `3314fe8e-07c0-432f-9505-dae7d3e3b311` | `И_Сбер_421HHZ3` | `dzenanalytics-import-2026-12-10-sber-421hhz3.xlsx` | 67 | 2026-12-10 00:29:00 | cash `Сбер`; loaded Δ=0 |
| Сбер_421HHYF (Инвесткопилка) | `6ff0599b-bd06-46ee-8e3b-6b17a6a42c95` | `И_Сбер_копилка` | `dzenanalytics-import-2026-12-10-sber-421hhyf.xlsx` | 66 | 2026-12-10 00:40:00 | cash `Сбер`; SAFE→`SAFE Фонд Консервативный смарт`; loaded Δ=0 |
| Сбер_421C6YE (Облигации) | `1bd818ac-19f2-4128-a3be-129656014dda` | `И_Сбер_421C6YE` | `dzenanalytics-import-2026-12-10-sber-421c6ye.xlsx` | 268 | 2026-12-10 01:07:07 | gross accruals 48 150.86; NDFL 5 266.00; type Δ=0; merchants 0; 2026-12-10 01:06 Europe/Moscow|
| Альфа_11348798 (БС) | `0197e6f9-ee64-7d33-a84e-de84133a3c82` | `И_Альфа_БС (RUR) 30601810800131348798` | `dzenanalytics-import-2026-12-10-alfa-bs.xlsx` | 59 | 2026-12-10 12:15 | cash `Альфа-банк`; STOCK_AS_DIVIDEND 152.46→accruals; UI Buy/Accruals Δ=0; wait «Загружай» |
| Альфа_11375658 (ИИС) | `0197e6fb-32ec-7621-bbc9-5d73cd8072ef` | `И_Альфа_ИИС (RUR) 30601810900131375658` | `dzenanalytics-import-2026-12-10-alfa-iis.xlsx` | 80 | 2026-12-10 12:39 | cash `Альфа-банк`; loaded Δ=0; merchants 0; CJ92 merchant fixed; 2026-12-10 12:58 Europe/Moscow |
| T_Инвесткопилка | `8c555f9f-ae80-4b9b-872b-4f6640b396c4` | `И_Т_Копилка` | `dzenanalytics-import-2026-12-10-t-investkopilka.xlsx` | 669 | 2026-12-10 13:57 | cash `Tinkoff`; TRUR→`TRUR Вечный портфель`; loaded Δ=0; merchants 0; 2026-12-10 14:50 Europe/Moscow |
| Т_Акции, фонды | `019bb881-f5c3-75d4-99c7-dc9621d3fa7f` | `И_Т_Акции` | `dzenanalytics-import-2026-12-10-t-stocks-funds.xlsx` | 431 | 2026-12-10 18:12 | loaded; Cash_Out→`И_Т_Облигации`; 21 external div→Tinkoff Перевод Σ8665.66; type Δ0; merchants 0; 2026-12-10 19:14 Europe/Moscow |
| Т_Облигации | `019bb886-0c07-7e29-afce-104f42e31def` | `И_Т_Облигации` | `dzenanalytics-import-2026-12-10-t-bonds.xlsx` | 650 | 2026-12-10 22:50 | loaded; DNA bank→xfer **reverted** (152); invest accruals kept; xfer net Δ=+100 only; 2026-12-10 22:50 Europe/Moscow |
| Т_ИИС | `019b4d04-4a96-7981-84f5-4e9ab6fcfeaf` | `И_Т_ИИС` | `dzenanalytics-import-2026-12-10-t-iis.xlsx` | 1044 | 2026-12-10 23:59 | cash `Tinkoff`; prepare-only; merchants **0** still missing (36/36 live 2026-12-11); tags refreshed 137 cp; wait «Загружай» (+ re-export recommended); 2026-12-11 00:53 Europe/Moscow |

## Related

- **XLSX rules + prompts**: [snowball-dzen-xlsx-rules.md](snowball-dzen-xlsx-rules.md) · [prompts/](prompts/)
- **Контрагент → теги** (Инвестиции): [snowball-dzen-counterparty-tags.md](snowball-dzen-counterparty-tags.md)
- **Export/load report format** (type + per-asset): [snowball-dzen-report-format.md](snowball-dzen-report-format.md)  
  Tags go at the **start** of the Dzen comment, e.g. `#Assets #Bonds #ГазпромКапитал #RU000A106AT1`.

## Maintenance

1. After `cifra_to_dzen.py` writes a new/updated xlsx, add or refresh the row (path, rows, mtime, notes).
2. Keep copies in sync:
   - Project store: `docs/snowball-dzen-account-map.md`
   - Repo: `Snowball/docs/snowball-dzen-account-map.md`
   - NAS: `/Volumes/nas_amilena2/Активы/Дзен/snowball-dzen-account-map.md`
3. When investment tag lines change, update `snowball-dzen-counterparty-tags.md` the same way (store + repo + NAS).
