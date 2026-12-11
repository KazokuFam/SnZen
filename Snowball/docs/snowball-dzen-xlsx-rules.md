# Snowball → Dzen: правила XLSX (export / load / reconcile)

**Snowball = source of truth.** Dzen проверяется по нему.  
Жди «Загружай» перед load. Prepare-only до явной команды.

**Period flow:** ask Snowball «выгрузи файл по всем счетам за период `{ДатаНачала}` `{ДатаКонца}`» → build xlsx → load → reconcile.

Копии docs: Project store `docs/` · Repo `Snowball/docs/` (sync store↔repo only).  
NAS `/Volumes/nas_amilena2/Активы/Дзен/` = load/upload xlsx only — **no** development md/prompts.

См. также: [account-map](snowball-dzen-account-map.md) · [теги](snowball-dzen-counterparty-tags.md) · [формат отчёта](snowball-dzen-report-format.md) · [prompts/](prompts/).

---

## 1. Общие

| Правило | Деталь |
|---|---|
| SoT | Snowball period file (all accounts) + API as needed. Не выдумывать суммы/комменты/переводы |
| Period | `{ДатаНачала}` … `{ДатаКонца}` — export/load/reconcile scoped to this range |
| Multi-account | Cover **all** accounts in the Snowball period file; map via account-map |
| Merchants | **Никогда не создавать** на load. Stocks — ticker в имени; bonds — **ISIN** в coupon-format (`RU000… ISSUER купон…`). Нет мерчанта → стоп, сказать Margo |
| GLRX-like | Один ticker: акции → stock merchant; облигации → ISIN coupon merchant |
| Account map | После каждого xlsx — строки в `snowball-dzen-account-map.md` for every portfolio touched |
| Tags map | Перед load — refresh `snowball-dzen-counterparty-tags.md` из live Dzen |
| Pipeline | `Snowball/src/cifra_to_dzen.py` + NAS template → xlsx |

### DNA (locked)

1. **Invest totals include DNA.** Keep **gross** Купоны/Дивиденды (+НДФЛ) on the invest account. Do **not** exclude DNA from invest type totals. Do **not** create DNA **Перевод OUT** on invest.
2. **DNA bank handling is AFTER invest load.** First upsert all invest ops (including DNA gross). Only then touch `{BANK_ACCOUNT}`: find matching Доход (date + net). **Never** during invest load turn DNA into invest→bank Перевод OUTs.
3. Dual-leg Перевод `invest→bank` in Zenmoney always posts an invest OUT — **forbidden for DNA**. Bank-side: keep/restore matching incomes as Купоны/Дивиденды (comments/tags/merchant preserved). No match → miss, do **not** invent.

---

## 2. Export (xlsx)

### Комментарий

```
#Assets #Class #Issuer #Instrument[ Snowball Note]
```

- Теги **в начале**; затем Snowball **Примечание** as-is.
- **Не** подставлять ticker/ISIN вместо Note.
- **Не** синтезировать «Выплата на 1 цб…» / «К зачислению…» / DRAW, если Note пуст → **только теги**.
- Реальный Note со словами «на 1 цб» — **оставить** (это SoT).

### Категории

| Snowball | Dzen |
|---|---|
| Купон / Начисление (bond) | `Инвестиции / Купоны` |
| Дивиденд (stock) | `Инвестиции / Дивиденды` |
| **Амортизация** | `Инвестиции / Погашение` (**не** Купоны) |
| Погашение (full redeem) | `Инвестиции / Погашение` |
| Buy / Sell | `Инвестиции / Актив` |
| Fee | `Инвестиции / Комиссия` |
| НДФЛ / tax gap | `Госуслуги / НДФЛ` |
| Cash top-up / withdraw | `Перевод` |
| STOCK_AS_DIVIDEND / «Выплата в виде акций» | **Начисление** (Дивиденды), **не** Актив покупка |
| РЕПО heuristics на stock Dividend | **запрещены** — остаются Дивиденды |

Cash duals `price=0` same day: **больший** qty → Погашение (амортизация), меньший → Купон.

Buy body = price×qty (+ NKD); fee отдельно. Sell body = totalAmount (+ commission per broker rules).

