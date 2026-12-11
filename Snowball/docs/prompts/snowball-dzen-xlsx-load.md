# Prompt: Load period XLSX → Dzen

Скопируй после «Загружай». Правила: `docs/snowball-dzen-xlsx-rules.md`.

Source file = period export from «выгрузи файл по всем счетам за период {ДатаНачала} {ДатаКонца}».

---

```
Margo: «Загружай».

Load period file `{XLSX_PATH}` (Snowball all accounts, `{ДатаНачала}` … `{ДатаКонца}`) into Dzen.
Account map: `docs/snowball-dzen-account-map.md` (row → Dzen `{DZEN_ACCOUNT}` / portfolio).
Bank for DNA: `{BANK_ACCOUNT}` (per invest account from map when several).

Hard rules:
1. Skip all DO_NOT_LOAD rows; never load them. Skip amt < 0.01.
2. NEVER create Dzen merchants. Exact match only (bonds by ISIN coupon-format; stocks by ticker). Missing → stop.
3. Before load: refresh Контрагент→теги from live Dzen → `{TAGS_MAP}` (+ repo/store copies; never write tags md to NAS Дзен).
4. Comments already in xlsx: tags + Note; do not re-invent payout text.
5. Upsert by Dzen account from account-map. Load **all** invest loadable ops first (incl. DNA gross Купоны/Дивиденды + НДФЛ). Invest totals **include** DNA — never strip DNA.
6. DNA «Начисляется на другой счет»=Да — **only AFTER** invest upsert finishes, on `{BANK_ACCOUNT}` only:
   - Keep gross Купоны/Дивиденды (+НДФЛ) on invest — NEVER convert invest accruals into Перевод OUT during load.
   - Bank-side matching (date + net) per locked rules in snowball-dzen-xlsx-rules.md; preserve comment, tags, merchant when present.
   - No match / mismatch → miss, do NOT invent.
7. Watch fingerprint duplicates if pre-existing ops used wrong merchant (same date/amount).

Deliver:
- posted / skipped already / DNL skipped / merchants created (must be 0) / errors — by account if multi
- DNA: bank-side handled + misses (date, ticker, net); confirm invest accruals kept
- Type reconcile loadable SoT vs live Dzen per account (or combined)
- Write docs/{slug}-load.md (+ DNA doc if any) to Project store; update account-map
```
