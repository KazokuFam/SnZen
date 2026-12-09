# Snowball ↔ Dzen: контрагент → теги

Durable mapping of Dzen investment counterparties to comment hashtags.

**Update when posting/importing Инвестиции ops** (or when a new instrument gets a stable tag line).

Source snapshot: Zenmoney MCP `list_transactions` for category **Инвестиции** + all subcats, 2018-01-01…2026-12-31 — **700** txs, **545** with leading `#tags` in comment (2026-12-09 21:13 Europe/Moscow).

## Rules

1. **Tags always at the beginning of the line** (start of the Dzen comment), before any free-text note.
2. Canonical order:
   1. `#Assets`
   2. class: `#Bonds` | `#Stocks` | `#ETF` | `#Token`
   3. issuer camelCase (e.g. `#ГазпромКапитал`, `#Сбербанк`, `#ОФЗ`)
   4. instrument: ISIN (`#RU000A106AT1`, `#SU26238RMFS4`) or ticker (`#SBER`, `#VTBR`, `#GOLD`)
3. Document rows as: `#tags…` then counterparty name (tags first).
4. Example (posted IIS Gazprom ops):

   `#Assets #Bonds #ГазпромКапитал #RU000A106AT1`  `RU000A106AT1 Газпром капитал купон 24,93 до 23.05.2028 4 в год`

5. Special non-security categories may use a single tag (`#Полбина`, `#Богословка`).
6. If an instrument is missing below, derive tags from the pattern above; then add a row.

## Table

