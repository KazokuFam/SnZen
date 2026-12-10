# Export prepare: `Т_ИИС` → Dzen `И_Т_ИИС`

Generated: **2026-12-10 23:59 Europe/Moscow** (comments: tags + Snowball Note only; no invented «Выплата на 1 цб»)

**Snowball UI = source of truth. Prepare-only — do NOT load until Margo says «Загружай».**

**Merchants (2026-12-11 00:53 Europe/Moscow recheck):** all **36** previously missing now exist in live Dzen (exact/coupon-format names). Tags map refreshed (**137** counterparties / **2909** tagged rows). Re-export with updated `COUNTERPARTY_MAP` before load if yellow cells remain in the current xlsx.

| | |
|---|---|
| Tracker | SNO-20 «Выгрузка Т_ИИС» |
| Snowball portfolio | `Т_ИИС` |
| portfolioId | `019b4d04-4a96-7981-84f5-4e9ab6fcfeaf` |
| Dzen account | `И_Т_ИИС` |
| External cash | `Tinkoff` |
| Path | `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-iis.xlsx` |
| Ops rows | **1044** (**1044** loadable + **0** `DO_NOT_LOAD`) |
| Missing payees / new merchants | **0** still missing (was 36; all found live 2026-12-11) |
| Merchants created | **0** (by this agent) |
| Col «Начисляется на другой счет» | **13** × `Да` (`qty>profit` proxy) |
| External auto-transfer tickers | **none** (no invented bank Перевод rows) |
| Ready for load | **wait «Загружай»** (re-export recommended so xlsx uses exact live merchant names) |

## Formerly missing merchants — now live (exact Dzen names)

Rechecked via `search_merchants` **2026-12-11 00:53 Europe/Moscow** — **36/36 found**, **0** still missing.

| Ticker | Live Контрагент |
|---|---|
| `JETL` | `JETL` |
| `RU000A106UB7` | `RU000A106UB7` |
| `RU000A108405` | `RU000A108405 Хромос` |
| `RU000A109KX6` | `RU000A109KX6 ВИС КС+3,25 до 22.09.2027 4 в год` |
| `RU000A10B3Q2` | `RU000A10B3Q2 Биннофарм купон 15,62 до 05.03.2028 12 в год` |
| `RU000A10B3S8` | `RU000A10B3S8 Аэрофьюэлз купон 61,71 до 19.03.2027 4 в год` |
| `RU000A10B4J5` | `RU000A10B4J5 Полипласт купон 1,13$ до 11.03.2027 12 в год` |
| `RU000A10B933` | `RU000A10B933 SELG купон 19,11 до 25.09.2027 12 в год` |
| `RU000A10B9Q9` | `RU000A10B9Q9 GLRX купон 20,96 до 24.03.2028 12 в год` |
| `RU000A10BFG2` | `RU000A10BFG2 Атомэнергопром купон 43,13 до 11.04.2030 4 в год` |
| `RU000A10BPF3` | `RU000A10BPF3 ТГК купон 53,6 до 23.05.2030 4 в год` |
| `RU000A10BQV8` | `RU000A10BQV8 ИнвестКЦ купон 0,99$ до 19.06.2028 12 в год` |
| `RU000A10BS76` | `RU000A10BS76 WUSH купон 16,64 до 26.05.2028 12 в год` |
| `RU000A10BU07` | `RU000A10BU07 Полипласт купон 1,06$ до 07.12.2027 12 в год` |
| `RU000A10BW96` | `RU000A10BW96 SMLT купон 19,73 до 06.06.2029 12 в год` |
| `RU000A10CH11` | `RU000A10CH11 Полипласт купон 0,92$ до 07.02.2028 12 в год` |
| `RU000A10CZA1` | `RU000A10CZA1 SMLT` |
| `RU000A10DHX9` | `RU000A10DHX9 AQUA купон 12,95 до 03.11.2028 12 в год` |
| `RU000A10DYG9` | `RU000A10DYG9 Атомэнергопром купон 37,77 до 18.06.2031 4 в год` |
| `RU000A10DZU7` | `RU000A10DZU7 А101 купон 13,97 до 16.12.2027 12 в год` |
| `RU000A10ER66` | `RU000A10ER66 PHOR купон 11,3 до 16.04.2029 12 в год` |
| `RU000A10EST2` | `RU000A10EST2 ЭталонФинанс купон 16,44 до 25.03.2029 12 в год` |
| `RU000A10EYX2` | `RU000A10EYX2 Мегафон купон КС+1,25 до 11.02.2029 12 в год` |
| `RU000A10F7R7` | `RU000A10F7R7 Сбербанк купон 11,01 до 16.06.2029 12 в год` |
| `RU000A10FG84` | `RU000A10FG84 Алиум купон 14,38 до 07.06.2028 12 в год` |
| `RU000A10FGU2` | `RU000A10FGU2 WUSH купон 18,49 до 05.10.2029 12 в год` |
| `RU000A10FGX6` | `RU000A10FGX6 АвтоФинансБанк купон 11,67 до 07.06.2029 12 в год` |
| `RU000A10FMQ8` | `RU000A10FMQ8 GLRX купон 16,03 до 21.12.2029 12 в год` |
| `RU000A10FWR5` | `RU000A10FWR5 ИП ТБ купон 12,45 до 25.02.2059 12 в год` |
| `RU000A10FZ16` | `RU000A10FZ16 ДелоПортс купон 14,01 до 12.08.2029 12 в год` |
| `RU000A10FZF3` | `RU000A10FZF3 СФО ТБ купон 13,36 до 27.03.2035 12 в год` |
| `RU000A10G270` | `RU000A10G270 ПКБ купон 14,38 до 29.10.2029 12 в год` |
| `RU000A10GN92` | `RU000A10GN92 А7 купон 14,38 до 16.11.2028 12 в год` |
| `RU000A10GR15` | `RU000A10GR15 ВЭБ.РФ купон  до 04.06.2030 4 в год` |
| `SIBN6P3` | `SIBN6P3 SIBN купон 0,6$ до 19.08.2027 12 в год` |
| `SIBN6P4` | `SIBN6P4 SIBN купон 5,96¥ до 19.02.2027 12 в год` |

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
- [x] Merchants 0 still missing (36/36 live as of 2026-12-11 00:53)
- [x] Tags map refreshed (137 cp / 2909 tagged)
- [ ] Re-export xlsx with exact live merchant names (recommended before load)
- [ ] Load — wait «Загружай»

## Sources

- Xlsx: `/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-10-t-iis.xlsx`
- Synth CSV: `/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_Т_ИИС_2026-12-10.csv`
- API cache: `/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools-t-iis`
