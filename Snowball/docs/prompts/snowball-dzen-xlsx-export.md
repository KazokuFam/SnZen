# Prompt: Snowball → Dzen XLSX export (period, all accounts)

Скопируй и подставь плейсхолдеры. Правила: `docs/snowball-dzen-xlsx-rules.md`.

Ask to Snowball (SoT):

```
выгрузи файл по всем счетам за период {ДатаНачала} {ДатаКонца}
```

Then build the Dzen import xlsx from that file. **Do NOT load** until Margo says «Загружай».

---

```
Prepare-only export for period `{ДатаНачала}` … `{ДатаКонца}` — **all Snowball accounts**.

Snowball ask: «выгрузи файл по всем счетам за период {ДатаНачала} {ДатаКонца}».
Use that export as SoT (plus API if needed for DNA qty/profit). Map each Snowball portfolio → Dzen via `docs/snowball-dzen-account-map.md`.

Do NOT load until Margo says «Загружай».

Paths:
- Period: `{ДатаНачала}` → `{ДатаКонца}`
- Snowball period file / CSV: `{CSV_PATH}` (from the ask above)
- XLSX out: `{XLSX_PATH}` (NAS `/Volumes/nas_amilena2/Активы/Дзен/`)
- Account map: `docs/snowball-dzen-account-map.md` (all portfolios in period)
- Bank / cash accounts for DNA: `{BANK_ACCOUNT}` (or per-row from account-map)
- Tags map: `{TAGS_MAP}` (default docs/snowball-dzen-counterparty-tags.md)
- Project store: write export report under `internal/` (chat-ready summary OK); sync docs store↔repo only — **never** copy md into NAS `Активы/Дзен/` (xlsx only there)

Rules (strict):
1. Snowball = SoT. Cover **every** account returned for the period; **one single xlsx** with correct Dzen счёт per row from account-map.
2. Pipeline: cifra_to_dzen.py + template (or equivalent), filtered/scoped to `{ДатаНачала}`…`{ДатаКонца}`.
3. Merchants: NEVER create. Bonds → existing ISIN coupon-format names; stocks → ticker in name. Missing → list and stop (default forbid).
4. Comment = Dzen tags at start, then Snowball Note as-is. Never invent «Выплата на 1 цб…» / «К зачислению…»; empty Note → tags only.
5. Амортизация → Инвестиции / Погашение (not Купоны). Cash duals price=0: larger qty = Погашение.
6. STOCK_AS_DIVIDEND / выплата акциями → Начисление, never Актив покупка.
7. DO_NOT_LOAD (orange): asset/cash transfers («Перевод активов/денег/в …»), balance adj («корректировк»). Keep Контрагент from Snowball when present.
8. Column «Начисляется на другой счет»: Да when API qty>profit (ignore bad CSV DoNotAdjustCash).
   - Invest rows: **gross** Купоны/Дивиденды + НДФЛ — DNA **included** in invest totals.
   - Do **not** write DNA invest→bank Перевод rows. DNA bank step is after load only, on `{BANK_ACCOUNT}`.
9. Append/update snowball-dzen-account-map.md for every portfolio touched in the period.
10. Report: period, accounts covered, path, row counts (loadable + DNL), missing merchants, type table per account (or combined with account column), DNA Да count. Wait «Загружай».
```