| Tags (line prefix) | Instrument | Контрагент (Dzen) | txs |
|---|---|---|---:|
| `#Assets #Bonds #ОФЗ #26229` | `26229` | ОФЗ 26229 | 5 |
| `#Assets #Bonds #SIBN #RU000A1017J5` | `RU000A1017J5` | RU000A1017J5 SIBN купон 17,83 до 07.12.2029 4 в год | 10 |
| `#Assets #Bonds #ВИС #RU000A102952` | `RU000A102952` | RU000A102952 ВИС купон 24,93 до 12.10.2027 4 в год | 2 |
| `#Assets #Bonds #GLRX #RU000A1053W3` | `RU000A1053W3` | RU000A1053W3 | 12 |
| `#Assets #Bonds #ВИС #RU000A1060Y4` | `RU000A1060Y4` | RU000A1060Y4 ВИС купон 32,16 до 31.03.2026 | 5 |
| `#Assets #Bonds #ГазпромКапитал #RU000A106AT1` | `RU000A106AT1` | RU000A106AT1 Газпром капитал купон 24,93 до 23.05.2028 4 в год | 3 |
| `#Assets #Bonds #ВИС #RU000A106EZ0` | `RU000A106EZ0` | RU000A106EZ0 ВИС купон 34,28 до 25.08.2026 4 р год | 2 |
| `#Assets #Bonds #WUSH #RU000A106HB4` | `RU000A106HB4` | RU000A106HB4 WUSH купон 29,42 до 02.07.2026 4 в год | 2 |
| `#Assets #Bonds #ВИС #RU000A107D33` | `RU000A107D33` | RU000A107D33 ВИС купон 47,37 до 09.12.2027 4 в год | 1 |
| `#Assets #Bonds #AQUA #RU000A107W48` | `RU000A107W48` | RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год | 3 |
| `#Assets #Bonds #СплитФинанс #RU000A10AAQ4` | `RU000A10AAQ4` | RU000A10AAQ4 СплитФинанс купон 10,29 до 27.12.2028 12 в год | 1 |
| `#Assets #Bonds #ОйлРесурс #RU000A10AHU1` | `RU000A10AHU1` | RU000A10AHU1 ОйлРесурс купон 27,12 до 02.12.2029 12 в год | 3 |
| `#Assets #Bonds #GLRX #RU000A10ATR2` | `RU000A10ATR2` | RU000A10ATR2 GLRX купон 23,01 до 27.01.2027 12 в год | 9 |
| `#Assets #Bonds #РВИЖН #RU000A10B7W1` | `RU000A10B7W1` | RU000A10B7W1 Р-ВИЖН купон 20,14 до 18.03.2028 12 в год | 8 |
| `#Assets #Bonds #AKRN #RU000A10BGH8` | `RU000A10BGH8` | RU000A10BGH8 AKRN купон 6,53$ до 10.11.2027 12 в год | 19 |
| `#Assets #Bonds #ALRS #RU000A10BJ02` | `RU000A10BJ02` | RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026 | 12 |
| `#Assets #Bonds #ГазпромНефть #RU000A10BK17` | `RU000A10BK17` | RU000A10BK17 SIBN купон 1,64 до 11.04.2030 12 в год | 6 |
| `#Assets #Bonds #Полипласт #RU000A10BPN7` | `RU000A10BPN7` | RU000A10BPN7 Полипласт купон 20,96 до 19.05.2027 12 в год | 20 |
| `#Assets #Bonds #ГазпромКапитал #RU000A10BPP2` | `RU000A10BPP2` | RU000A10BPP2 ГазпромКапитал  купон 5,96$ до 08.05.2029 12 в год | 19 |
| `#Assets #Bonds #СэтлГрупп #RU000A10C2L4` | `RU000A10C2L4` | RU000A10C2L4 Сэтл купон 16,03 до 05.02.2027 12 в год | 9 |
| `#Assets #Bonds #СплитФинанс #RU000A10C3F4` | `RU000A10C3F4` | RU000A10C3F4 СплитФинанс купон 14,01 до 29.09.2029 12 в год | 7 |
| `#Assets #Bonds #СИБУР #RU000A10C8T4` | `RU000A10C8T4` | RU000A10C8T4 Сибур купон 11,47 до 11.02.2029 12 в год | 8 |
| `#Assets #Bonds #СФО #RU000A10CFK2` | `RU000A10CFK2` | RU000A10CFK2 СФО ТБ купон 13,59 до 23.08.2027 12 в год | 5 |
| `#Assets #Bonds #LSRG #RU000A10CKY3` | `RU000A10CKY3` | RU000A10CKY3 LSRG купон 13,15 до 11.08.2028 12 в год | 8 |
| `#Assets #Bonds #УральскаяСталь #RU000A10CLX3` | `RU000A10CLX3` | RU000A10CLX3 УральскаяСталь купон 15,21 до 15.02.2028 12 в год | 8 |
| `#Assets #Bonds #НовыеТехнологии #RU000A10CMQ5` | `RU000A10CMQ5` | RU000A10CMQ5 НовТехнологии купон 13,97 до 24.08.2027 12 в год | 9 |
| `#Assets #Bonds #СИБУР #RU000A10CMR3` | `RU000A10CMR3` | RU000A10CMR3 Сибур купон 0,55$ до 08.08.2030 12 в год | 9 |
| `#Assets #Bonds #ГТЛК #RU000A10CR50` | `RU000A10CR50` | RU000A10CR50 ГТЛК купон КС+2,5% до 30.08.2028 12 в год | 23 |
| `#Assets #Bonds #УральскаяСталь #RU000A10D2Y6` | `RU000A10D2Y6` | RU000A10D2Y6 УральскаяСталь купон 16,85 до 31.03.2028 12 в год | 12 |
| `#Assets #Bonds #АйДиКоллект #RU000A10D4V8` | `RU000A10D4V8` | RU000A10D4V8 АйДи купон 18,49 до 11.11.2027 12 в год | 14 |
| `#Assets #Bonds #ВИС #RU000A10DA41` | `RU000A10DA41` | RU000A10DA41 ВИС купон КС+3,75 до 12.10.2028 12 в год | 8 |
| `#Assets #Bonds #Сбербанк #RU000A10DS74` | `RU000A10DS74` | RU000A10DS74 Сбербанк купон 12,21 до 03.06.2028 12 в год | 6 |
| `#Assets #Bonds #GLRX #RU000A10E655` | `RU000A10E655` | RU000A10E655 GLRX купон 16,85 до 11.07.2029 12 в год | 8 |
| `#Assets #Bonds #Брусника #RU000A10EC63` | `RU000A10EC63` | RU000A10EC63 Брусника купон 18,7 до 10.02.2029 12 в год | 16 |
| `#Assets #Bonds #Роделен #RU000A10EQD0` | `RU000A10EQD0` | RU000A10EQD0 Роделен купон 18,08 до 20.03.2028 12 в год | 3 |
| `#Assets #Bonds #СФО #RU000A10FQV9` | `RU000A10FQV9` | RU000A10FQV9 СФО ТБ купон 13,8 до 21.12.2033 12 в год | 2 |
| `#Assets #Bonds #Алиум #RU000A10FWZ8` | `RU000A10FWZ8` | RU000A10FWZ8 АЛИУМ купон 14,79 до 10.08.2028 12 в год | 3 |
| `#Assets #Bonds #ОФЗ #SU26233RMFS5` | `SU26233RMFS5` | ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год | 6 |
| `#Assets #Bonds #ОФЗ #SU26238RMFS4` | `SU26238RMFS4` | ОФЗ 26238 купон 35,4 до 15.05.2041 2 в год | 4 |
| `#Assets #Stocks #AFKS` | `AFKS` | АФК Система AFKS | 1 |
| `#Assets #Stocks #BTBR` | `BTBR` | В2В-РТС BTBR | 1 |
| `#Assets #Stocks #DOMRF` | `DOMRF` | ДОМ.РФ DOMRF | 1 |
| `#Assets #Stocks #EUTR` | `EUTR` | ЕвроТранс EUTR | 2 |
| `#Assets #Stocks #ETLN` | `ETLN` | Эталон ETLN | 4 |
| `#Assets #Stocks #FLOT` | `FLOT` | Совкомфлот FLOT | 20 |
| `#Assets #Stocks #GMKN` | `GMKN` | Норильский никель GMKN | 1 |
| `#Assets #Stocks #IRAO` | `IRAO` | Интер РАО IRAO | 1 |
| `#Assets #Stocks #KZOS` | `KZOS` | Казаньоргсинтез KZOS KZOSP | 1 |
| `#Assets #Stocks #LSRG` | `LSRG` | Группа ЛСР LSRG | 1 |
| `#Assets #Stocks #MOEX` | `MOEX` | Московская биржа MOEX | 4 |
| `#Assets #Stocks #MRKV` | `MRKV` | Россети Волга MRKV | 1 |
| `#Assets #Stocks #MTSS` | `MTSS` | МТС MTSS | 2 |
| `#Assets #Stocks #NMTP` | `NMTP` | НМТП NMTP | 26 |
| `#Assets #Stocks #OZPH` | `OZPH` | Озон Фармацевтика OZPH | 8 |
| `#Assets #Stocks #Сбербанк #SBER` | `SBER` | Сбербанк SBER SBERP | 16 |
| `#Assets #Stocks #Сбербанк #SBERP` | `SBERP` | Сбербанк SBER SBERP | 15 |
| `#Assets #Stocks #SELG` | `SELG` | Селигдар SELG | 2 |
| `#Assets #Stocks #SNGSP` | `SNGSP` | Сургутнефтегаз SNGSP | 1 |
| `#Assets #Stocks #TRNFP` | `TRNFP` | Транснефть TRNFP | 1 |
| `#Assets #Stocks #VTBR` | `VTBR` | ВТБ VTBR | 9 |
| `#Assets #Stocks #Ростелеком` | `Ростелеком` | Ростелеком RTKM RTKMP | 1 |
| `#Assets #ETF #GOLD` | `GOLD` | GOLD БПИФ Золото.Биржевой УК ВИМ | 4 |
| `#Assets #ETF #LQDT` | `LQDT` | LQDT БПИФ Ликвидность УК ВИМ | 1 |
| `#Assets #ETF #TPAY` | `TPAY` | TPAY Пассивный доход | 4 |
| `#Assets #Token #Binnopharm` | `Binnopharm` | Binnopharm купон 14,79 до 19.03.2027 12 в год | 12 |
| `#Assets #Token #Ozon` | `Ozon` | Ozon купон 15,29 до 09.10.2026 12 в год | 5 |
| `#Assets #Token #Restore` | `Restore` | Restore купон 13,97 до 15.02.2027 12 в год | 16 |
| `#Assets #Token #T` | `T` | Т-Технологии T | 24 |
| `#Assets #Token #YDEX` | `YDEX` | Яндекс YDEX | 2 |
| `#Assets #Token #ВИС` | `ВИС` | ЦФА ВИС купон 59.18 до 21.03.2026 | 12 |
| `#Assets #Token #Медскан` | `Медскан` | Медскан 3 18% до 05.03.2027 14,79 | 7 |
| `#Богословка` | `` | Богословка | 1 |
| `#Полбина` | `` | Полбина 56 | 55 |
| `#BLNG` | `BLNG` | BLNG Белон | 1 |
| `#RU000A106JC8` | `RU000A106JC8` | RU000A106JC8 Роял купон 37,4 до 08.07.2026 4 в год | 2 |

## Maintenance

1. Keep copies in sync:
   - Project store: `docs/snowball-dzen-counterparty-tags.md`
   - Repo: `Snowball/docs/snowball-dzen-counterparty-tags.md`
   - NAS: `/Volumes/nas_amilena2/Активы/Дзен/snowball-dzen-counterparty-tags.md`
2. Linked from [snowball-dzen-account-map.md](snowball-dzen-account-map.md).