### DO_NOT_LOAD (оранж + Проверка)

Не грузить:

- «Перевод активов», «Перевод денег», «Перевод в …»
- «корректировк…» (balance adj)

Контрагент на DNL — из Snowball, если есть.  
Сравнивать pivots с SB **после** фильтра DNL.

### Колонка «Начисляется на другой счет»

- `Да` если API `quantity > profit` (UI «на другой счёт» / dotted). **Не** доверять CSV `DoNotAdjustCash`/`FeeTax` вслепую.
- На invest: **gross** Купоны/Дивиденды + отдельный НДФЛ — **входит в invest totals** (не exclude DNA).
- В xlsx **не** писать auto-Перевод DNA на bank / invest OUT. DNA bank step is **after** load only.

### Prepare checklist

1. Snowball ask: «выгрузи файл по всем счетам за период `{ДатаНачала}` `{ДатаКонца}`».
2. Merchants 0 missing (`--forbid-new-payees` если нужно).
3. Comments: 0 synth «Выплата на 1 цб»; tags then Note.
4. Amort → Погашение; Начисления = SB (incl. DNA gross).
5. DNL marked; DNA column filled; Dzen account per row from account-map.
6. Report: period, accounts, path + type table; **wait «Загружай»**.

---

## 3. Load

1. Refresh tags map from Dzen.
2. Skip all `DO_NOT_LOAD` / amt &lt; 0.01.
3. Exact merchant match only — else block.
4. Upsert **all** invest loadable rows (incl. DNA gross Купоны/Дивиденды + НДФЛ). Fingerprint `(date, amount, kind, merchantId, categoryId)`.
5. **DNA bank step — only AFTER invest upsert finishes:**
   - Invest accruals **stay** Купоны/Дивиденды (+НДФЛ). **Never** mutate invest ops into Перевод OUT.
   - On `{BANK_ACCOUNT}` only: match Доход by date+net; keep as bank Купоны/Дивиденды (or restore if previously dual-leg xfer). Preserve comment/tags/merchant.
   - **Forbidden:** dual-leg Перевод `invest→{BANK_ACCOUNT}` for DNA (creates invest OUT).
   - No match / ambiguous → **miss**, не invent.

---

## 4. Reconcile

Формат: [snowball-dzen-report-format.md](snowball-dzen-report-format.md).

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа/покупка), Комиссия, Дивиденды, Купоны, Погашение, НДФЛ, Перевод | … | … | … |

- Δ = Dzen − Snowball (loadable SoT; DNL вне SoT для load).
- **Invest Купоны/Дивиденды/НДФЛ include DNA gross** — do not strip DNA from invest totals.
- Перевод UI «ПЕРЕВОДЫ +X» = **net** (IN−OUT), не gross column.
- Invest Перевод SoT = **cash** top-ups/withdrawals only — **not** DNA nets. DNA must not appear as invest OUT.
- Gaps: Дата \| Тикер \| Тип \| Сумма \| Сторона (SB-only DNL / Dzen-only / DNA miss).
- Asset-level table по ISIN/ticker.

Типичные SB-only: DNL ASSET_XFER / CASH_XFER / BALANCE_ADJ.  
Типичные Dzen-only: pre-existing wrong merchant, чужие Cash_Out IN.  
Если на invest висят DNA Перевод OUTs — **revert** (bank → Купоны/Дивиденды); report as policy violation fixed.

---

## 5. Prompts (copy-paste)

| Prompt | File |
|---|---|
| Export / fill xlsx | [prompts/snowball-dzen-xlsx-export.md](prompts/snowball-dzen-xlsx-export.md) |
| Load to Dzen | [prompts/snowball-dzen-xlsx-load.md](prompts/snowball-dzen-xlsx-load.md) |
| Reconcile report | [prompts/snowball-dzen-xlsx-reconcile.md](prompts/snowball-dzen-xlsx-reconcile.md) |

Placeholders: `{ДатаНачала}` `{ДатаКонца}` `{XLSX_PATH}` `{CSV_PATH}` `{BANK_ACCOUNT}` `{TAGS_MAP}` `{DZEN_ACCOUNT}` `{PORTFOLIO}` `{PORTFOLIO_ID}`.
