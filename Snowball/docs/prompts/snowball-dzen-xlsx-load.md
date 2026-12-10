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
5. DNA «Начисляется на другой счет»=Да AFTER load:
   - Keep gross Купоны/Дивиденды (+НДФЛ) on `{DZEN_ACCOUNT}` — NEVER convert invest accruals into Перевод OUT.
   - On `{BANK_ACCOUNT}` only: find matching Доход (date + net amount); mutate in place → Перевод `{DZEN_ACCOUNT}`→`{BANK_ACCOUNT}`.
   - Preserve comment, tags, merchant. No match / mismatch → miss, do NOT invent.
6. Watch fingerprint duplicates if pre-existing ops used wrong merchant (same date/amount).

Deliver:
- posted / skipped already / DNL skipped / merchants created (must be 0) / errors
- DNA: converted count + Σ net; misses table (date, ticker, net)
- Type reconcile loadable SoT vs live Dzen; note DNA outs in Перевод
- Write docs/{slug}-load.md (+ DNA convert doc if any) to Project store; update account-map
```
