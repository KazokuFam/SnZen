# Snowball → Dzen: правила XLSX (export / load / reconcile)

**Snowball = source of truth.** Dzen проверяется по нему.  
Жди «Загружай» перед load. Prepare-only до явной команды.

Копии: Project store `docs/` · Repo `Snowball/docs/` · NAS `/Volumes/nas_amilena2/Активы/Дзен/`.

См. также: [account-map](snowball-dzen-account-map.md) · [теги](snowball-dzen-counterparty-tags.md) · [формат отчёта](snowball-dzen-report-format.md) · [prompts/](prompts/).

---

## 1. Общие

| Правило | Деталь |
|---|---|
| SoT | Snowball UI / API (+ synth CSV). Не выдумывать суммы/комменты/переводы |
| Merchants | **Никогда не создавать** на load. Stocks — ticker в имени; bonds — **ISIN** в coupon-format (`RU000… ISSUER купон…`). Нет мерчанта → стоп, сказать Margo |
| GLRX-like | Один ticker: акции → stock merchant; облигации → ISIN coupon merchant |
| Account map | После каждого xlsx — строка в `snowball-dzen-account-map.md` |
| Tags map | Перед load — refresh `snowball-dzen-counterparty-tags.md` из live Dzen |
| Pipeline | `Snowball/src/cifra_to_dzen.py` + NAS template → xlsx |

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
- На invest: **gross** Купоны/Дивиденды + отдельный НДФЛ.
- В xlsx **не** писать auto-Перевод DNA на bank, если нет явного `--dividend-external` / match.

### Prepare checklist

1. Merchants 0 missing (`--forbid-new-payees` если нужно).
2. Comments: 0 synth «Выплата на 1 цб»; tags then Note.
3. Amort → Погашение; Начисления = SB.
4. DNL marked; DNA column filled.
5. Report path + type table; **wait «Загружай»**.

---

## 3. Load

1. Refresh tags map from Dzen.
2. Skip all `DO_NOT_LOAD` / amt &lt; 0.01.
3. Exact merchant match only — else block.
4. Upsert; fingerprint `(date, amount, kind, merchantId, categoryId)` — не плодить дубли при смене merchant (следить за pre-existing wrong merchant).
5. **DNA bank convert** (после load, отдельно):
   - Invest accruals **остаются** Купоны/Дивиденды (+НДФЛ) — **никогда** не превращать invest-доход в Перевод.
   - На **банковском** счёте (`{BANK_ACCOUNT}`): matching Доход (date+net) → mutate in place в Перевод `invest→bank`.
   - Сохранить comment/tags/merchant.
   - Нет match / ambiguous → **miss**, не invent.

---

## 4. Reconcile

Формат: [snowball-dzen-report-format.md](snowball-dzen-report-format.md).

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа/покупка), Комиссия, Дивиденды, Купоны, Погашение, НДФЛ, Перевод | … | … | … |

- Δ = Dzen − Snowball (loadable SoT; DNL вне SoT для load).
- Перевод UI «ПЕРЕВОДЫ +X» = **net** (IN−OUT), не gross column.
- DNA outs (после bank convert) входят в invest OUT; сравнивать с SB Перевод + DNA nets.
- Gaps: Дата \| Тикер \| Тип \| Сумма \| Сторона (SB-only DNL / Dzen-only / miss).
- Asset-level table по ISIN/ticker.

Типичные SB-only: DNL ASSET_XFER / CASH_XFER / BALANCE_ADJ.  
Типичные Dzen-only: pre-existing wrong merchant, чужие Cash_Out IN.

---

## 5. Prompts (copy-paste)

| Prompt | File |
|---|---|
| Export / fill xlsx | [prompts/snowball-dzen-xlsx-export.md](prompts/snowball-dzen-xlsx-export.md) |
| Load to Dzen | [prompts/snowball-dzen-xlsx-load.md](prompts/snowball-dzen-xlsx-load.md) |
| Reconcile report | [prompts/snowball-dzen-xlsx-reconcile.md](prompts/snowball-dzen-xlsx-reconcile.md) |

Placeholders: `{PORTFOLIO}` `{PORTFOLIO_ID}` `{DZEN_ACCOUNT}` `{XLSX_PATH}` `{BANK_ACCOUNT}` `{CSV_PATH}` `{TAGS_MAP}`.
