# Prompt: Snowball ↔ Dzen reconcile (period file)

Скопируй для сверки после load. Формат: `docs/snowball-dzen-report-format.md`. Правила: `docs/snowball-dzen-xlsx-rules.md`.

SoT = period export from «выгрузи файл по всем счетам за период {ДатаНачала} {ДатаКонца}».

---

```
Reconcile period `{ДатаНачала}` … `{ДатаКонца}` after load of `{XLSX_PATH}`.
Snowball ask was: «выгрузи файл по всем счетам за период {ДатаНачала} {ДатаКонца}».
Accounts: all portfolios in that file ↔ Dzen via `docs/snowball-dzen-account-map.md`.
Bank: `{BANK_ACCOUNT}` (or per-account from map).

Snowball = source of truth. Use LIVE Dzen (MCP), not stale cache.

Report (Project store docs/):
1. Header: period, accounts covered, xlsx path, loadable vs DNL counts, merchants created, DNA bank-side status/misses.
2. Type table (per Dzen account, or combined with account column) exactly:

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

Δ = Dzen − Snowball. Snowball column = loadable xlsx for the period (exclude DO_NOT_LOAD).
**Invest Купоны/Дивиденды/НДФЛ must include DNA gross** — do not exclude DNA from invest totals.

3. Asset-level: per ticker/ISIN qty + buy/sell/div/coupon/fee/ndfl/redeem as Snow/Dzen/Δ (scoped to period).
4. Gaps — every nonzero with rows:
   | Дата | Тикер | Тип | Сумма | Сторона | Счёт |
   Include DNL ASSET_XFER/CASH_XFER, Dzen-only, DNA misses, wrong merchant duplicates.
5. Transfers: clarify net vs gross. Dzen «ПЕРЕВОДЫ +X» = IN−OUT. Period-scoped.
6. DNA check: invest accruals still Купоны/Дивиденды (+НДФЛ); bank-side status per rules; list misses.

Answer first with yes/no on loadable type Δ0 where asked; then tables. No invent; no delete unless Margo asks.
```
