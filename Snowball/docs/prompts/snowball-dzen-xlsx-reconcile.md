# Prompt: Snowball ↔ Dzen reconcile report

Скопируй для сверки после export/load. Формат: `docs/snowball-dzen-report-format.md`. Правила: `docs/snowball-dzen-xlsx-rules.md`.

---

```
Reconcile Snowball `{PORTFOLIO}` ↔ Dzen `{DZEN_ACCOUNT}`.
SoT xlsx: `{XLSX_PATH}`. Bank: `{BANK_ACCOUNT}`.

Snowball = source of truth. Use LIVE Dzen (MCP), not stale cache.

Report (Project store docs/):
1. Header: portfolio, Dzen account, xlsx path, loadable vs DNL counts, merchants created, DNA bank-side status/misses.
2. Type table exactly:

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | | | |
| Актив (покупка) | | | |
| Комиссия | | | |
| Дивиденды | | | |
| Купоны | | | |
| Погашение | | | |
| НДФЛ | | | |
| Перевод | | | |
| **Σ** | | | |

Δ = Dzen − Snowball. Snowball column = loadable xlsx (exclude DO_NOT_LOAD), unless comparing UI full SB (then explain DNL).
**Invest Купоны/Дивиденды/НДФЛ must include DNA gross** — do not exclude DNA from invest totals.
Перевод SoT = cash only — DNA must **not** appear as invest Перевод OUT.

3. Asset-level: per ticker/ISIN qty + buy/sell/div/coupon/fee/ndfl/redeem as Snow/Dzen/Δ.
4. Gaps — every nonzero with rows:
   | Дата | Тикер | Тип | Сумма | Сторона |
   Include DNL ASSET_XFER/CASH_XFER, Dzen-only, DNA misses, wrong merchant duplicates.
5. Transfers: clarify net vs gross. Dzen «ПЕРЕВОДЫ +X» = IN−OUT. Bridge cash only (SB IN − native OUT + Dzen-only INs). DNA nets are **not** invest OUTs.
6. DNA check:
   - Invest accruals still Купоны/Дивиденды (+НДФЛ); invest DNA Перевод OUT count = **0** (revert if found).
   - Bank `{BANK_ACCOUNT}`: matching incomes are Купоны/Дивиденды (not dual-leg xfer hitting invest); list misses.

Answer first with yes/no on loadable type Δ0 where asked; then tables. No invent; no delete unless Margo asks.
```
