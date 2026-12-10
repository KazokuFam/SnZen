# Prompt: Load XLSX → Dzen

Скопируй после «Загружай». Правила: `docs/snowball-dzen-xlsx-rules.md`.

---

```
Margo: «Загружай».

Load `{XLSX_PATH}` → Dzen account `{DZEN_ACCOUNT}` (Snowball `{PORTFOLIO}`).
Bank for DNA: `{BANK_ACCOUNT}`.

Hard rules:
1. Skip all DO_NOT_LOAD rows; never load them. Skip amt < 0.01.
2. NEVER create Dzen merchants. Exact match only (bonds by ISIN coupon-format; stocks by ticker). Missing → stop.
3. Before load: refresh Контрагент→теги from live Dzen → `{TAGS_MAP}` (+ repo/NAS copies).
4. Comments already in xlsx: tags + Note; do not re-invent payout text.
5. Upsert **all** invest loadable ops first (incl. DNA gross Купоны/Дивиденды + НДФЛ). Invest totals **include** DNA — never strip DNA; never create DNA Перевод OUT on `{DZEN_ACCOUNT}` during load.
6. DNA «Начисляется на другой счет»=Да — **only AFTER** invest upsert finishes, on `{BANK_ACCOUNT}` only:
   - Keep gross Купоны/Дивиденды (+НДФЛ) on `{DZEN_ACCOUNT}` — NEVER convert invest accruals into Перевод OUT.
   - Find matching bank Доход (date + net). Dual-leg Перевод invest→bank is **forbidden** for DNA (creates invest OUT). Keep/restore bank incomes as Купоны/Дивиденды; preserve comment, tags, merchant.
   - No match / mismatch → miss, do NOT invent.
7. Watch fingerprint duplicates if pre-existing ops used wrong merchant (same date/amount).

Deliver:
- posted / skipped already / DNL skipped / merchants created (must be 0) / errors
- DNA: bank-side handled count; misses table (date, ticker, net); confirm invest DNA OUTs = 0
- Type reconcile loadable SoT vs live Dzen (invest Купоны/Дивиденды/НДФЛ include DNA gross; Перевод = cash only)
- Write docs/{slug}-load.md (+ DNA doc if any) to Project store; update account-map
```
