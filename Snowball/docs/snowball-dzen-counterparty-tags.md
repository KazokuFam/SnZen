# Snowball ↔ Dzen: контрагент → теги

Durable mapping of Dzen investment counterparties to comment hashtags.

**Update when posting/importing Инвестиции ops** (or when a new instrument gets a stable tag line).

Source snapshot: Zenmoney MCP Инвестиции (+НДФЛ) leaf categories, 2018-01-01…2030-12-31 — **3855** tagged payee-rows from live (**170** counterparties) (2026-12-11 11:17 Europe/Moscow). Period load 10.12.2026 all-accounts.

## Rules

1. **Tags always at the beginning of the line** (start of the Dzen comment), before any free-text note.
2. Canonical order:
   1. `#Assets`
   2. class: `#Bonds` | `#Stocks` | `#ETF` | `#Token`
   3. issuer camelCase
   4. instrument: ISIN or ticker
3. Apply to **all** invest ops: buy / sell / coupon / redeem / fee / ndfl / div.
4. Comment body after tags = Snowball **Примечание** when present. Do **not** stuff bare ticker into that slot.
5. **Never invent merchants.** Match existing Dzen counterparties only.

## Table

| Tags (line prefix) | Instrument | Контрагент (Dzen) | txs |
|---|---|---|---:|
| `#Assets #Bonds #AKRN #RU000A10BGH8` | `RU000A10BGH8` | RU000A10BGH8 AKRN купон 6,53$ до 10.11.2027 12 в год | 33 |
| `#Assets #Bonds #ALRS #RU000A10BJ02` | `RU000A10BJ02` | RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026 | 23 |
| `#Assets #Bonds #AQUA #RU000A107W48` | `RU000A107W48` | RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год | 35 |
| `#Assets #Bonds #AQUA #RU000A107W48 #Assets #Stocks #AQUA` | `AQUA` | RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год | 2 |
| `#Assets #Bonds #AQUA #RU000A10DHX9` | `RU000A10DHX9` | RU000A10DHX9 AQUA купон 12,95 до 03.11.2028 12 в год | 14 |
| `#Assets #Bonds #EUTR #RU000A10CZB9` | `RU000A10CZB9` | RU000A10CZB9 EUTR купон 17,26 до 07.09.2030 12 в год | 15 |
| `#Assets #Bonds #GLRX #RU000A1053W3` | `RU000A1053W3` | RU000A1053W3 | 46 |
| `#Assets #Bonds #GLRX #RU000A10ATR2` | `RU000A10ATR2` | RU000A10ATR2 GLRX купон 23,01 до 27.01.2027 12 в год | 57 |
| `#Assets #Bonds #GLRX #RU000A10B9Q9` | `RU000A10B9Q9` | RU000A10B9Q9 GLRX купон 20,96 до 24.03.2028 12 в год | 24 |
| `#Assets #Bonds #GLRX #RU000A10E655` | `RU000A10E655` | RU000A10E655 GLRX купон 16,85 до 11.07.2029 12 в год | 36 |
| `#Assets #Bonds #GLRX #RU000A10FMQ8` | `RU000A10FMQ8` | RU000A10FMQ8 GLRX купон 16,03 до 21.12.2029 12 в год | 7 |
| `#Assets #Bonds #LSRG #RU000A10CKY3` | `RU000A10CKY3` | RU000A10CKY3 LSRG купон 13,15 до 11.08.2028 12 в год | 27 |
| `#Assets #Bonds #PHOR #RU000A10ER66` | `RU000A10ER66` | RU000A10ER66 PHOR купон 11,3 до 16.04.2029 12 в год | 9 |
| `#Assets #Bonds #RU000A1006B5` | `RU000A1006B5` | RU000A1006B5 | 22 |
| `#Assets #Bonds #RU000A100HU7` | `RU000A100HU7` | RU000A100HU7 | 21 |
| `#Assets #Bonds #RU000A100VQ6` | `RU000A100VQ6` | RU000A100VQ6 | 9 |
| `#Assets #Bonds #RU000A101C89` | `RU000A101C89` | RU000A101C89 | 7 |
| `#Assets #Bonds #RU000A102S23` | `RU000A102S23` | RU000A102S23 | 9 |
| `#Assets #Bonds #RU000A103F68` | `RU000A103F68` | RU000A103F68 | 19 |
| `#Assets #Bonds #RU000A103HT3` | `RU000A103HT3` | RU000A103HT3 | 12 |
| `#Assets #Bonds #RU000A104CE4` | `RU000A104CE4` | RU000A104CE4 | 17 |
| `#Assets #Bonds #RU000A106UB7` | `RU000A106UB7` | RU000A106UB7 | 10 |
| `#Assets #Bonds #RU000A109098` | `RU000A109098` | RU000A109098 Позитив купон КС+1,7 до 04.07.2027 12 в год | 37 |
| `#Assets #Bonds #RU000A1094F2` | `RU000A1094F2` | RU000A1094F2 | 40 |
| `#Assets #Bonds #RU000A10A349` | `RU000A10A349` | RU000A10A349 | 27 |
| `#Assets #Bonds #RU000A10AA02` | `RU000A10AA02` | RU000A10AA02 | 17 |
| `#Assets #Bonds #RU000A10BVW6` | `RU000A10BVW6` | RU000A10BVW6 | 30 |
| `#Assets #Bonds #RU000A10C6M3` | `RU000A10C6M3` | RU000A10C6M3 | 18 |
| `#Assets #Bonds #RU000A10DZU7` | `RU000A10DZU7` | RU000A10DZU7 А101 купон 13,97 до 16.12.2027 12 в год | 13 |
| `#Assets #Bonds #RU000A10FAP5` | `RU000A10FAP5` | RU000A10FAP5 ВЭБ.РФ купон 36,82 до 17.06.2028 4 в год | 3 |
| `#Assets #Bonds #RU000A10GN92` | `RU000A10GN92` | RU000A10GN92 А7 купон 14,38 до 16.11.2028 12 в год | 1 |
| `#Assets #Bonds #RU000A10GR15` | `RU000A10GR15` | RU000A10GR15 ВЭБ.РФ купон  до 04.06.2030 4 в год | 1 |
| `#Assets #Bonds #SELG #RU000A10B933` | `RU000A10B933` | RU000A10B933 SELG купон 19,11 до 25.09.2027 12 в год | 22 |
| `#Assets #Bonds #SIBN #RU000A1017J5` | `RU000A1017J5` | RU000A1017J5 SIBN купон 17,83 до 07.12.2029 4 в год | 47 |
| `#Assets #Bonds #SIBN #RU000A1017J5 #Assets #Bonds #ГазпромНефть #RU000A1017J5` | `RU000A1017J5` | RU000A1017J5 SIBN купон 17,83 до 07.12.2029 4 в год | 2 |
| `#Assets #Bonds #SMLT #RU000A10BW96` | `RU000A10BW96` | RU000A10BW96 SMLT купон 19,73 до 06.06.2029 12 в год | 23 |
| `#Assets #Bonds #SMLT #RU000A10CZA1` | `RU000A10CZA1` | RU000A10CZA1 SMLT | 17 |
| `#Assets #Bonds #SOFL #RU000A10EA08` | `RU000A10EA08` | RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год | 22 |
| `#Assets #Bonds #WUSH #RU000A106HB4` | `RU000A106HB4` | RU000A106HB4 WUSH купон 29,42 до 02.07.2026 4 в год | 18 |
| `#Assets #Bonds #WUSH #RU000A10BS76` | `RU000A10BS76` | RU000A10BS76 WUSH купон 16,64 до 26.05.2028 12 в год | 24 |
| `#Assets #Bonds #WUSH #RU000A10E6D0` | `RU000A10E6D0` | RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год | 11 |
| `#Assets #Bonds #WUSH #RU000A10FGU2` | `RU000A10FGU2` | RU000A10FGU2 WUSH купон 18,49 до 05.10.2029 12 в год | 9 |
| `#Assets #Bonds #Абрау #RU000A10C6W2` | `RU000A10C6W2` | RU000A10C6W2 Абрау | 17 |
| `#Assets #Bonds #АвтоФинансБанк #RU000A10FGX6` | `RU000A10FGX6` | RU000A10FGX6 АвтоФинансБанк купон 11,67 до 07.06.2029 12 в год | 2 |
| `#Assets #Bonds #АйДиКоллект #RU000A10D4V8` | `RU000A10D4V8` | RU000A10D4V8 АйДи купон 18,49 до 11.11.2027 12 в год | 43 |
| `#Assets #Bonds #Алиум #RU000A10FG84` | `RU000A10FG84` | RU000A10FG84 Алиум купон 14,38 до 07.06.2028 12 в год | 7 |
| `#Assets #Bonds #Алиум #RU000A10FWZ8` | `RU000A10FWZ8` | RU000A10FWZ8 АЛИУМ купон 14,79 до 10.08.2028 12 в год | 15 |
| `#Assets #Bonds #Атомэнергопром #RU000A10BFG2` | `RU000A10BFG2` | RU000A10BFG2 Атомэнергопром купон 43,13 до 11.04.2030 4 в год | 3 |
| `#Assets #Bonds #Атомэнергопром #RU000A10DYG9` | `RU000A10DYG9` | RU000A10DYG9 Атомэнергопром купон 37,77 до 18.06.2031 4 в год | 5 |
| `#Assets #Bonds #Аэрофьюэлз #RU000A10B3S8` | `RU000A10B3S8` | RU000A10B3S8 Аэрофьюэлз купон 61,71 до 19.03.2027 4 в год | 8 |
| `#Assets #Bonds #Биннофарм #RU000A10B3Q2` | `RU000A10B3Q2` | RU000A10B3Q2 Биннофарм купон 15,62 до 05.03.2028 12 в год | 22 |
| `#Assets #Bonds #Брусника #RU000A10EC63` | `RU000A10EC63` | RU000A10EC63 Брусника купон 18,7 до 10.02.2029 12 в год | 79 |
| `#Assets #Bonds #Брусника #RU000A10FWA1` | `RU000A10FWA1` | RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год | 4 |
| `#Assets #Bonds #ВИС #RU000A102952` | `RU000A102952` | RU000A102952 ВИС купон 24,93 до 12.10.2027 4 в год | 24 |
| `#Assets #Bonds #ВИС #RU000A1060Y4` | `RU000A1060Y4` | RU000A1060Y4 ВИС купон 32,16 до 31.03.2026 | 17 |
| `#Assets #Bonds #ВИС #RU000A106EZ0` | `RU000A106EZ0` | RU000A106EZ0 ВИС купон 34,28 до 25.08.2026 4 р год | 22 |
| `#Assets #Bonds #ВИС #RU000A107D33` | `RU000A107D33` | RU000A107D33 ВИС купон 47,37 до 09.12.2027 4 в год | 12 |
| `#Assets #Bonds #ВИС #RU000A109KX6` | `RU000A109KX6` | RU000A109KX6 ВИС КС+3,25 до 22.09.2027 4 в год | 7 |
| `#Assets #Bonds #ВИС #RU000A10DA41` | `RU000A10DA41` | RU000A10DA41 ВИС купон КС+3,75 до 12.10.2028 12 в год | 25 |
| `#Assets #Bonds #ГТЛК #RU000A10CR50` | `RU000A10CR50` | RU000A10CR50 ГТЛК купон КС+2,5% до 30.08.2028 12 в год | 53 |
| `#Assets #Bonds #ГазпромКапитал #RU000A106AT1` | `RU000A106AT1` | RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год | 7 |
| `#Assets #Bonds #ГазпромКапитал #RU000A10BPP2` | `RU000A10BPP2` | RU000A10BPP2 ГазпромКапитал  купон 5,96$ до 08.05.2029 12 в год | 32 |
| `#Assets #Bonds #ГазпромНефть #RU000A1017J5` | `RU000A1017J5` | RU000A1017J5 SIBN купон 17,83 до 07.12.2029 4 в год | 8 |
| `#Assets #Bonds #ГазпромНефть #RU000A10BK17` | `RU000A10BK17` | RU000A10BK17 SIBN купон 1,64 до 11.04.2030 12 в год | 6 |
| `#Assets #Bonds #ДелоПортс #RU000A10FZ16` | `RU000A10FZ16` | RU000A10FZ16 ДелоПортс купон 14,01 до 12.08.2029 12 в год | 2 |
| `#Assets #Bonds #ИП #RU000A10FWR5` | `RU000A10FWR5` | RU000A10FWR5 ИП ТБ купон 12,45 до 25.02.2059 12 в год | 3 |
| `#Assets #Bonds #ИнвестКЦ #RU000A10BQV8` | `RU000A10BQV8` | RU000A10BQV8 ИнвестКЦ купон 0,99$ до 19.06.2028 12 в год | 22 |
| `#Assets #Bonds #Каршеринг #RU000A10CCG7` | `RU000A10CCG7` | RU000A10CCG7 Каршеринг Руссия | 12 |
| `#Assets #Bonds #Мегафон #RU000A10EYX2` | `RU000A10EYX2` | RU000A10EYX2 Мегафон купон КС+1,25 до 11.02.2029 12 в год | 8 |
| `#Assets #Bonds #НовыеТехнологии #RU000A10CMQ5` | `RU000A10CMQ5` | RU000A10CMQ5 НовТехнологии купон 13,97 до 24.08.2027 12 в год | 26 |
| `#Assets #Bonds #ОФЗ #26229` | `26229` | ОФЗ 26229 | 5 |
| `#Assets #Bonds #ОФЗ #26241` | `26241` | ОФЗ 26241 купон 47,37 до 17.11.2032 2 в год | 34 |
| `#Assets #Bonds #ОФЗ #26244` | `26244` | ОФЗ 26244 купон 56,1 до 15.03.2034 2 в год | 22 |
| `#Assets #Bonds #ОФЗ #SU26233RMFS5` | `SU26233RMFS5` | ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год | 97 |
| `#Assets #Bonds #ОФЗ #SU26238RMFS4` | `SU26238RMFS4` | ОФЗ 26238 купон 35,4 до 15.05.2041 2 в год | 26 |
| `#Assets #Bonds #ОФЗ #SU26245RMFS9` | `SU26245RMFS9` | ОФЗ 26245 купон 59,84 до 26.09.2035 2 в год | 13 |
| `#Assets #Bonds #ОФЗ #SU26252RMFS5` | `SU26252RMFS5` | ОФЗ 26252 купон 62,33 до 12.10.2033 2 в год | 4 |
| `#Assets #Bonds #ОФЗ #SU26253RMFS3` | `SU26253RMFS3` | ОФЗ 26253 купон 64,82 до 06.10.2038 2 в год | 4 |
| `#Assets #Bonds #ОФЗ #SU26254RMFS1` | `SU26254RMFS1` | ОФЗ 26254 купон 64,82 до 03.10.2040 2 в год | 8 |
| `#Assets #Bonds #ОФЗ #SU29021RMFS1` | `SU29021RMFS1` | ОФЗ 29021 купон RUONIA до 27.11.2030 4 в год | 17 |
| `#Assets #Bonds #ОйлРесурс #RU000A10AHU1` | `RU000A10AHU1` | RU000A10AHU1 ОйлРесурс купон 27,12 до 02.12.2029 12 в год | 11 |
| `#Assets #Bonds #ОйлРесурс #RU000A10AHU1 #Assets #Bonds #Полипласт #RU000A10BPN7` | `RU000A10BPN7` | RU000A10AHU1 ОйлРесурс купон 27,12 до 02.12.2029 12 в год | 1 |
| `#Assets #Bonds #ПКБ #RU000A10G270` | `RU000A10G270` | RU000A10G270 ПКБ купон 14,38 до 29.10.2029 12 в год | 4 |
| `#Assets #Bonds #ПР-Лизинг #RU000A10CJ92` | `RU000A10CJ92` | RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год | 35 |
| `#Assets #Bonds #Полипласт #RU000A10B4J5` | `RU000A10B4J5` | RU000A10B4J5 Полипласт купон 1,13$ до 11.03.2027 12 в год | 22 |
| `#Assets #Bonds #Полипласт #RU000A10BPN7` | `RU000A10BPN7` | RU000A10BPN7 Полипласт купон 20,96 до 19.05.2027 12 в год | 61 |
| `#Assets #Bonds #Полипласт #RU000A10BU07` | `RU000A10BU07` | RU000A10BU07 Полипласт купон 1,06$ до 07.12.2027 12 в год | 19 |
| `#Assets #Bonds #Полипласт #RU000A10CH11` | `RU000A10CH11` | RU000A10CH11 Полипласт купон 0,92$ до 07.02.2028 12 в год | 17 |
| `#Assets #Bonds #Полипласт #RU000A10DZK8` | `RU000A10DZK8` | RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год | 12 |
| `#Assets #Bonds #РВИЖН #RU000A10B7W1` | `RU000A10B7W1` | RU000A10B7W1 Р-ВИЖН купон 20,14 до 18.03.2028 12 в год | 19 |
| `#Assets #Bonds #Роделен #RU000A10EQD0` | `RU000A10EQD0` | RU000A10EQD0 Роделен купон 18,08 до 20.03.2028 12 в год | 19 |
| `#Assets #Bonds #СИБУР #RU000A10C8T4` | `RU000A10C8T4` | RU000A10C8T4 Сибур купон 11,47 до 11.02.2029 12 в год | 46 |
| `#Assets #Bonds #СИБУР #RU000A10CMR3` | `RU000A10CMR3` | RU000A10CMR3 Сибур купон 0,55$ до 08.08.2030 12 в год | 26 |
| `#Assets #Bonds #СФО #RU000A10CFK2` | `RU000A10CFK2` | RU000A10CFK2 СФО ТБ купон 13,59 до 23.08.2027 12 в год | 61 |
| `#Assets #Bonds #СФО #RU000A10FQV9` | `RU000A10FQV9` | RU000A10FQV9 СФО ТБ купон 13,8 до 21.12.2033 12 в год | 21 |
| `#Assets #Bonds #СФО #RU000A10FZF3` | `RU000A10FZF3` | RU000A10FZF3 СФО ТБ купон 13,36 до 27.03.2035 12 в год | 2 |
| `#Assets #Bonds #Сбербанк #RU000A10DS74` | `RU000A10DS74` | RU000A10DS74 Сбербанк купон 12,21 до 03.06.2028 12 в год | 40 |
| `#Assets #Bonds #Сбербанк #RU000A10F7R7` | `RU000A10F7R7` | RU000A10F7R7 Сбербанк купон 11,01 до 16.06.2029 12 в год | 2 |
| `#Assets #Bonds #СплитФинанс #RU000A10AAQ4` | `RU000A10AAQ4` | RU000A10AAQ4 СплитФинанс купон 10,29 до 27.12.2028 12 в год | 36 |
| `#Assets #Bonds #СплитФинанс #RU000A10C3F4` | `RU000A10C3F4` | RU000A10C3F4 СплитФинанс купон 14,01 до 29.09.2029 12 в год | 48 |
| `#Assets #Bonds #СэтлГрупп #RU000A10C2L4` | `RU000A10C2L4` | RU000A10C2L4 Сэтл купон 16,03 до 05.02.2027 12 в год | 28 |
| `#Assets #Bonds #ТГК #RU000A10BPF3` | `RU000A10BPF3` | RU000A10BPF3 ТГК купон 53,6 до 23.05.2030 4 в год | 10 |
| `#Assets #Bonds #УральскаяСталь #RU000A10CLX3` | `RU000A10CLX3` | RU000A10CLX3 УральскаяСталь купон 15,21 до 15.02.2028 12 в год | 29 |
| `#Assets #Bonds #УральскаяСталь #RU000A10D2Y6` | `RU000A10D2Y6` | RU000A10D2Y6 УральскаяСталь купон 16,85 до 31.03.2028 12 в год | 44 |
| `#Assets #Bonds #Хромос #RU000A108405` | `RU000A108405` | RU000A108405 Хромос | 14 |
| `#Assets #Bonds #ЭталонФинанс #RU000A10EST2` | `RU000A10EST2` | RU000A10EST2 ЭталонФинанс купон 16,44 до 25.03.2029 12 в год | 14 |
| `#Assets #Stocks #AFKS` | `AFKS` | АФК Система AFKS | 12 |
| `#Assets #Stocks #ALRS` | `ALRS` | АЛРОСА ALRS | 57 |
| `#Assets #Stocks #BANEP` | `BANEP` | Башнефть BANEP | 16 |
| `#Assets #Stocks #BLNG` | `BLNG` | BLNG Белон | 2 |
| `#Assets #Stocks #BTBR` | `BTBR` | В2В-РТС BTBR | 4 |
| `#Assets #Stocks #CBOM` | `CBOM` | CBOM МКБ | 2 |
| `#Assets #Stocks #DOMRF` | `DOMRF` | ДОМ.РФ DOMRF | 4 |
| `#Assets #Stocks #ETLN` | `ETLN` | ETLN Эталон | 8 |
| `#Assets #Stocks #EUTR` | `EUTR` | ЕвроТранс EUTR | 8 |
| `#Assets #Stocks #FLOT` | `FLOT` | Совкомфлот FLOT | 20 |
| `#Assets #Stocks #GAZP` | `GAZP` | Газпром GAZP | 42 |
| `#Assets #Stocks #GMKN` | `GMKN` | Норильский никель GMKN | 12 |
| `#Assets #Stocks #IRAO` | `IRAO` | Интер РАО IRAO | 50 |
| `#Assets #Stocks #JETL` | `JETL` | JETL | 4 |
| `#Assets #Stocks #KZOS` | `KZOS` | Казаньоргсинтез KZOS KZOSP | 36 |
| `#Assets #Stocks #LSRG` | `LSRG` | Группа ЛСР LSRG | 14 |
| `#Assets #Stocks #MAGE` | `MAGE` | MAGE | 2 |
| `#Assets #Stocks #MAGN` | `MAGN` | MAGN ММК | 2 |
| `#Assets #Stocks #MOEX` | `MOEX` | Московская биржа MOEX | 34 |
| `#Assets #Stocks #MRKP` | `MRKP` | Россети Центр и Приволжье MRKP | 8 |
| `#Assets #Stocks #MRKV` | `MRKV` | Россети Волга MRKV | 4 |
| `#Assets #Stocks #MSNG` | `MSNG` | MSNG Мосэнерго | 2 |
| `#Assets #Stocks #MTSS` | `MTSS` | МТС MTSS | 175 |
| `#Assets #Stocks #NMTP` | `NMTP` | НМТП NMTP | 28 |
| `#Assets #Stocks #OZPH` | `OZPH` | Озон Фармацевтика OZPH | 18 |
| `#Assets #Stocks #RASP` | `RASP` | Распадская RASP | 6 |
| `#Assets #Stocks #ROSN` | `ROSN` | Роснефть ROSN | 39 |
| `#Assets #Stocks #RUAL` | `RUAL` | RUAL | 18 |
| `#Assets #Stocks #SELG` | `SELG` | SELG Селигдар | 2 |
| `#Assets #Stocks #SGZH` | `SGZH` | Сегежа SGZH | 15 |
| `#Assets #Stocks #SIBN` | `SIBN` | Газпром нефть SIBN | 10 |
| `#Assets #Stocks #SNGSP` | `SNGSP` | Сургутнефтегаз SNGSP | 12 |
| `#Assets #Stocks #TATNP` | `TATNP` | TATNP Татнефть | 2 |
| `#Assets #Stocks #TKVM` | `TKVM` | TKVM Квадратные метры | 2 |
| `#Assets #Stocks #TRNFP` | `TRNFP` | Транснефть TRNFP | 4 |
| `#Assets #Stocks #VTBR` | `VTBR` | ВТБ VTBR | 32 |
| `#Assets #Stocks #WUSH` | `WUSH` | ВУШ WUSH | 16 |
| `#Assets #Stocks #Глоракс #GLRX` | `GLRX` | GLRX Глоракс | 10 |
| `#Assets #Stocks #Объединенная #UNAC` | `UNAC` | UNAC Объединенная авиастроительная корпорация | 2 |
| `#Assets #Stocks #Ростелеком` | `Ростелеком` | Ростелеком RTKM RTKMP | 8 |
| `#Assets #Stocks #Сбербанк #SBER` | `SBER` | Сбербанк SBER SBERP | 12 |
| `#Assets #Stocks #Сбербанк #SBERP` | `SBERP` | Сбербанк SBER SBERP | 336 |
| `#Assets #ETF #AKHT` | `AKHT` | AKHT БПИФ Альфа Капитал ИТ Лидеры | 1 |
| `#Assets #ETF #AKMP` | `AKMP` | AKMP БПИФ Альфа Денежный рынок Плюс | 1 |
| `#Assets #ETF #GOLD` | `GOLD` | GOLD БПИФ Золото.Биржевой УК ВИМ | 40 |
| `#Assets #ETF #LQDT` | `LQDT` | LQDT БПИФ Ликвидность УК ВИМ | 77 |
| `#Assets #ETF #RU000A1099U0` | `RU000A1099U0` | RU000A1099U0 Современный 9 | 3 |
| `#Assets #ETF #SAFE` | `SAFE` | SAFE Фонд Консервативный смарт | 44 |
| `#Assets #ETF #SBLB` | `SBLB` | SBLB Фонд Долгосрочные гособлигации | 3 |
| `#Assets #ETF #SBMX` | `SBMX` | SBMX Фонд Топ Российских акций | 10 |
| `#Assets #ETF #SBRB` | `SBRB` | SBRB Фонд Корпоративные облигации | 5 |
| `#Assets #ETF #TMOS` | `TMOS` | TMOS | 2 |
| `#Assets #ETF #TPAY` | `TPAY` | TPAY Пассивный доход | 57 |
| `#Assets #ETF #TRUR` | `TRUR` | TRUR Вечный портфель | 132 |
| `#Assets #Token #Binnopharm` | `Binnopharm` | Binnopharm купон 14,79 до 19.03.2027 12 в год | 12 |
| `#Assets #Token #Ozon` | `Ozon` | Ozon купон 15,29 до 09.10.2026 12 в год | 5 |
| `#Assets #Token #Restore` | `Restore` | Restore купон 13,97 до 15.02.2027 12 в год | 16 |
| `#Assets #Token #T` | `T` | Т-Проекты 11 купон 12,33 до 05.03.2027 12 в год | 2 |
| `#Assets #Token #T` | `T` | Т-Проекты 4 купон 12,33 до 15.02.2027 12 в год | 4 |
| `#Assets #Token #T` | `T` | Т-СП 13% ЦФА | 18 |
| `#Assets #Token #T` | `T` | Т-Технологии T | 33 |
| `#Assets #Token #YDEX` | `YDEX` | Яндекс YDEX | 13 |
| `#Assets #Token #YDEX` | `YDEX` | Яндекс Финтех 78,01 р до 01.04.2027 2 в год | 2 |
| `#Assets #Token #ВИС` | `ВИС` | ЦФА ВИС купон 59.18 до 21.03.2026 | 12 |
| `#Assets #Token #Медскан` | `Медскан` | Медскан 3 18% до 05.03.2027 14,79 | 4 |
| `#Assets #Token #Медскан` | `Медскан` | Медскан 4 17,5% до 30.04.2027 14,38 | 3 |
| `#RU000A106JC8` | `RU000A106JC8` | RU000A106JC8 Роял купон 37,4 до 08.07.2026 4 в год | 66 |
| `#НДФЛ_2025` | `НДФЛ_2025` | НДФЛ 2025 | 1 |
| `#НДФЛ_2025` | `НДФЛ_2025` | Федеральная Налоговая Служба | 1 |

## Maintenance

1. Keep copies in sync (docs only — **never** copy md into NAS `Активы/Дзен/`):
   - Project store: `docs/snowball-dzen-counterparty-tags.md`
   - Repo: `Snowball/docs/snowball-dzen-counterparty-tags.md`
2. Linked from [snowball-dzen-account-map.md](snowball-dzen-account-map.md).
