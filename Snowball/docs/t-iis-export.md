# Export prepare: `Т_ИИС` → Dzen `И_Т_ИИС`

Generated: **2026-12-10 23:59 Europe/Moscow** (comments: tags + Snowball Note only; no invented «Выплата на 1 цб»)

**Snowball UI = source of truth. Prepare-only — do NOT load until Margo says «Загружай».**

**Blocked for load:** **36** missing Dzen merchants (yellow). Create them in Dzen, then re-run export / load.

| | |
|---|---|
| Tracker | SNO-20 «Выгрузка Т_ИИС» |
| Snowball portfolio | `Т_ИИС` |
| portfolioId | `019b4d04-4a96-7981-84f5-4e9ab6fcfeaf` |
| Dzen account | `И_Т_ИИС` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-iis.xlsx` |
| Ops rows | **1044** (**1044** loadable + **0** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **36** (yellow; not in live Dzen) |
| Merchants created | **0** |
| Col «Начисляется на другой счет» | **13** × `Да` (`qty>profit` proxy) |
| External auto-transfer tickers | **none** (no invented bank Перевод rows) |
| Ready for load | **no** — wait merchants + «Загружай» |

## Missing merchants (create in Dzen)

Exact proposed names (ticker/ISIN first). Bonds → bare ISIN; custom CNY bonds → `SIBN6P3` / `SIBN6P4` (like `SIBN6P2`); stock → `JETL`.

| Ticker | Snowball name | Create as |
|---|---|---|
| `RU000A106UB7` | Кириллица БО-03 | `RU000A106UB7` |
| `RU000A108405` | ХРОМОС Инжиниринг БО-01 | `RU000A108405` |
| `RU000A109KX6` | ВИС ФИНАНС БО-П06 | `RU000A109KX6` |
| `RU000A10B3Q2` | Биннофарм Групп 001Р-05 | `RU000A10B3Q2` |
| `RU000A10B3S8` | Аэрофьюэлз-002Р-04 | `RU000A10B3S8` |
| `RU000A10B4J5` | Полипласт АО П02-БО-03 | `RU000A10B4J5` |
| `RU000A10B933` | Селигдар 001Р-03 | `RU000A10B933` |
| `RU000A10B9Q9` | ГЛОРАКС 001Р-04 | `RU000A10B9Q9` |
| `RU000A10BFG2` | Атомэнергопром АО 001Р-05 | `RU000A10BFG2` |
| `RU000A10BPF3` | ТГК-14 001Р-07 | `RU000A10BPF3` |
| `RU000A10BQV8` | Инвест КЦ 001P-01 | `RU000A10BQV8` |
| `RU000A10BS76` | ВУШ БО 001P-04 | `RU000A10BS76` |
| `RU000A10BU07` | Полипласт АО П02-БО-06 | `RU000A10BU07` |
| `RU000A10BW96` | ГК Самолет БО-П18 | `RU000A10BW96` |
| `RU000A10CH11` | Полипласт АО П02-БО-09 | `RU000A10CH11` |
| `RU000A10CZA1` | ГК Самолет БО-П20 | `RU000A10CZA1` |
| `RU000A10DHX9` | ИНАРКТИКА 002Р-04 | `RU000A10DHX9` |
| `RU000A10DYG9` | Атомэнергопром АО 001Р-10 | `RU000A10DYG9` |
| `RU000A10DZU7` | А101 БО-001Р-02 | `RU000A10DZU7` |
| `RU000A10ER66` | ФосАгро БО-02-06 | `RU000A10ER66` |
| `RU000A10EST2` | Эталон-Финанс 002Р-05 | `RU000A10EST2` |
| `RU000A10EYX2` | МегаФон БО-002Р-11 | `RU000A10EYX2` |
| `RU000A10F7R7` | Сбербанк 001Р-SBER56 | `RU000A10F7R7` |
| `RU000A10FG84` | АЛИУМ01Р1 | `RU000A10FG84` |
| `RU000A10FGU2` | ВУШ БО 001P-07 | `RU000A10FGU2` |
| `RU000A10FGX6` | АО Авто Финанс Банк БО-001Р-19 | `RU000A10FGX6` |
| `RU000A10FMQ8` | ГЛОРАКС 002Р-01 | `RU000A10FMQ8` |
| `RU000A10FWR5` | ИА ТБ-9 класс А | `RU000A10FWR5` |
| `RU000A10FZ16` | ДелоПортс ООО БО 001P-05 | `RU000A10FZ16` |
| `RU000A10FZF3` | СФО ТБ-11 класс А1 | `RU000A10FZF3` |
| `RU000A10G270` | Первое кол.бюро НАО 001Р-12 | `RU000A10G270` |
| `RU000A10GN92` | А7 001Р-01 | `RU000A10GN92` |
| `RU000A10GR15` | ВЭБ.РФ ПБО-002Р-62 | `RU000A10GR15` |
| `SIBN6P3` | Газпром Нефть 006Р-03 | `SIBN6P3` (or coupon-format like `SIBN6P2 …`) |
| `SIBN6P4` | Газпром Нефть 006Р-04 | `SIBN6P4` |
| `JETL` | Джетленд Холдинг | `JETL` |

Also listed in: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-iis.missing-counterparties.txt`

