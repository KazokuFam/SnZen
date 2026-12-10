# Prompt: Snowball → Dzen XLSX export (prepare-only)

Скопируй и подставь плейсхолдеры. Правила: `docs/snowball-dzen-xlsx-rules.md`.

---

```
Prepare-only export: Snowball `{PORTFOLIO}` (`{PORTFOLIO_ID}`) → Dzen `{DZEN_ACCOUNT}`.

Do NOT load until Margo says «Загружай».

Paths:
- XLSX out: `{XLSX_PATH}`
- CSV (if any): `{CSV_PATH}`
- NAS Дзен: `/Volumes/nas_amilena2/Активы/Дзен/`
- External cash / bank: `{BANK_ACCOUNT}`
- Tags map: `{TAGS_MAP}` (default docs/snowball-dzen-counterparty-tags.md)
- Project store docs: write export report there + sync repo/NAS

Rules (strict):
1. Snowball = SoT. Pipeline: cifra_to_dzen.py + template.
2. Merchants: NEVER create. Bonds → existing ISIN coupon-format names; stocks → ticker in name. Missing → list and stop (or yellow only if Margo allowed create — default forbid).
3. Comment = Dzen tags at start, then Snowball Note as-is. Never invent «Выплата на 1 цб…» / «К зачислению…»; empty Note → tags only. Never stuff ticker into comment body.
4. Амортизация → Инвестиции / Погашение (not Купоны). Cash duals price=0: larger qty = Погашение.
5. STOCK_AS_DIVIDEND / выплата акциями → Начисление, never Актив покупка.
6. DO_NOT_LOAD (orange): asset/cash transfers («Перевод активов/денег/в …»), balance adj («корректировк»). Keep Контрагент from Snowball when present.
7. Column «Начисляется на другой счет»: Да when API qty>profit (ignore bad CSV DoNotAdjustCash).
   - Invest xlsx: **gross** Купоны/Дивиденды + НДФЛ — DNA is **included** in invest totals (never exclude).
   - Do **not** write DNA invest→bank Перевод rows. DNA bank step is after load only, on `{BANK_ACCOUNT}`.
8. Append/update snowball-dzen-account-map.md row.
9. Report: path, row counts (loadable + DNL), missing merchants, type table (Тип|SB|Dzen|Δ with Dzen=0; DNA gross in Купоны/Дивиденды/НДФЛ), DNA Да count. Wait «Загружай».
```
