# Load + reconcile: `Сбер_421HHZ3 (Акции)` ↔ `И_Сбер_421HHZ3`

Generated: **2026-12-10 00:33 Europe/Moscow**

**Snowball = source of truth.**

| | |
|---|---|
| Snowball portfolio | `Сбер_421HHZ3 (Акции)` (`3314fe8e-07c0-432f-9505-dae7d3e3b311`) |
| Dzen account | `И_Сбер_421HHZ3` |
| Snowball SoT | `dzenanalytics-import-2026-12-10-sber-421hhz3.xlsx` (**67** ops) |
| Dzen | Zenmoney MCP live (**67** ops) |
| Snowball cash | **4 576.79** |
| Tags refreshed before load | yes |
| Merchants created | **0** |
| Posted this load | **47** created |
| Skipped | **20** already in Dzen |
| Deleted (post-load) | **5** Dzen-only T−1 buys + **2** tied/day-shifted fees |
| Errors / blockers | **0** |

## Summary by type

| Тип | Snowball | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 4 568.70 | 4 568.70 | 0.00 |
| Актив (покупка) | 55 301.58 | 55 301.58 | 0.00 |
| Комиссия | 23.43 | 23.43 | 0.00 |
| Дивиденды | 2 820.52 | 2 820.52 | 0.00 |
| Купоны | 0.00 | 0.00 | 0.00 |
| Погашение | 0.00 | 0.00 | 0.00 |
| НДФЛ | 419.00 | 419.00 | 0.00 |
| Перевод | 34 665.00 | 34 665.00 | 0.00 |
| **Σ** | **97 798.23** | **97 798.23** | **0.00** |

## Material gaps (Dzen − Snowball)

None — type totals match within 0.01.

### Deleted (Dzen-only T−1 buys)

| id | date | amount | comment |
|---|---|---:|---|
| `82cfd411-8d51-4700-8037-1e9a88fc8f48` | 2025-02-17 | 954.00 | |
| `389cc743-56dd-4a91-af0f-8100f325d30e` | 2025-02-26 | 631.40 | |
| `c39e7ac8-b147-484f-a2d3-8b18ce268feb` | 2025-04-14 | 2 949.00 | |
| `fe45fe89-ce88-4c76-9449-871b42acc717` | 2025-05-05 | 295.00 | |
| `305814fa-a051-4086-ba4b-0299bc047853` | 2025-05-26 | 2 950.00 | |

### Deleted (tied / day-shifted fees)

| id | date | amount | note |
|---|---|---:|---|
| `61c11113-490e-40ea-a25f-4fe5817e5c33` | 2025-02-27 | 0.38 | tied to deleted 2025-02-26 2-share buy |
| `b905c9f9-80c5-40b5-ae22-8f356296f36d` | 2025-07-25 | 2.30 | T+1 vs Snowball 2025-07-24 fee 2.30 |

## Asset-level table

Per ticker/ISIN: Snowball SoT vs Dzen. Qty from Snowball holdings. SBER/SBERP split from comment `#` tags.

| Asset | qty | buy S/D/Δ | sell S/D/Δ | div S/D/Δ | coupon S/D/Δ | fee S/D/Δ | ndfl S/D/Δ | redeem S/D/Δ |
|---|---:|---|---|---|---|---|---|---|
| GLRX | 0 | 9 658.00/9 658.00/0.00 | 4 568.70/4 568.70/0.00 | — | — | 8.13/8.13/0.00 | — | — |
| SBER | 23 | 6 358.70/6 358.70/0.00 | — | 378.88/378.88/0.00 | — | 3.82/3.82/0.00 | 56.00/56.00/0.00 | — |
| SBERP | 127 | 37 575.34/37 575.34/0.00 | — | 2 441.64/2 441.64/0.00 | — | 11.48/11.48/0.00 | 363.00/363.00/0.00 | — |
| SBLB | 60 | 725.54/725.54/0.00 | — | — | — | — | — | — |
| SBRB | 55 | 984.00/984.00/0.00 | — | — | — | — | — | — |

## Load detail

| Kind / category | Posted | Skipped (already in Dzen) |
|---|---:|---:|
| expense / Инвестиции / Актив | 25 | 1 |
| income / Инвестиции / Дивиденды | 2 | 2 |
| expense / Инвестиции / Комиссия | 14 | 4 |
| expense / Госуслуги / НДФЛ | 4 | 0 |
| income / Инвестиции / Актив | 1 | 0 |
| xfer / Перевод | 1 | 13 |
| **Σ** | **47** | **20** |

Merchants used (existing only): `Сбербанк SBER SBERP`, `GLRX Глоракс`, `SBRB`, `SBLB`. Comments prefixed with `#Assets …` tags. Merchants created: **0**.

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-sber-421hhz3.xlsx`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-sber-421hhz3`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Сбер_421HHZ3_(Акции)_2026-12-10.csv`