## Mapped to existing live merchants

| Instrument | Контрагент |
|---|---|
| `SU26245RMFS9` | `ОФЗ 26245 купон 59,84 до 26.09.2035 2 в год` |
| `SU26252RMFS5` | `ОФЗ 26252 купон 62,33 до 12.10.2033 2 в год` |
| `SU26253RMFS3` | `ОФЗ 26253 купон 64,82 до 06.10.2038 2 в год` |
| `SU26254RMFS1` | `ОФЗ 26254 купон 64,82 до 03.10.2040 2 в год` |
| `RU000A109098` | `RU000A109098 Позитив купон КС+1,7 до 04.07.2027 12 в год` |
| `RU000A1094F2` | `RU000A1094F2` |
| `RU000A10CJ92` | `RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год` |
| `RU000A10EA08` | `RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год` |

`SIBN6P3` / `SIBN6P4` forced as **bonds** (`FORCE_BOND_TICKERS`) → Купоны, not Дивиденды.

## Comments / categories

- Comment = Dzen tags + Snowball Note as-is; empty Note → tags only. **0** synth «Выплата на 1 цб».
- Амортизация / duals → Погашение where applicable; `redeem_rows=19`.
- DO_NOT_LOAD: **0** (no transfer/adj notes in API/CSV for this portfolio).

## «Начисляется на другой счет» (13)

API `quantity` (gross) > `profit` (net). Gross stays on invest as Дивиденды + НДФЛ crumbs; **no** bank Перевод rows in xlsx.

| Date | Ticker | Gross | Net | Tax |
|---|---|---:|---:|---:|
| 2026-10-07 | OZPH | 34.30 | 30.30 | 4.00 |
| 2026-08-04 | VTBR | 1 116.65 | 974.65 | 142.00 |
| 2026-07-23 | MOEX | 978.50 | 851.50 | 127.00 |
| 2026-07-13 | OZPH | 18.90 | 15.90 | 3.00 |
| 2026-06-08 | OZPH | 18.90 | 15.90 | 3.00 |
| 2026-01-15 | OZPH | 18.90 | 16.90 | 2.00 |
| 2025-10-09 | OZPH | 16.54 | 14.54 | 2.00 |
| 2025-07-25 | VTBR | 2 941.70 | 2 588.70 | 353.00 |
| 2025-07-25 | MOEX | 1 305.50 | 1 136.50 | 169.00 |
| 2025-07-08 | OZPH | 19.60 | 16.60 | 3.00 |
| 2025-06-09 | OZPH | 18.20 | 16.20 | 2.00 |
| 2025-01-13 | OZPH | 12.60 | 10.60 | 2.00 |
| 2024-06-28 | MOEX | 867.50 | 754.50 | 113.00 |
| **Σ** | | **7 347.79** | **6 422.79** | **925.00** |

НДФЛ xlsx **925.00** = DNA tax sum (= SB `dividendTaxPaid`).

## Summary by type (xlsx loadable; Dzen=0 pre-load)

| Тип | Snowball (xlsx loadable) | Dzen | Δ |
|---|---:|---:|---:|
| Актив (продажа) | 1 973 643.94 | 0 | −1 973 643.94 |
| Актив (покупка) | 11 730 546.84 | 0 | −11 730 546.84 |
| Комиссия | 5 275.05 | 0 | −5 275.05 |
| Дивиденды | 7 929.18 | 0 | −7 929.18 |
| Купоны | 2 180 602.33 | 0 | −2 180 602.33 |
| Погашение | 315 707.61 | 0 | −315 707.61 |
| НДФЛ | 925.00 | 0 | −925.00 |
| Перевод | 7 267 587.11 | 0 | −7 267 587.11 |
| **Σ** | **23 482 217.06** | **0** | **−23 482 217.06** |

Начисления (Купоны+Дивиденды) = **2 188 531.51** (= API Dividend total).

## Ready checklist

- [x] Pipeline `cifra_to_dzen.py` + NAS template
- [x] Comments: tags then Note; 0 synth «Выплата на 1 цб»
- [x] SIBN6P3/P4 → Купоны; DNA col 13 Да; НДФЛ 925
- [ ] Merchants 0 missing — **36** still needed in Dzen
- [ ] Load — wait Margo merchants + «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-iis.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_ИИС_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-iis`
