#!/usr/bin/env python3
"""Build Dzen-Money import XLSX for the ЦИFРА (Snowball) portfolio.

Sources:
  - Snowball MCP transaction dumps (JSON pages under --api-cache)
  - Snowball CSV export (Event/Note, buys, cash flows, amortisation)
  - Dzen XLSX template (accounts/categories/counterparties)

Bond amortisation (UI «Амортизация») must land in «Инвестиции / Погашение»,
not «Инвестиции / Купоны». Snowball's transaction list often labels both as
Dividend; distinguish via CSV Event/Note (DRAW/REDM/Амортиз…) and, when notes
are missing, same-day dual bond dividends (larger per-share price = amort).
"""

from __future__ import annotations

import argparse
import csv
import glob
import io
import json
import re
import shutil
import zipfile
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path

import openpyxl
from openpyxl.styles import PatternFill

ACCOUNT = "И_Цифра"
EXTERNAL_CASH = "Tinkoff"
# Cash_In / Cash_Gain ops payee (Cifra broker). Empty for bank-broker accounts like VTB.
CASH_PAYEE = "FFR"
# Snowball «Начисляется на другой счёт»: ticker → Dzen cash account that receives net.
# Those payouts book gross (quantity / «Всего получено») + НДФЛ, then transfer profit out.
DIVIDEND_EXTERNAL: dict[str, str] = {}
YELLOW_FILL = PatternFill(start_color="FFFF00", end_color="FFFF00", fill_type="solid")
# Asset/cash transfers and balance adjustments: keep in prepare xlsx, skip on load.
ORANGE_FILL = PatternFill(start_color="F4B183", end_color="F4B183", fill_type="solid")
DO_NOT_LOAD_NOTE_RE = re.compile(
    r"перевод\s+актив|перевод\s+в\s+\S+|перевод\s+денег|корректировк",
    re.I,
)

# Ops / export name → desired Dzen «Контрагент». Exact key match (ticker, holdings
# "Name TICKER", bond title, or bare ISIN). GMKN left unmapped (user did not specify).
COUNTERPARTY_MAP: dict[str, str] = {
    "ALRS": "АЛРОСА ALRS",
    "ETLN": "ETLN Эталон",
    "Etalon Group PLC ETLN": "ETLN Эталон",
    "Эталон ETLN": "ETLN Эталон",
    "FFR": "Freedom Finance Cifra",
    "GAZP": "Газпром GAZP",
    "Gazprom GAZP": "Газпром GAZP",
    "Interregional Distribution Grid Company of Center and Volga Region, MRKP": (
        "Россети Центр и Приволжье MRKP"
    ),
    "KZOS": "Казаньоргсинтез KZOS KZOSP",
    "MTSS": "МТС MTSS",
    "NMTP": "НМТП NMTP",
    "RASP": "Распадская RASP",
    "Raspadskaya RASP": "Распадская RASP",
    "SBMX ETF MOEX Total Return": "SBMX",
    "SBMX": "SBMX",
    "SGZH": "Сегежа SGZH",
    "Segezha Group SGZH": "Сегежа SGZH",
    "WUSH": "ВУШ WUSH",
    "YDEX": "Яндекс YDEX",
    "ЯНДЕКС YDEX": "Яндекс YDEX",
    "ВЭБ.РФ ПБО-002Р-59ПО RU000A10FAP5": (
        "RU000A10FAP5 ВЭБ.РФ купон 36,82 до 17.06.2028 4 в год"
    ),
    "ГМК Нор.никель БО-001P-01 RU000A100VQ6": "RU000A100VQ6",
    "Группа Позитив 001Р-01 RU000A109098": (
        "RU000A109098 Позитив купон КС+1,7 до 04.07.2027 12 в год"
    ),
    "ГруппаЧеркизово БО-001Р-07 RU000A1094F2": "RU000A1094F2",
    "Черкизово": "RU000A1094F2",
    "RU000A1094F2": "RU000A1094F2",
    "Концерн Покровский 001P-01 RU000A102S23": "RU000A102S23",
    "МВ ФИНАНС 001Р-02 RU000A103HT3": "RU000A103HT3",
    "МОНОПОЛИЯ 001P-02 RU000A10AA02": "RU000A10AA02",
    "Мобильные ТелеСистемы 001P-10 RU000A100HU7": "RU000A100HU7",
    "Мясничий БО-П03 RU000A1006B5": "RU000A1006B5",
    "Мясничий": "RU000A1006B5",
    "RU000A1006B5": "RU000A1006B5",
    "SU26229RMFS3": "ОФЗ 26229",
    "SU26238RMFS4": "ОФЗ 26238 купон 35,4 до 15.05.2041 2 в год",
    "ОФЗ-ПД 26238 15/05/2041 SU26238RMFS4": (
        "ОФЗ 26238 купон 35,4 до 15.05.2041 2 в год"
    ),
    "RU000A10BK17": "RU000A10BK17 SIBN купон 1,64 до 11.04.2030 12 в год",
    "Газпром нефть БО 003P-15R": "RU000A10BK17 SIBN купон 1,64 до 11.04.2030 12 в год",
    "RU000A106AT1": (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    ),
    "Газпром капитал ООО БО-001Р-06": (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    ),
    "Газпром капитал БО-001Р-06 RU000A106AT1": (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    ),
    "Газпром капитал БО-001P-06 RU000A106AT1": (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    ),
    "RU000A10E6D0": (
        "RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год"
    ),
    "ВУШ БО 001P-05": (
        "RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год"
    ),
    "ВУШ БО 001P-05 RU000A10E6D0": (
        "RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год"
    ),
    "ОФЗ-ПД 26233 18/07/2035 SU26233RMFS5": (
        "ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год"
    ),
    "ОФЗ-ПД 26241 17/11/32 SU26241RMFS8": (
        "ОФЗ 26241 купон 47,37 до 17.11.2032 2 в год"
    ),
    "ОФЗ-ПД 26244 15/03/34 SU26244RMFS2": (
        "ОФЗ 26244 купон 56,1 до 15.03.2034 2 в год"
    ),
    "ОФЗ-ПК 29021 27/11/30 SU29021RMFS1": "SU29021RMFS1",
    "РЕСО-Лизинг ООО БО-П-19 RU000A103F68": "RU000A103F68",
    "РЕСО-Лизинг": "RU000A103F68",
    "RU000A103F68": "RU000A103F68",
    "Роял Капитал БО-П06 RU000A104CE4": "RU000A104CE4",
    "РусГидро БО-002Р-01 RU000A10A349": "RU000A10A349",
    "Сбербанк 001Р-SBER15 RU000A101C89": "RU000A101C89",
    "RU000A101C89": "RU000A101C89",
    "Уралкуз 001Р-01 RU000A10C6M3": "RU000A10C6M3",
    "МВ ФИНАНС": "RU000A103HT3",
    "RU000A103HT3": "RU000A103HT3",
    "ИНАРКТИКА AQUA": "RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год",
    "Инарктика AQUA": "RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год",
    "RU000A107W48": "RU000A107W48 AQUA купон 35,53 до 26.02.2027 4 в год",
    "RU000A100VQ6": "RU000A100VQ6",
    "RU000A102S23": "RU000A102S23",
    # Bare ISINs seen in ops when holdings/title is missing:
    "RU000A109098": "RU000A109098 Позитив купон КС+1,7 до 04.07.2027 12 в год",
    "RU000A10AA02": "RU000A10AA02",
    # Сбер_421HHZ3: ETF tickers Margo created as bare merchants; GLRX stock vs bond.
    "SBRB": "SBRB",
    "SBRB ETF RUB Corporate Bond": "SBRB",
    "SBLB": "SBLB",
    "БПИФ Первая Долгосроч. гособлиг.": "SBLB",
    "БПИФ Первая Долгосроч. гособлиг. SBLB": "SBLB",
    "GLRX": "GLRX Глоракс",
    "ГЛОРАКС": "GLRX Глоракс",
    "ГЛОРАКС GLRX": "GLRX Глоракс",
    "RU000A10ATR2": (
        "RU000A10ATR2 GLRX купон 23,01 до 27.01.2027 12 в год"
    ),
    # Сбер_421C6YE bonds: ISIN → existing Dzen coupon/ETF merchants (Margo).
    "RU000A1060Y4": "RU000A1060Y4 ВИС купон 32,16 до 31.03.2026",
    "RU000A1099U0": "RU000A1099U0 Современный 9",
    "RU000A10AHU1": "RU000A10AHU1 ОйлРесурс купон 27,12 до 02.12.2029 12 в год",
    "RU000A10BGH8": "RU000A10BGH8 AKRN купон 6,53$ до 10.11.2027 12 в год",
    "RU000A10BJ02": "RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026",
    "RU000A10BPN7": "RU000A10BPN7 Полипласт купон 20,96 до 19.05.2027 12 в год",
    "RU000A10BPP2": "RU000A10BPP2 ГазпромКапитал  купон 5,96$ до 08.05.2029 12 в год",
    "RU000A10CR50": "RU000A10CR50 ГТЛК купон КС+2,5% до 30.08.2028 12 в год",
    "RU000A10D2Y6": "RU000A10D2Y6 УральскаяСталь купон 16,85 до 31.03.2028 12 в год",
    "RU000A10D4V8": "RU000A10D4V8 АйДи купон 18,49 до 11.11.2027 12 в год",
    "RU000A10EC63": "RU000A10EC63 Брусника купон 18,7 до 10.02.2029 12 в год",
    "SBER": "Сбербанк SBER SBERP",
    "SBERP": "Сбербанк SBER SBERP",
    "SU26238RMFS4": "ОФЗ 26238 купон 35,4 до 15.05.2041 2 в год",
    # Сбер_421HHYF копилка: SAFE ETF → existing Dzen merchant (Margo).
    "SAFE": "SAFE Фонд Консервативный смарт",
    "БПИФ Первая Консерватив": "SAFE Фонд Консервативный смарт",
    "БПИФ Первая Консерватив SAFE": "SAFE Фонд Консервативный смарт",
    # T_Инвесткопилка: TRUR ETF → Margo-created merchant 2026-12-10.
    "TRUR": "TRUR Вечный портфель",
    "TRUR ETF ALL-WEATHER RUB": "TRUR Вечный портфель",
    "TRUR Вечный портфель": "TRUR Вечный портфель",
    # Альфа_11348798 (БС): Margo-created merchants 2026-12-10.
    "MSNG": "MSNG Мосэнерго",
    "МосЭнерго": "MSNG Мосэнерго",
    "Мосэнерго": "MSNG Мосэнерго",
    "RU000A10CZB9": (
        "RU000A10CZB9 EUTR купон 17,26 до 07.09.2030 12 в год"
    ),
    "ЕвроТранс БО-001Р-08": (
        "RU000A10CZB9 EUTR купон 17,26 до 07.09.2030 12 в год"
    ),
    "RU000A10EA08": (
        "RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год"
    ),
    "Софтлайн 002Р-02": (
        "RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год"
    ),
    # Альфа_11375658 (ИИС): Margo-created merchants 2026-12-10.
    "RU000A10C6W2": "RU000A10C6W2 Абрау",
    "Абрау – Дюрсо 002P-01": "RU000A10C6W2 Абрау",
    "RU000A10CCG7": "RU000A10CCG7 Каршеринг Руссия",
    "iКаршеринг Руссия 001P-07": "RU000A10CCG7 Каршеринг Руссия",
    "RU000A10CJ92": (
        "RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год"
    ),
    "ПР-Лизинг ООО БО 002Р-03": (
        "RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год"
    ),
    "RU000A10DZK8": (
        "RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год"
    ),
    "Полипласт АО П02-БО-13": (
        "RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год"
    ),
    "RU000A10FWA1": (
        "RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год"
    ),
    "Брусника 002Р-09": (
        "RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год"
    ),
    # Т_Акции, фонды → И_Т_Акции (existing Dzen merchants only).
    "MTSS": "МТС MTSS",
    "Мобильные ТелеСистемы": "МТС MTSS",
    "MOEX": "Московская биржа MOEX",
    "Московская Биржа": "Московская биржа MOEX",
    "IRAO": "Интер РАО IRAO",
    "Интер РАО": "Интер РАО IRAO",
    "OBLG": "OBLG БПИФ Российские облигации УК ВИМ",
    "TMOS": "TMOS",
    "DOMRF": "ДОМ.РФ DOMRF",
    "ДОМ.РФ": "ДОМ.РФ DOMRF",
    "RUAL": "RUAL",
    "GOLD": "GOLD БПИФ Золото.Биржевой УК ВИМ",
    "SNGSP": "Сургутнефтегаз SNGSP",
    "RTKMP": "Ростелеком RTKM RTKMP",
    "LQDT": "LQDT БПИФ Ликвидность УК ВИМ",
    "T": "Т-Технологии T",
    "Т-Технологии": "Т-Технологии T",
    "MRKV": "Россети Волга MRKV",
    "LSRG": "Группа ЛСР LSRG",
    "TRNFP": "Транснефть TRNFP",
    "VTBR": "ВТБ VTBR",
    "BTBR": "В2В-РТС BTBR",
    "В2В-РТС": "В2В-РТС BTBR",
    "AFKS": "АФК Система AFKS",
    "TPAY": "TPAY Пассивный доход",
    "EUTR": "ЕвроТранс EUTR",
    "WUSH": "ВУШ WUSH",
    "GLRX": "GLRX Глоракс",
    # Margo-created 2026-12-10 (exact live Zenmoney names; ticker first).
    "TATNP": "TATNP Татнефть",
    "Татнефть ап 3 вып.": "TATNP Татнефть",
    "Татнефть ап 3 вып. TATNP": "TATNP Татнефть",
    "MAGN": "MAGN ММК",
    "Магнитогорск.мет.комб": "MAGN ММК",
    "Магнитогорск.мет.комб MAGN": "MAGN ММК",
    "ETLN": "ETLN Эталон",
    "Эталон Груп": "ETLN Эталон",
    "Etalon Group PLC ETLN": "ETLN Эталон",
    "TKVM": "TKVM Квадратные метры",
    "Квадратные метры": "TKVM Квадратные метры",
    "Квадратные метры TKVM": "TKVM Квадратные метры",
    "RU000A1017J5": "RU000A1017J5 SIBN купон 17,83 до 07.12.2029 4 в год",
    "RU000A1053W3": "RU000A1053W3",
    "ГЛОРАКС БО-01": "RU000A1053W3",
    "RU000A10C2L4": "RU000A10C2L4 Сэтл купон 16,03 до 05.02.2027 12 в год",
    "Сэтл-Групп ООО БО 002P-06": (
        "RU000A10C2L4 Сэтл купон 16,03 до 05.02.2027 12 в год"
    ),
    "SU26233RMFS5": "ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год",
    # Т_Облигации — merchants created by Margo 2026-12-10 (exact live names).
    "RU000A10BVW6": "RU000A10BVW6",
    "ЕвроТранс 01": "RU000A10BVW6",
    "ЕвроТранс 01 RU000A10BVW6": "RU000A10BVW6",
    "SIBN6P2": "SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027",
    "Газпром Нефть 006Р-02R": "SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027",
    "Газпром Нефть 006Р-02R SIBN6P2": (
        "SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027"
    ),
    "UNAC": "UNAC Объединенная авиастроительная корпорация",
    "Об.авиастр.корп.": "UNAC Объединенная авиастроительная корпорация",
    "Об.авиастр.корп. UNAC": "UNAC Объединенная авиастроительная корпорация",
    # Т_ИИС → И_Т_ИИС: existing live Dzen merchants (2026-12-10).
    "SU26245RMFS9": "ОФЗ 26245 купон 59,84 до 26.09.2035 2 в год",
    "ОФЗ-ПД 26245 26/09/35 SU26245RMFS9": (
        "ОФЗ 26245 купон 59,84 до 26.09.2035 2 в год"
    ),
    "SU26252RMFS5": "ОФЗ 26252 купон 62,33 до 12.10.2033 2 в год",
    "ОФЗ-ПД 26252 12/10/2033 SU26252RMFS5": (
        "ОФЗ 26252 купон 62,33 до 12.10.2033 2 в год"
    ),
    "SU26253RMFS3": "ОФЗ 26253 купон 64,82 до 06.10.2038 2 в год",
    "ОФЗ-ПД 26253 06/10/2038 SU26253RMFS3": (
        "ОФЗ 26253 купон 64,82 до 06.10.2038 2 в год"
    ),
    "SU26254RMFS1": "ОФЗ 26254 купон 64,82 до 03.10.2040 2 в год",
    "ОФЗ-ПД 26254 03/10/2040 SU26254RMFS1": (
        "ОФЗ 26254 купон 64,82 до 03.10.2040 2 в год"
    ),
    # Т_ИИС merchants now live in Dzen (exact names, rechecked 2026-12-11).
    "JETL": "JETL",
    "Джетленд Холдинг": "JETL",
    "Джетленд Холдинг JETL": "JETL",
    "RU000A106UB7": "RU000A106UB7",
    "RU000A108405": "RU000A108405 Хромос",
    "RU000A109KX6": "RU000A109KX6 ВИС КС+3,25 до 22.09.2027 4 в год",
    "RU000A10B3Q2": (
        "RU000A10B3Q2 Биннофарм купон 15,62 до 05.03.2028 12 в год"
    ),
    "RU000A10B3S8": (
        "RU000A10B3S8 Аэрофьюэлз купон 61,71 до 19.03.2027 4 в год"
    ),
    "RU000A10B4J5": (
        "RU000A10B4J5 Полипласт купон 1,13$ до 11.03.2027 12 в год"
    ),
    "RU000A10B933": "RU000A10B933 SELG купон 19,11 до 25.09.2027 12 в год",
    "RU000A10B9Q9": "RU000A10B9Q9 GLRX купон 20,96 до 24.03.2028 12 в год",
    "RU000A10BFG2": (
        "RU000A10BFG2 Атомэнергопром купон 43,13 до 11.04.2030 4 в год"
    ),
    "RU000A10BPF3": "RU000A10BPF3 ТГК купон 53,6 до 23.05.2030 4 в год",
    "RU000A10BQV8": (
        "RU000A10BQV8 ИнвестКЦ купон 0,99$ до 19.06.2028 12 в год"
    ),
    "RU000A10BS76": "RU000A10BS76 WUSH купон 16,64 до 26.05.2028 12 в год",
    "RU000A10BU07": (
        "RU000A10BU07 Полипласт купон 1,06$ до 07.12.2027 12 в год"
    ),
    "RU000A10BW96": "RU000A10BW96 SMLT купон 19,73 до 06.06.2029 12 в год",
    "RU000A10CH11": (
        "RU000A10CH11 Полипласт купон 0,92$ до 07.02.2028 12 в год"
    ),
    "RU000A10CZA1": "RU000A10CZA1 SMLT",
    "RU000A10DHX9": "RU000A10DHX9 AQUA купон 12,95 до 03.11.2028 12 в год",
    "RU000A10DYG9": (
        "RU000A10DYG9 Атомэнергопром купон 37,77 до 18.06.2031 4 в год"
    ),
    "RU000A10DZU7": "RU000A10DZU7 А101 купон 13,97 до 16.12.2027 12 в год",
    "RU000A10ER66": "RU000A10ER66 PHOR купон 11,3 до 16.04.2029 12 в год",
    "RU000A10EST2": (
        "RU000A10EST2 ЭталонФинанс купон 16,44 до 25.03.2029 12 в год"
    ),
    "RU000A10EYX2": (
        "RU000A10EYX2 Мегафон купон КС+1,25 до 11.02.2029 12 в год"
    ),
    "RU000A10F7R7": (
        "RU000A10F7R7 Сбербанк купон 11,01 до 16.06.2029 12 в год"
    ),
    "RU000A10FG84": "RU000A10FG84 Алиум купон 14,38 до 07.06.2028 12 в год",
    "RU000A10FGU2": "RU000A10FGU2 WUSH купон 18,49 до 05.10.2029 12 в год",
    "RU000A10FGX6": (
        "RU000A10FGX6 АвтоФинансБанк купон 11,67 до 07.06.2029 12 в год"
    ),
    "RU000A10FMQ8": "RU000A10FMQ8 GLRX купон 16,03 до 21.12.2029 12 в год",
    "RU000A10FWR5": (
        "RU000A10FWR5 ИП ТБ купон 12,45 до 25.02.2059 12 в год"
    ),
    "RU000A10FZ16": (
        "RU000A10FZ16 ДелоПортс купон 14,01 до 12.08.2029 12 в год"
    ),
    "RU000A10FZF3": (
        "RU000A10FZF3 СФО ТБ купон 13,36 до 27.03.2035 12 в год"
    ),
    "RU000A10G270": "RU000A10G270 ПКБ купон 14,38 до 29.10.2029 12 в год",
    "RU000A10GN92": "RU000A10GN92 А7 купон 14,38 до 16.11.2028 12 в год",
    "RU000A10GR15": "RU000A10GR15 ВЭБ.РФ купон  до 04.06.2030 4 в год",
    "SIBN6P3": "SIBN6P3 SIBN купон 0,6$ до 19.08.2027 12 в год",
    "Газпром Нефть 006Р-03": "SIBN6P3 SIBN купон 0,6$ до 19.08.2027 12 в год",
    "Газпром Нефть 006Р-03 SIBN6P3": (
        "SIBN6P3 SIBN купон 0,6$ до 19.08.2027 12 в год"
    ),
    "SIBN6P4": "SIBN6P4 SIBN купон 5,96¥ до 19.02.2027 12 в год",
    "Газпром Нефть 006Р-04": "SIBN6P4 SIBN купон 5,96¥ до 19.02.2027 12 в год",
    "Газпром Нефть 006Р-04 SIBN6P4": (
        "SIBN6P4 SIBN купон 5,96¥ до 19.02.2027 12 в год"
    ),
}
# Holdings «Custom» / non-ISIN tickers that are still bonds (coupons, not dividends).
FORCE_BOND_TICKERS = frozenset({"SIBN6P2", "SIBN6P3", "SIBN6P4"})
COL_EXTERNAL_ACCRUAL = 12
HEADER_EXTERNAL_ACCRUAL = "Начисляется на другой счет"
CAT_COUPON = "Инвестиции / Купоны"
CAT_DIV = "Инвестиции / Дивиденды"
CAT_REDEEM = "Инвестиции / Погашение"
CAT_ASSET = "Инвестиции / Актив"
CAT_FEE = "Инвестиции / Комиссия"
CAT_TAX = "Госуслуги  / НДФЛ"

DRAW_RE = re.compile(
    r"\bDRAW\b|Амортизац|погашен\w*\s+основного\s+долга|частичн\w*\s+досрочн\w*\s+погашен",
    re.I,
)
INTR_RE = re.compile(r"\bINTR\b|купонн\w*\s+доход", re.I)
REDM_RE = re.compile(r"\bREDM\b|Погашение облигаций", re.I)
ISIN_RE = re.compile(r"\b((?:SU|RU)[A-Z0-9]{8,})\b")
TAG_RE = re.compile(r"#([A-Z0-9]{2,})")


def money(x) -> float:
    if x is None or x == "":
        return 0.0
    if isinstance(x, str):
        x = x.replace("\xa0", "").replace(" ", "").replace(",", ".")
    return round(float(x) + 1e-9, 2)


def num(x) -> float:
    """Parse a number without 2-decimal rounding (unit prices can be 1.236, 0.2852, …)."""
    if x is None or x == "":
        return 0.0
    if isinstance(x, str):
        x = x.replace("\xa0", "").replace(" ", "").replace(",", ".")
    return float(x)


def trade_body(price, qty, nkd=0.0) -> float:
    """Snowball trade body: full-precision price×qty (+ NKD×qty), round once at the end."""
    return money(num(price) * num(qty) + num(nkd) * num(qty))


def parse_csv_date(s: str) -> datetime:
    return datetime.strptime(s[:19], "%Y-%m-%d %H:%M:%S")


def parse_api_date(s: str) -> datetime:
    return datetime.fromisoformat(s).replace(tzinfo=None)


def load_api_transactions(api_cache: Path) -> dict[str, list[dict]]:
    """Load Snowball MCP dumps; bucket each tx by its own ``type``.

    Pages can mix types (e.g. Dividend page ending with a STOCK_AS_DIVIDEND
    Buy). Using only ``txs[0]["type"]`` for the whole page mis-classifies those
    rows (Сбер_421C6YE: ETF buy qty=8 booked as an 8 ₽ coupon).
    """
    by_type: dict[str, list[dict]] = defaultdict(list)
    seen: set[str] = set()
    for path in sorted(glob.glob(str(api_cache / "*.txt"))):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(data, dict):
            continue
        for t in data.get("transactions") or []:
            if not isinstance(t, dict):
                continue
            typ = t.get("type")
            if not typ:
                continue
            key = json.dumps(t, sort_keys=True, ensure_ascii=False)
            if key in seen:
                continue
            seen.add(key)
            by_type[typ].append(t)
    return by_type


def load_csv_rows(csv_path: Path) -> list[dict]:
    with csv_path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def load_holdings(
    holdings_path: Path | None,
) -> tuple[dict[str, str], dict[str, str], dict[str, str]]:
    """Return (assetType, name, bondMaturityDate YYYY-MM-DD) maps by ticker."""
    asset: dict[str, str] = {}
    names: dict[str, str] = {}
    maturity: dict[str, str] = {}
    if not holdings_path or not holdings_path.exists():
        return asset, names, maturity
    data = json.load(open(holdings_path, encoding="utf-8"))
    for h in data.get("holdings") or []:
        ticker = h.get("ticker")
        if not ticker:
            continue
        asset[ticker] = h.get("assetType") or ""
        names[ticker] = h.get("name") or ticker
        mat = h.get("bondMaturityDate") or ""
        if mat:
            maturity[ticker] = str(mat)[:10]
    return asset, names, maturity


def load_dzen_payee_hints(dzen_backup: Path | None, account: str) -> dict[str, Counter]:
    hints: dict[str, Counter] = defaultdict(Counter)
    if not dzen_backup or not dzen_backup.exists():
        return hints
    data = json.load(open(dzen_backup, encoding="utf-8"))
    for t in data.get("transactions") or []:
        if account not in (t.get("account"), t.get("incomeAccount"), t.get("outcomeAccount")):
            continue
        payee = (t.get("payee") or "").strip()
        if not payee:
            continue
        comment = t.get("comment") or ""
        for tag in TAG_RE.findall(comment):
            hints[tag][payee] += 1
        for isin in ISIN_RE.findall(comment):
            hints[isin][payee] += 1
    return hints


def clean_note(note: str) -> str:
    if not note:
        return ""
    return note.replace("@*@", '"').replace("\t", " ").strip()


def trade_comment(note: str | None, ticker: str | None = None) -> str | None:
    """Dzen comment body before ``#Assets`` tags (buy/sell/fee).

    Prefer Snowball Примечание. Do **not** fall back to the bare ticker — tags
    already identify the instrument, and stuffing the ticker occupied the slot
    where the note should appear after tags.
    ``ticker`` is accepted for call-site clarity but unused.
    """
    del ticker  # reserved; tags carry the instrument id
    n = clean_note(note or "")
    return n or None


def do_not_load_kind(note: str | None) -> str | None:
    """Classify Snowball notes that must not load as normal Buy/Sell P&L."""
    n = clean_note(note or "")
    if not n or not DO_NOT_LOAD_NOTE_RE.search(n):
        return None
    if re.search(r"корректировк", n, re.I):
        return "BALANCE_ADJ"
    if re.search(r"перевод\s+денег", n, re.I):
        return "CASH_XFER"
    # «Перевод активов», «Перевод в Сбер», … — not market P&L.
    return "ASSET_XFER"


def flag_do_not_load(row: dict, kind: str, note: str | None = None) -> dict:
    """Mark a prepare-xlsx row for load skip (orange + Проверка column)."""
    label = {
        "BALANCE_ADJ": "BALANCE_ADJ",
        "CASH_XFER": "CASH_XFER",
        "ASSET_XFER": "ASSET_XFER",
    }.get(kind, kind or "EXCLUDE")
    row["check"] = f"DO_NOT_LOAD|{label}"
    prefix = f"[DO_NOT_LOAD|{label}]"
    comment = (row.get("comment") or "").strip()
    note_s = clean_note(note or "")
    if note_s and note_s not in comment:
        comment = f"{note_s}. {comment}".strip(" .")
    if not comment.startswith("[DO_NOT_LOAD"):
        comment = f"{prefix} {comment}".strip()
    row["comment"] = comment
    return row


def normalize_tag_prefix(tags: str) -> str:
    """Keep a single ``#Assets …`` run (drop accidental duplicated tag blocks)."""
    parts = (tags or "").split()
    if not parts or not parts[0].startswith("#"):
        return (tags or "").strip()
    out: list[str] = []
    assets_seen = 0
    for p in parts:
        if p == "#Assets":
            assets_seen += 1
            if assets_seen > 1:
                break
        out.append(p)
    return " ".join(out)


def load_counterparty_tags(path: Path | None) -> dict[str, str]:
    """Parse ``snowball-dzen-counterparty-tags.md`` → counterparty title → tag prefix."""
    out: dict[str, str] = {}
    if not path or not path.exists():
        return out
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("| `#"):
            continue
        parts = [c.strip() for c in line.strip("|").split("|")]
        if len(parts) < 3:
            continue
        tags = normalize_tag_prefix(parts[0].strip("`"))
        counterparty = parts[2]
        if not (tags.startswith("#") and counterparty):
            continue
        # Prefer a clean/shorter prefix when the same merchant appears twice.
        prev = out.get(counterparty)
        if prev is None or len(tags) < len(prev) or (
            "#Assets" in prev[1:] and "#Assets" not in tags[1:]
        ):
            out[counterparty] = tags
    return out


def derive_instrument_tags(
    ticker: str,
    *,
    asset: dict[str, str],
    hname: dict[str, str],
    payee: str = "",
) -> str:
    """Build ``#Assets #Class #Issuer #Instrument`` when no durable map row exists."""
    if not ticker and not payee:
        return ""
    tick = ticker or ""
    if not tick:
        m = ISIN_RE.search(payee or "")
        if m:
            tick = m.group(1)
        else:
            return ""
    at = asset.get(tick) or ""
    if at == "ETF" or (not at and "ETF" in (hname.get(tick) or "")):
        klass = "ETF"
    elif at == "Stock" or (tick.isalpha() and len(tick) <= 6 and not is_bond(tick, asset)):
        klass = "Stocks"
    elif is_bond(tick, asset) or at == "Bond":
        klass = "Bonds"
    else:
        klass = "Bonds" if tick.startswith(("RU", "SU")) else "Stocks"
    issuer = ""
    # Prefer camel/latin issuer token from payee (e.g. ALRS in «RU000… ALRS купон…»).
    for tok in re.split(r"[\s,;/]+", (payee or "").strip()):
        if tok == tick:
            continue
        if re.fullmatch(r"[A-Za-zА-Яа-яЁё]{2,20}", tok) and tok.lower() not in {
            "купон",
            "до",
            "в",
            "год",
            "шт",
        }:
            issuer = tok
            break
    if not issuer and tick.startswith("SU"):
        issuer = "ОФЗ"
    if klass == "ETF":
        return f"#Assets #ETF #{tick}"
    if issuer:
        return f"#Assets #{klass} #{issuer} #{tick}"
    return f"#Assets #{klass} #{tick}"


def tags_for_payee(
    payee: str,
    ticker: str,
    *,
    asset: dict[str, str],
    hname: dict[str, str],
    tag_by_payee: dict[str, str],
) -> str:
    if payee and payee in tag_by_payee:
        return normalize_tag_prefix(tag_by_payee[payee])
    # Shared stock merchant: prefer ticker-specific row when present.
    if ticker:
        for cp, tags in tag_by_payee.items():
            tags = normalize_tag_prefix(tags)
            if tags.endswith(f"#{ticker}") or f"#{ticker}" in tags.split():
                if ticker in cp or cp == payee:
                    return tags
        # Exact instrument tag ending
        for cp, tags in tag_by_payee.items():
            tags = normalize_tag_prefix(tags)
            parts = tags.split()
            if parts and parts[-1] == f"#{ticker}":
                return tags
    return derive_instrument_tags(ticker, asset=asset, hname=hname, payee=payee or "")


def prefix_comment_tags(tags: str, comment: str | None) -> str | None:
    """Ensure investment tags are the leading tokens of the comment."""
    c = (comment or "").strip()
    tags = (tags or "").strip()
    if not tags:
        return c or None
    if c.startswith("#Assets") or c.startswith(tags):
        # Already tagged — keep if prefix matches; else replace leading # run.
        if c.startswith(tags):
            return c
        # Strip existing leading hashtags and re-apply canonical tags.
        rest = c
        while rest.startswith("#"):
            parts = rest.split(None, 1)
            rest = parts[1] if len(parts) > 1 else ""
        return f"{tags} {rest}".strip() if rest else tags
    return f"{tags} {c}".strip() if c else tags


INVEST_CATS = {CAT_ASSET, CAT_FEE, CAT_COUPON, CAT_DIV, CAT_REDEEM, CAT_TAX}


def apply_invest_comment_tags(
    rows: list[dict],
    *,
    asset: dict[str, str],
    hname: dict[str, str],
    tag_by_payee: dict[str, str],
) -> None:
    """Prefix ``#Assets …`` on buy/sell/coupon/redeem/fee/ndfl/div comments."""
    for row in rows:
        cat = row.get("cat")
        if cat not in INVEST_CATS:
            continue
        payee = row.get("payee") or ""
        comment = row.get("comment") or ""
        tick = ""
        m = ISIN_RE.search(payee) or ISIN_RE.search(comment)
        if m:
            tick = m.group(1)
        elif comment and re.fullmatch(r"[A-Z]{2,6}", comment.strip()):
            tick = comment.strip()
        elif payee:
            # bare ticker payees (SBRB) or leading token
            tok = payee.split()[0]
            if re.fullmatch(r"[A-Z]{2,6}", tok) or ISIN_RE.fullmatch(tok):
                tick = tok
        tags = tags_for_payee(
            payee, tick, asset=asset, hname=hname, tag_by_payee=tag_by_payee
        )
        if not tags and tick:
            tags = derive_instrument_tags(tick, asset=asset, hname=hname, payee=payee)
        if tags:
            row["comment"] = prefix_comment_tags(tags, row.get("comment"))


def _remember_note(
    notes: dict[tuple[str, str, float], str],
    notes_by_dt: dict[tuple[str, str], list[str]],
    d: str,
    sym: str,
    note: str,
    *amounts: float,
) -> None:
    """Index Snowball Note by (date, symbol, amount) and by (date, symbol)."""
    if not (note and sym):
        return
    for amt in amounts:
        notes[(d, sym, money(amt))] = note
    bucket = notes_by_dt.setdefault((d, sym), [])
    if note not in bucket:
        bucket.append(note)


def index_csv(rows: list[dict]) -> dict:
    notes: dict[tuple[str, str, float], str] = {}
    # Fallback when API price/qty does not line up with CSV keys (still one Note/day).
    notes_by_dt: dict[tuple[str, str], list[str]] = {}
    amort_keys: set[tuple[str, str, float]] = set()
    repay_keys: set[tuple[str, str, float]] = set()
    # Sell lots keyed by money-rounded (date, ticker, price, qty) for API matching.
    # Each entry is (gross price×qty, nkd×qty) with full-precision unit prices.
    sell_lots: dict[tuple[str, str, float, float], list[tuple[float, float]]] = defaultdict(list)
    # Snowball «Прочее начисление» / РЕПО (CSV OTHER_INCOME or Dividend+Note).
    repo_keys: set[tuple[str, str]] = set()
    # Free shares from dividend: API often labels these Buy; must not debit Актив.
    stock_div_keys: set[tuple[str, str, float]] = set()
    # (date, EVENT, symbol, qty) → (kind, note) for asset/cash transfers & balance adj.
    exclude_keys: dict[tuple[str, str, str, float], tuple[str, str]] = {}
    by_event: dict[str, list[dict]] = defaultdict(list)
    for r in rows:
        event = r["Event"]
        by_event[event].append(r)
        d = r["Date"][:10]
        sym = r.get("Symbol") or ""
        price = money(r.get("Price"))
        qty = money(r.get("Quantity"))
        note = clean_note(r.get("Note") or "")
        kind = do_not_load_kind(note)
        if kind:
            amt = money(price * qty) if price and qty and event not in (
                "CASH_IN",
                "CASH_OUT",
                "CASH_GAIN",
                "CASH_EXPENSE",
            ) else qty
            # Cash CSV often stores amount in Quantity with Price=1.
            if event in ("CASH_IN", "CASH_OUT", "CASH_GAIN", "CASH_EXPENSE"):
                amt = money(price * qty) if price and abs(price - 1) > 1e-9 else qty
            exclude_keys[(d, event, sym, money(qty))] = (kind, note)
            exclude_keys[(d, event, sym, money(amt))] = (kind, note)
            if note:
                _remember_note(notes, notes_by_dt, d, sym, note, price, qty, amt)
        if sym and re.search(r"РЕПО", note or "", re.I) and event in ("OTHER_INCOME", "DIVIDEND"):
            repo_keys.add((d, sym))
        # Buy/Sell notes (incl. non-transfer) → trade comment after tags.
        if note and sym and event in ("BUY", "SELL"):
            _remember_note(notes, notes_by_dt, d, sym, note, price, qty)
        # Only corporate-action notes (skip OTHER_INCOME / Dividend rows that are РЕПО).
        if (
            note
            and sym
            and event in ("DIVIDEND", "AMORTISATION", "REPAYMENT")
            and not re.search(r"РЕПО", note, re.I)
        ):
            # Dividend/amort CSV: Quantity is cash total, Price is per unit.
            _remember_note(notes, notes_by_dt, d, sym, note, price, qty)
        if event == "AMORTISATION" and sym:
            amort_keys.add((d, sym, price))
            amort_keys.add((d, sym, qty))
        if event == "REPAYMENT" and sym:
            repay_keys.add((d, sym, price))
            repay_keys.add((d, sym, money(price * qty) if price and qty else qty))
        if event == "STOCK_AS_DIVIDEND" and sym:
            stock_div_keys.add((d, sym, qty))
            stock_div_keys.add((d, sym, price))
            stock_div_keys.add((d, sym, money(price * qty) if price and qty else qty))
        if event == "SELL" and sym:
            p_raw = num(r.get("Price"))
            q_raw = num(r.get("Quantity"))
            n_raw = num(r.get("NKD"))
            sell_lots[(d, sym, money(p_raw), money(q_raw))].append(
                (money(p_raw * q_raw), money(n_raw * q_raw) if n_raw else 0.0)
            )
    return {
        "notes": notes,
        "notes_by_dt": notes_by_dt,
        "amort_keys": amort_keys,
        "repay_keys": repay_keys,
        "sell_lots": sell_lots,
        "repo_keys": repo_keys,
        "stock_div_keys": stock_div_keys,
        "exclude_keys": exclude_keys,
        "by_event": by_event,
    }


def is_stock_as_dividend_buy(t: dict) -> bool:
    """Snowball UI «Выплата в виде акций» / STOCK_AS_DIVIDEND.

    API still types these as ``Buy``, but the UI card puts the valuation in
    «Начисления» (accruals), not Buy. C6YE signature: commission 0 and
    ``profit == totalAmount`` (free-share valuation).
    """
    commission = money(t.get("commission"))
    total = money(t.get("totalAmount"))
    if commission != 0 or total <= 0:
        return False
    profit = t.get("profit")
    if profit is None:
        return False
    return abs(money(profit) - total) < 0.015


def is_face_maturity(ticker: str, price: float, commission: float, asset: dict[str, str]) -> bool:
    """Bond redemption at par often arrives as Sell @ 1000 with zero commission."""
    return is_bond(ticker, asset) and abs(price - 1000.0) < 1e-9 and commission == 0


def is_bond_maturity_sell(
    ticker: str,
    price: float,
    commission: float,
    asset: dict[str, str],
    trade_date: str,
    maturity: dict[str, str] | None = None,
) -> bool:
    """True when an API Sell is bond redemption (par or post-maturity settlement).

    Snowball UI «Погашение» / CSV REPAYMENT can arrive as Sell with non-1000 price
    (e.g. USD-denominated ALRS RU000A10BJ02 @ 7499.95). Face@1000 still covered;
    otherwise match holdings bondMaturityDate within a few days of the trade.
    """
    if not is_bond(ticker, asset) or commission != 0:
        return False
    if is_face_maturity(ticker, price, commission, asset):
        return True
    mat = (maturity or {}).get(ticker) or ""
    if not mat or not trade_date:
        return False
    try:
        d0 = datetime.strptime(trade_date[:10], "%Y-%m-%d").date()
        d1 = datetime.strptime(mat[:10], "%Y-%m-%d").date()
    except ValueError:
        return False
    # Settlement can lag maturity by a few sessions (BJ02 mat 2026-04-24, cash 04-27).
    return abs((d0 - d1).days) <= 7


def is_bond(ticker: str, asset: dict[str, str]) -> bool:
    if not ticker:
        return False
    if ticker in FORCE_BOND_TICKERS:
        return True
    at = asset.get(ticker) or ""
    # Trust holdings assetType over ISIN shape (ETF/Stock ISINs also start RU000).
    if at in ("ETF", "Stock", "Token", "Currency", "Crypto"):
        return False
    if at == "Bond":
        return True
    return ticker.startswith("SU") or ticker.startswith("RU000")


def spr_hits(ticker: str, names: list[str]) -> list[str]:
    if len(ticker) <= 4:
        hits = []
        for name in names:
            if ticker in re.split(r"[\s,;/]+", name):
                hits.append(name)
        return hits
    return [n for n in names if ticker in n]


def other_tokens(name: str, ticker: str) -> list[str]:
    bad = []
    for tok in re.split(r"[\s,;/]+", name.strip()):
        if tok == ticker:
            continue
        if re.fullmatch(r"[A-Z]{1,6}", tok) or re.fullmatch(r"(?:SU|RU)[A-Z0-9]{6,}", tok):
            bad.append(tok)
    return bad


def pick_spr_hit(ticker: str, spr_names: list[str]) -> str | None:
    """Best existing directory entry for a ticker/ISIN, or None."""
    if not ticker:
        return None
    hits = spr_hits(ticker, spr_names)
    clean = [h for h in hits if not other_tokens(h, ticker)]
    pool = clean or hits
    if len(pool) == 1:
        return pool[0]
    if len(pool) > 1:
        descriptive = [h for h in pool if h.strip() != ticker]
        if len(descriptive) == 1:
            return descriptive[0]
        if descriptive:
            return sorted(descriptive, key=lambda s: (-len(s), s))[0]
        return ticker
    return None


def _strong_tokens(text: str) -> list[str]:
    """ISINs and short Latin tickers used for directory keyword match."""
    out: list[str] = []
    for tok in re.split(r"[\s,;/]+", (text or "").strip()):
        if not tok:
            continue
        if ISIN_RE.fullmatch(tok) or re.fullmatch(r"[A-Z]{2,6}", tok):
            out.append(tok)
    return out


def match_directory(candidate: str, spr_names: list[str]) -> str | None:
    """Prefer an existing «Контрагенты» value: exact, then keyword/substring max."""
    if not candidate:
        return None
    for n in spr_names:
        if n == candidate:
            return n
    folded = {n.casefold(): n for n in spr_names}
    hit = folded.get(candidate.casefold())
    if hit:
        return hit

    strong = _strong_tokens(candidate)
    best: str | None = None
    best_score = 0
    for n in spr_names:
        score = 0
        if candidate in n:
            score = max(score, len(candidate) + len(n))
        elif n in candidate and len(n) >= 8:
            # Avoid short directory fragments hijacking a longer mapped name.
            score = max(score, len(n))
        if strong:
            n_toks = set(re.split(r"[\s,;/]+", n))
            for tok in strong:
                if tok in n_toks or (len(tok) > 4 and tok in n):
                    score = max(score, len(n) + (1000 if ISIN_RE.fullmatch(tok) else 100))
        if score > best_score:
            best_score = score
            best = n
    return best if best_score > 0 else None


def raw_ops_payee(
    ticker: str,
    dzen_payee: dict[str, Counter],
    hname: dict[str, str],
) -> str:
    """Ops-side name before fixed map / directory preference."""
    if not ticker:
        return ""
    hist = dzen_payee.get(ticker)
    if hist:
        return hist.most_common(1)[0][0]
    nm = hname.get(ticker)
    if nm and ticker not in nm:
        return f"{nm} {ticker}".strip()
    return (nm or ticker or "").strip()


def resolve_counterparty(
    ops_name: str,
    spr_names: list[str],
    ticker: str = "",
) -> tuple[str, bool]:
    """Fixed map → directory match → mapped/new name.

    Returns (final_name, is_new) where is_new means the name was not found in
    Справочники!Контрагенты (yellow-highlight + missing list).
    """
    ops = (ops_name or "").strip()
    tick = (ticker or "").strip()
    mapped = COUNTERPARTY_MAP.get(ops)
    if mapped is None and tick:
        mapped = COUNTERPARTY_MAP.get(tick)
    # Also map by ISIN token inside ops/holdings title (e.g. «… RU000A1006B5»).
    if mapped is None:
        for src in (ops, tick):
            m = ISIN_RE.search(src or "")
            if m and m.group(1) in COUNTERPARTY_MAP:
                mapped = COUNTERPARTY_MAP[m.group(1)]
                break
            if m:
                # Prefer bare ISIN when that is Margo's directory name.
                mapped = m.group(1)
                break
    candidate = mapped if mapped is not None else ops

    hit = match_directory(candidate, spr_names) if candidate else None
    if not hit and tick:
        hit = pick_spr_hit(tick, spr_names)
    # When «должна быть как» / map produced a target, never fall back to the
    # unmapped ops label in Справочники (that is what ignored Margo's names).
    if not hit and mapped is None and ops and ops != candidate:
        hit = match_directory(ops, spr_names)

    def _hit_has_instrument_code(name: str, code: str) -> bool:
        """Reject АЗС/shop names (e.g. «Татнефть») for ticker TATNP / MAGN vs MAGNIT."""
        if not code or not name:
            return False
        if code in _strong_tokens(name):
            return True
        # Whole-token only (avoid MAGN ⊂ MAGNIT).
        return bool(re.search(rf"(?<![A-Za-z0-9]){re.escape(code)}(?![A-Za-z0-9])", name))

    instrument_code = tick if (
        tick and (ISIN_RE.fullmatch(tick) or re.fullmatch(r"[A-Z]{2,6}", tick))
    ) else None

    if hit and instrument_code and not _hit_has_instrument_code(hit, instrument_code):
        # Prefer a ticker/ISIN directory row; otherwise treat as missing merchant.
        hit = pick_spr_hit(instrument_code, spr_names)
        if hit and not _hit_has_instrument_code(hit, instrument_code):
            hit = None

    if hit:
        # If map asked for an ISIN / ticker target, do not accept a directory hit
        # that drops it (e.g. «Мясничий» vs «RU000A1006B5», or «…MOEX…» vs «SBMX»).
        if mapped is not None:
            want_isin = ISIN_RE.search(mapped)
            if want_isin and want_isin.group(1) not in hit:
                return mapped, mapped not in set(spr_names)
            want_tick = re.fullmatch(r"[A-Z]{2,6}", mapped.strip())
            if want_tick and want_tick.group(0) not in _strong_tokens(hit) and mapped not in hit:
                return mapped, mapped not in set(spr_names)
        return hit, False
    if not candidate:
        return "", False
    # Keep an explicit map target even when the template directory is stale.
    if mapped is not None:
        return mapped, mapped not in set(spr_names)
    # Prefer bare ticker/ISIN as the proposed name when Russian holdings title
    # would otherwise invent a gas-station merchant.
    if instrument_code and instrument_code not in candidate:
        return instrument_code, True
    return candidate, candidate not in set(spr_names)


def payee_for(
    ticker: str,
    spr_names: list[str],
    dzen_payee: dict[str, Counter],
    hname: dict[str, str],
    new_payees: set[str] | None = None,
) -> str:
    raw = raw_ops_payee(ticker, dzen_payee, hname) if ticker else ""
    # Bare ticker rows (sells/fees) also go through the map.
    ops = raw or ticker or ""
    name, is_new = resolve_counterparty(ops, spr_names, ticker=ticker or "")
    if is_new and name and new_payees is not None:
        new_payees.add(name)
    return name


def bind_payee(
    ops_name: str,
    spr_names: list[str],
    new_payees: set[str],
    ticker: str = "",
) -> str:
    """Resolve an explicit ops payee (e.g. FFR / bare ticker) via map + directory."""
    name, is_new = resolve_counterparty(ops_name, spr_names, ticker=ticker)
    if is_new and name:
        new_payees.add(name)
    return name


def shares_of(price: float, qty: float) -> float | None:
    if price <= 0 or qty <= 0:
        return None
    n = round(qty / price)
    if n <= 0:
        return None
    if abs(n * price - qty) <= max(0.05, 0.002 * qty):
        return float(n)
    return None


def classify_payout_gap(qty: float, profit: float, commission: float = 0.0) -> tuple[str | None, float]:
    """Split quantity−profit on a Dividend row into NDFL vs commission.

    Russian NDFL on securities is withheld in whole rubles. A kopeck-level
    gap (often equal to Snowball's commission field) is broker commission /
    rounding, not tax.
    """
    raw = money(qty - profit) if qty > profit else 0.0
    if raw < 0.01:
        return None, 0.0
    if abs(raw - round(raw)) < 1e-9 and raw >= 1.0:
        return CAT_TAX, raw
    # Prefer explicit commission when it explains the gap.
    if commission > 0 and abs(raw - money(commission)) < 0.005:
        return CAT_FEE, money(commission)
    return CAT_FEE, raw


def dividend_income_amount(
    *,
    ticker: str,
    qty: float,
    profit: float,
    external: dict[str, str] | None = None,
) -> tuple[float, str | None]:
    """Pick Дивиденды/Купоны amount and optional external cash account.

    Snowball UI «Начисления» / «Всего получено» = API ``quantity`` (gross).
    Withheld NDFL is a separate Расход (``quantity − profit``). Booking net
    ``profit`` here understated coupons+div vs UI (e.g. 42884.86 vs 48150.86).

    «Начисляется на другой счёт»: still book gross, then transfer net ``profit``
    to ``external[ticker]``.
    """
    dest = (external or DIVIDEND_EXTERNAL).get(ticker)
    gross = qty if qty > 0 else profit
    return gross, dest


def is_repo_other_accrual(
    *,
    date: str,
    ticker: str,
    price: float,
    qty: float,
    total: float,
    profit: float,
    commission: float,
    note: str,
    repo_keys: set[tuple[str, str]],
) -> bool:
    """Snowball «Прочее начисление» / РЕПО (API still types these as Dividend)."""
    if (date, ticker) in repo_keys:
        return True
    if re.search(r"РЕПО", note or "", re.I):
        return True
    if price == 0 and total == 0:
        # Cash-denominated Dividend/coupon rows (qty = «Всего получено»).
        # qty≈profit → untaxed coupon/div; qty>profit with whole-ruble gap → taxed
        # dividend/coupon. Neither is РЕПО — real РЕПО is keyed via CSV Note /
        # OTHER_INCOME (repo_keys) or an explicit «РЕПО» note above.
        if qty > 0 and profit > 0:
            return False
        return True
    # After CSV cutoff: tiny totalAmount + commission crumbs, profit ≈ qty − commission.
    if (
        commission > 0
        and profit > 0
        and qty > 0
        and abs(qty - commission - profit) < 0.015
        and total > 0
        and total <= max(0.05, commission * 3)
    ):
        return True
    return False


def note_for(csv_idx: dict, date: str, ticker: str, price: float, qty: float) -> str:
    """Resolve Snowball Примечание for an API op.

    Prefer exact (date, ticker, price|qty) keys; if API cash price/qty does not
    line up with CSV, fall back to the unique Note for (date, ticker).
    Never invent text here — empty means tags-only comment.
    """
    notes = csv_idx["notes"]
    for key in (
        (date, ticker, money(price)),
        (date, ticker, money(qty)),
        (date, ticker, price),
        (date, ticker, qty),
    ):
        if key in notes:
            return notes[key]
    alts = csv_idx.get("notes_by_dt", {}).get((date, ticker)) or []
    if len(alts) == 1:
        return alts[0]
    return ""


def classify_bond_income(
    *,
    date: str,
    ticker: str,
    price: float,
    qty: float,
    note: str,
    csv_idx: dict,
    sibling_prices: list[float],
    sibling_qtys: list[float] | None = None,
) -> str:
    """Return CAT_REDEEM or CAT_COUPON for a bond cash credit.

    Same-day dual Dividend rows (coupon + amort): when per-share ``price`` is
    set, the larger price is amortisation. Cash-denominated API rows often have
    ``price=0`` and put cash in ``quantity`` — then the larger qty is amort
    (Snowball UI «Амортизация» → Dzen Погашение).
    """
    if (date, ticker, price) in csv_idx["amort_keys"] or (date, ticker, qty) in csv_idx["amort_keys"]:
        return CAT_REDEEM
    if DRAW_RE.search(note or ""):
        return CAT_REDEEM
    if REDM_RE.search(note or ""):
        return CAT_REDEEM
    if INTR_RE.search(note or ""):
        return CAT_COUPON
    # Same calendar day, same bond, multiple Dividend rows: larger per-share = amort.
    if sibling_prices and len(sibling_prices) >= 2:
        hi = max(sibling_prices)
        lo = min(sibling_prices)
        if hi > 0 and hi > lo * 1.5:
            if abs(price - hi) < 1e-6:
                return CAT_REDEEM
            if abs(price - lo) < 1e-6:
                return CAT_COUPON
        # Cash-denominated duals (all prices 0): larger cash qty = amort.
        qtys = sibling_qtys or []
        if hi == 0 and len(qtys) >= 2:
            q_hi = max(qtys)
            q_lo = min(qtys)
            if q_hi > q_lo * 1.5:
                if abs(qty - q_hi) < 1e-6:
                    return CAT_REDEEM
                if abs(qty - q_lo) < 1e-6:
                    return CAT_COUPON
    return CAT_COUPON


def synthetic_draw_comment(payee: str, price: float, fix_date: str | None = None) -> str:
    """Legacy DRAW body — kept for callers/tests; export must not invent this.

    Prefer Snowball Note via ``dividend_comment`` / ``trade_comment``.
    """
    del payee  # call-site compat; tags carry the instrument
    fix = f" Дата фиксации реестра: {fix_date}." if fix_date else ""
    return (
        f"Тип КД: DRAW Частичное досрочное погашение основного долга."
        f"{fix} Размер выплаты на 1 цб (в руб.) - {price:.2f}"
    )


def dividend_comment(ticker: str, price: float, qty: float, profit: float, note: str, cat: str, payee: str) -> str | None:
    """Coupon/div/amort comment body before tags = Snowball Note only.

    Never invent «Выплата на 1 цб…» / DRAW text from price/qty/profit — tags
    already identify the instrument; empty Note → tags-only comment.
    """
    del ticker, price, qty, profit, cat, payee  # amounts/class live in columns
    n = clean_note(note or "")
    return n or None


def restore_dropdowns(template: Path, out: Path) -> None:
    with zipfile.ZipFile(template) as z:
        orig = z.read("xl/worksheets/sheet1.xml").decode("utf-8")
    start = orig.find("<extLst>")
    end = orig.find("</extLst>")
    if start < 0 or end < 0:
        return
    ext = orig[start : end + len("</extLst>")]
    buf = io.BytesIO()
    with zipfile.ZipFile(out, "r") as zin, zipfile.ZipFile(buf, "w", compression=zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "xl/worksheets/sheet1.xml":
                text = data.decode("utf-8")
                text = text.replace(
                    '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">',
                    '<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" '
                    'xmlns:xr="http://schemas.microsoft.com/office/spreadsheetml/2014/revision">',
                    1,
                )
                if "<extLst>" not in text:
                    text = text.replace("</worksheet>", ext + "</worksheet>", 1)
                data = text.encode("utf-8")
            zout.writestr(item, data)
    out.write_bytes(buf.getvalue())


def build_rows(
    *,
    by_type: dict[str, list[dict]],
    csv_idx: dict,
    asset: dict[str, str],
    hname: dict[str, str],
    spr_names: list[str],
    dzen_payee: dict[str, Counter],
    maturity: dict[str, str] | None = None,
    tag_by_payee: dict[str, str] | None = None,
) -> tuple[list[dict], set[str]]:
    groups: list[tuple[datetime, int, str, list[dict]]] = []
    new_payees: set[str] = set()
    maturity = maturity or {}
    tag_by_payee = tag_by_payee or {}
    stock_div_keys: set[tuple[str, str, float]] = set(csv_idx.get("stock_div_keys") or ())
    exclude_keys: dict[tuple[str, str, str, float], tuple[str, str]] = dict(
        csv_idx.get("exclude_keys") or {}
    )

    def add_group(date: datetime, rank: int, ticker: str, rows: list[dict]) -> None:
        groups.append((date, rank, ticker or "", rows))

    def who_for(ticker: str) -> str:
        return payee_for(ticker, spr_names, dzen_payee, hname, new_payees)

    def lookup_exclude(
        date_s: str, event: str, symbol: str, *amounts: float
    ) -> tuple[str, str] | None:
        for amt in amounts:
            hit = exclude_keys.get((date_s, event, symbol, money(amt)))
            if hit:
                return hit
        return None

    # Precompute sibling bond dividend (price, qty) by day for amort vs coupon.
    bond_day_siblings: dict[tuple[str, str], list[tuple[float, float]]] = defaultdict(list)
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        if not is_bond(ticker, asset):
            continue
        d = str(t["date"])[:10]
        bond_day_siblings[(d, ticker)].append(
            (money(t.get("price")), money(t.get("quantity")))
        )

    # --- Dividends / coupons / amortisation / РЕПО other-accrual ---
    api_repo_emitted: set[tuple[str, str]] = set()
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        price = money(t.get("price"))
        qty = money(t.get("quantity"))
        total = money(t.get("totalAmount"))
        profit = money(t.get("profit"))
        commission = money(t.get("commission"))
        who = who_for(ticker)
        note = note_for(csv_idx, d, ticker, price, qty)

        if is_repo_other_accrual(
            date=d,
            ticker=ticker,
            price=price,
            qty=qty,
            total=total,
            profit=profit,
            commission=commission,
            note=note,
            repo_keys=csv_idx.get("repo_keys") or set(),
        ):
            amt = profit if profit > 0 else (qty if qty > 0 else total)
            if amt <= 0:
                continue
            rows = [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": CAT_ASSET,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": who,
                    "comment": "РЕПО",
                }
            ]
            if commission >= 0.01:
                rows.append(
                    {
                        "date": date,
                        "type": "Расход",
                        "cat": CAT_FEE,
                        "debit": ACCOUNT,
                        "credit": None,
                        "amount": commission,
                        "amount_in": None,
                        "payee": who
                        or bind_payee(ticker or "FFR", spr_names, new_payees, ticker=ticker),
                        "comment": f"Комиссия РЕПО {ticker}".strip(),
                    }
                )
            add_group(date, 0, ticker, rows)
            api_repo_emitted.add((d, ticker))
            continue

        if profit <= 0:
            if total > 0:
                profit = total
            else:
                continue

        n = shares_of(price, qty)
        gap_cat, gap_amt = (None, 0.0)
        # Per-share payouts (price>0, shares known) or cash-denominated rows
        # (price==0: qty=gross, profit=net) → split qty−profit into НДФЛ/fee.
        if qty > profit and (n is not None or price == 0):
            gap_cat, gap_amt = classify_payout_gap(qty, profit, commission)
        if is_bond(ticker, asset):
            sibs = bond_day_siblings.get((d, ticker), [])
            cat = classify_bond_income(
                date=d,
                ticker=ticker,
                price=price,
                qty=qty,
                note=note,
                csv_idx=csv_idx,
                sibling_prices=[p for p, _ in sibs],
                sibling_qtys=[q for _, q in sibs],
            )
        else:
            cat = CAT_DIV
        income_amt, payout_dest = dividend_income_amount(
            ticker=ticker, qty=qty, profit=profit
        )
        comment = dividend_comment(ticker, price, qty, profit, note, cat, who)
        # Dec broker CSV DoNotAdjustCash is unreliable; UI dotted / «на другой счёт»
        # proxy = API quantity > profit (net left the invest account).
        external_accrual = qty > profit + 0.005
        rows = [
            {
                "date": date,
                "type": "Доход",
                "cat": cat,
                "debit": None,
                "credit": ACCOUNT,
                "amount": income_amt,
                "amount_in": None,
                "payee": who,
                "comment": comment,
                "external_accrual": external_accrual,
            }
        ]
        if gap_cat and gap_amt >= 0.01:
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": gap_cat,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": gap_amt,
                    "amount_in": None,
                    "payee": who
                    if gap_cat == CAT_TAX
                    else (
                        who
                        or bind_payee(ticker or "FFR", spr_names, new_payees, ticker=ticker)
                    ),
                    "comment": comment if gap_cat == CAT_TAX else (
                        f"Комиссия к выплате {ticker}".strip() if ticker else "Комиссия к выплате"
                    ),
                    # NDFL/fee crumb stays on invest; flag only the income for bank Перевод.
                }
            )
        if payout_dest and profit > 0:
            # Net cash left this portfolio («Начисляется на другой счёт»).
            # Applies to both stock dividends and bond coupons via --dividend-external.
            payout_label = "Купоны" if cat == CAT_COUPON else "Дивиденды"
            tax_note = (
                f" Удержан налог в размере {gap_amt:.2f} руб."
                if gap_cat == CAT_TAX and gap_amt >= 0.01
                else ""
            )
            rows.append(
                {
                    "date": date,
                    "type": "Перевод",
                    "cat": None,
                    "debit": ACCOUNT,
                    "credit": payout_dest,
                    "amount": profit,
                    "amount_in": profit,
                    "payee": None,
                    "comment": f"{payout_label} на другой счёт.{tax_note}",
                    "external_accrual": True,
                }
            )
        add_group(date, 0, ticker, rows)

    # --- Sells / full bond repayment / default ---
    # Snowball Sell.totalAmount is net cash credited (gross body − commission).
    # Dzen Актив must be gross (price×qty + NKD×qty); commission is a separate Расход.
    # Prefer totalAmount+commission (mirrors Buy: totalAmount−commission).
    sell_keys: set[tuple[str, str, float]] = set()
    sell_lot_pool: dict[tuple[str, str, float, float], list[tuple[float, float]]] = {
        k: list(v) for k, v in (csv_idx.get("sell_lots") or {}).items()
    }
    for t in by_type.get("Sell", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        price = money(t.get("price"))
        qty = money(t.get("quantity"))
        comm = money(t.get("commission"))
        note = note_for(csv_idx, d, ticker, price, qty)
        lot_key = (d, ticker, price, qty)
        pool = sell_lot_pool.get(lot_key)
        csv_lot = pool.pop(0) if pool else None
        if t.get("totalAmount") is not None:
            proceeds = money(money(t.get("totalAmount")) + comm)
        elif csv_lot is not None:
            gross, nkd = csv_lot
            proceeds = money(gross + nkd)
        else:
            proceeds = trade_body(t.get("price"), t.get("quantity"))
        is_repay = (
            (d, ticker, price) in csv_idx["repay_keys"]
            or REDM_RE.search(note or "")
            or is_bond_maturity_sell(ticker, price, comm, asset, d, maturity)
            or (price == 0 and is_bond(ticker, asset))
        )

        excl = lookup_exclude(d, "SELL", ticker, qty, proceeds, price)
        if not excl:
            kind = do_not_load_kind(note)
            if kind:
                excl = (kind, note)

        if price == 0 and is_bond(ticker, asset) and not excl:
            # Sample: defaulted bond → token income «Инвестиции / Погашение» / Дефолт.
            add_group(
                date,
                0,
                ticker,
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_REDEEM,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": 0.01,
                        "amount_in": None,
                        "payee": who_for(ticker),
                        "comment": "Дефолт",
                    }
                ],
            )
            continue

        # Zero-price asset transfers (e.g. SBERP «Перевод в Сбер») must still
        # appear as DO_NOT_LOAD rows; only skip empty non-transfer sells.
        if proceeds <= 0 and not excl:
            continue

        if is_repay and price > 0 and not excl:
            add_group(
                date,
                0,
                ticker,
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_REDEEM,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": proceeds,
                        "amount_in": None,
                        "payee": who_for(ticker),
                        "comment": trade_comment(note, ticker),
                    }
                ],
            )
            if comm > 0:
                sell_keys.add((d, ticker, comm))
                add_group(
                    date,
                    1,
                    ticker,
                    [
                        {
                            "date": date,
                            "type": "Расход",
                            "cat": CAT_FEE,
                            "debit": ACCOUNT,
                            "credit": None,
                            "amount": comm,
                            "amount_in": None,
                            "payee": who_for(ticker),
                            "comment": trade_comment(None, ticker),
                        }
                    ],
                )
            continue

        sell_who = who_for(ticker)
        note_excl = excl[1] if excl else note
        row = {
            "date": date,
            "type": "Доход",
            "cat": CAT_ASSET,
            "debit": None,
            "credit": ACCOUNT,
            "amount": proceeds if proceeds > 0 else 0.0,
            "amount_in": None,
            "payee": sell_who,
            "comment": trade_comment(note_excl, ticker),
        }
        if excl:
            flag_do_not_load(row, excl[0], note_excl)
        rows = [row]
        if comm > 0 and not excl:
            sell_keys.add((d, ticker, comm))
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": comm,
                    "amount_in": None,
                    "payee": sell_who,
                    "comment": trade_comment(None, ticker),
                }
            )
        add_group(date, 0, ticker, rows)

    # --- Commissions ---
    for t in by_type.get("Comission", []):
        ticker = t.get("ticker") or ""
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        amt = money(t.get("totalAmount") or t.get("commission") or abs(float(t.get("profit") or 0)))
        if amt <= 0:
            continue
        if ticker and (d, ticker, amt) in sell_keys:
            continue
        if not ticker and amt == 150:
            payee = bind_payee("FFR", spr_names, new_payees)
            comment = "Комиссия Брокера за ведение Брокерского счета клиента"
        elif ticker:
            payee, comment = who_for(ticker), trade_comment(None, ticker)
        else:
            payee, comment = None, "Комиссия"
        add_group(
            date,
            1,
            ticker,
            [
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": amt,
                    "amount_in": None,
                    "payee": payee,
                    "comment": comment,
                }
            ],
        )

    # --- Cash out ---
    for t in by_type.get("Cash_Out", []):
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        amt = money(t.get("totalAmount") or t.get("quantity"))
        excl = lookup_exclude(d, "CASH_OUT", "RUB", amt, money(t.get("quantity") or 0))
        comment = "Вывод ДС по поручению клиента"
        row = {
            "date": date,
            "type": "Перевод",
            "cat": None,
            "debit": ACCOUNT,
            "credit": EXTERNAL_CASH,
            "amount": amt,
            "amount_in": amt,
            "payee": None,
            "comment": comment,
        }
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 2, "RUB", [row])

    # --- Tax / tax return ---
    # Payee follows --cash-payee (Cifra default FFR); empty for broker accounts
    # that are not Freedom Finance (e.g. Альфа_БС).
    tax_payee = (
        bind_payee(CASH_PAYEE, spr_names, new_payees) if CASH_PAYEE else None
    )
    for t in by_type.get("Tax", []):
        date = parse_api_date(t["date"])
        profit = money(t.get("profit"))
        if profit < 0:
            add_group(
                date,
                3,
                "",
                [
                    {
                        "date": date,
                        "type": "Расход",
                        "cat": CAT_TAX,
                        "debit": ACCOUNT,
                        "credit": None,
                        "amount": abs(profit),
                        "amount_in": None,
                        "payee": tax_payee,
                        "comment": "Налоговое удержание",
                    }
                ],
            )
        elif profit > 0:
            add_group(
                date,
                3,
                "",
                [
                    {
                        "date": date,
                        "type": "Доход",
                        "cat": CAT_TAX,
                        "debit": None,
                        "credit": ACCOUNT,
                        "amount": profit,
                        "amount_in": None,
                        "payee": tax_payee,
                        "comment": "Возврат излишне удержанного НДФЛ за 2025 год"
                        if date.year >= 2025
                        else "Возврат излишне удержанного НДФЛ",
                    }
                ],
            )

    # --- Buys: CSV first, but prefer API totalAmount−commission when matched ---
    # Snowball cash debit is totalAmount (includes NKD / fill adjustments). price×qty
    # alone can drift (e.g. LQDT 1003.30 vs paid 1000.25) and invent a false asset gap.
    api_buy_pool: dict[tuple[str, str, float], list[dict]] = defaultdict(list)
    for t in by_type.get("Buy", []):
        ticker = t.get("ticker") or ""
        d = str(t["date"])[:10]
        api_buy_pool[(d, ticker, money(t.get("quantity")))].append(t)

    def emit_buy(
        date: datetime,
        ticker: str,
        amount: float,
        fee: float,
        qty: float | None = None,
        excl: tuple[str, str] | None = None,
        note: str | None = None,
    ) -> None:
        who = who_for(ticker)
        note_body = excl[1] if excl else note
        row = {
            "date": date,
            "type": "Расход",
            "cat": CAT_ASSET,
            "debit": ACCOUNT,
            "credit": None,
            "amount": amount,
            "amount_in": None,
            "payee": who,
            "comment": trade_comment(note_body, ticker),
        }
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        rows = [row]
        # Balance/asset-transfer buys are not real fills — skip companion fee rows.
        if fee >= 0.01 and not excl:
            rows.append(
                {
                    "date": date,
                    "type": "Расход",
                    "cat": CAT_FEE,
                    "debit": ACCOUNT,
                    "credit": None,
                    "amount": fee,
                    "amount_in": None,
                    "payee": who,
                    "comment": trade_comment(None, ticker),
                }
            )
        add_group(date, 0, ticker, rows)

    # Collect «Выплата в виде акций» buys to book under Начисления, never Buy.
    api_stock_div_buys: list[dict] = []

    for r in csv_idx["by_event"].get("BUY", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        ticker = r.get("Symbol") or ""
        qty = money(r.get("Quantity"))
        fee = money(r.get("FeeTax"))
        amount = trade_body(r.get("Price"), r.get("Quantity"), r.get("NKD") or 0)
        pool = api_buy_pool.get((d, ticker, qty))
        if pool:
            t = pool.pop(0)
            price = money(t.get("price"))
            body = money(t.get("totalAmount") or price * qty)
            if (
                (d, ticker, qty) in stock_div_keys
                or (d, ticker, price) in stock_div_keys
                or (d, ticker, body) in stock_div_keys
                or is_stock_as_dividend_buy(t)
            ):
                api_stock_div_buys.append(t)
                continue
            fee = money(t.get("commission") or fee)
            if t.get("totalAmount") is not None:
                amount = money(money(t.get("totalAmount")) - fee)
        note_r = clean_note(r.get("Note") or "")
        excl = lookup_exclude(d, "BUY", ticker, qty, amount)
        if not excl:
            kind = do_not_load_kind(note_r)
            if kind:
                excl = (kind, note_r)
        emit_buy(date, ticker, amount, fee, qty=qty, excl=excl, note=note_r)

    # API-only buys (after CSV cutoff / no CSV row).
    # Skip STOCK_AS_DIVIDEND free shares — Snowball UI excludes them from Buy.
    for (d, ticker, qty), pool in api_buy_pool.items():
        for t in pool:
            price = money(t.get("price"))
            body = money(t.get("totalAmount") or price * qty)
            if (
                (d, ticker, qty) in stock_div_keys
                or (d, ticker, price) in stock_div_keys
                or (d, ticker, body) in stock_div_keys
                or is_stock_as_dividend_buy(t)
            ):
                api_stock_div_buys.append(t)
                continue
            date = parse_api_date(t["date"])
            fee = money(t.get("commission"))
            if t.get("totalAmount") is not None:
                amount = money(money(t.get("totalAmount")) - fee)
            else:
                amount = trade_body(t.get("price"), t.get("quantity"))
            excl = lookup_exclude(d, "BUY", ticker, qty, amount, body)
            note_api = note_for(csv_idx, d, ticker, price, qty)
            emit_buy(
                date, ticker, amount, fee, qty=qty, excl=excl, note=note_api
            )

    # --- Cash in from CSV ---
    for r in csv_idx["by_event"].get("CASH_IN", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        amt = money(money(r.get("Price")) * money(r.get("Quantity")) or r.get("Quantity"))
        note = clean_note(r.get("Note") or "") or "Пополнение брокерского счета"
        cash_payee = (
            bind_payee(CASH_PAYEE, spr_names, new_payees) if CASH_PAYEE else None
        )
        row = {
            "date": date,
            "type": "Перевод",
            "cat": None,
            "debit": EXTERNAL_CASH,
            "credit": ACCOUNT,
            "amount": amt,
            "amount_in": None,
            "payee": cash_payee,
            "comment": note,
        }
        excl = lookup_exclude(d, "CASH_IN", "RUB", amt, money(r.get("Quantity")))
        if not excl:
            kind = do_not_load_kind(note)
            if kind:
                excl = (kind, note)
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 2, "RUB", [row])

    # --- Cash gain (Snowball UI «Прочий доход»; NOT broker fee) ---
    # Prior mapping to «Инвестиции / Комиссия» inflated fee totals (e.g. +2.32 on
    # Сбер_421C6YE). Keep as uncategorised income so UI fee stays expense-only.
    cash_gain_seen: set[tuple[str, float]] = set()
    for r in csv_idx["by_event"].get("CASH_GAIN", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        amt = money(money(r.get("Price")) * money(r.get("Quantity")) or r.get("Quantity"))
        if amt <= 0:
            continue
        note = clean_note(r.get("Note") or "") or "Прочий доход"
        cash_payee = (
            bind_payee(CASH_PAYEE, spr_names, new_payees) if CASH_PAYEE else None
        )
        cash_gain_seen.add((d, amt))
        row = {
            "date": date,
            "type": "Доход",
            "cat": None,
            "debit": None,
            "credit": ACCOUNT,
            "amount": amt,
            "amount_in": None,
            "payee": cash_payee,
            "comment": note,
        }
        excl = lookup_exclude(d, "CASH_GAIN", "RUB", amt, money(r.get("Quantity")))
        if not excl:
            kind = do_not_load_kind(note)
            if kind:
                excl = (kind, note)
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 1, "", [row])
    for t in by_type.get("Cash_Gain", []):
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        amt = money(t.get("totalAmount") or t.get("quantity") or t.get("profit"))
        if amt <= 0 or (d, amt) in cash_gain_seen:
            continue
        row = {
            "date": date,
            "type": "Доход",
            "cat": None,
            "debit": None,
            "credit": ACCOUNT,
            "amount": amt,
            "amount_in": None,
            "payee": (
                bind_payee(CASH_PAYEE, spr_names, new_payees) if CASH_PAYEE else None
            ),
            "comment": "Прочий доход",
        }
        excl = lookup_exclude(d, "CASH_GAIN", "RUB", amt)
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 1, "", [row])

    # --- Cash expense (transfers / balance adj companions; not broker fee) ---
    cash_exp_seen: set[tuple[str, float]] = set()
    for r in csv_idx["by_event"].get("CASH_EXPENSE", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        amt = money(money(r.get("Price")) * money(r.get("Quantity")) or r.get("Quantity"))
        if amt <= 0:
            continue
        note = clean_note(r.get("Note") or "") or "Прочий расход"
        cash_exp_seen.add((d, amt))
        row = {
            "date": date,
            "type": "Расход",
            "cat": None,
            "debit": ACCOUNT,
            "credit": None,
            "amount": amt,
            "amount_in": None,
            "payee": None,
            "comment": note,
        }
        excl = lookup_exclude(d, "CASH_EXPENSE", "RUB", amt, money(r.get("Quantity")))
        if not excl:
            kind = do_not_load_kind(note)
            if kind:
                excl = (kind, note)
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 1, "", [row])
    for t in by_type.get("Cash_Expense", []):
        date = parse_api_date(t["date"])
        d = date.date().isoformat()
        amt = money(t.get("totalAmount") or t.get("quantity") or abs(float(t.get("profit") or 0)))
        if amt <= 0 or (d, amt) in cash_exp_seen:
            continue
        row = {
            "date": date,
            "type": "Расход",
            "cat": None,
            "debit": ACCOUNT,
            "credit": None,
            "amount": amt,
            "amount_in": None,
            "payee": None,
            "comment": "Прочий расход",
        }
        excl = lookup_exclude(d, "CASH_EXPENSE", "RUB", amt)
        if excl:
            flag_do_not_load(row, excl[0], excl[1])
        add_group(date, 1, "", [row])

    # --- STOCK_AS_DIVIDEND: free shares count in UI «Начисления» ---
    # Not a cash Buy (skipped above); not API Dividend. Book gross valuation
    # (prefer API totalAmount when the twin Buy exists — price×qty can drift).
    stock_div_emitted: set[tuple[str, str, float]] = set()

    def emit_stock_as_dividend(
        date: datetime,
        ticker: str,
        price: float,
        qty: float,
        amt: float,
        note: str = "",
    ) -> None:
        if amt <= 0 or not ticker:
            return
        key = (date.date().isoformat(), ticker, money(qty))
        if key in stock_div_emitted:
            return
        stock_div_emitted.add(key)
        who = who_for(ticker)
        cat = CAT_COUPON if is_bond(ticker, asset) else CAT_DIV
        add_group(
            date,
            0,
            ticker,
            [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": cat,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": who,
                    "comment": note
                    or f"{ticker}. Зачисление цб (STOCK_AS_DIVIDEND) {qty:g} шт. × {price:.2f}",
                }
            ],
        )

    for r in csv_idx["by_event"].get("STOCK_AS_DIVIDEND", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        ticker = r.get("Symbol") or ""
        price = money(r.get("Price"))
        qty = money(r.get("Quantity"))
        amt = money(price * qty) if price and qty else 0.0
        # Prefer API Buy twin totalAmount (UI accrual uses the same valuation).
        for t in by_type.get("Buy", []):
            if (t.get("ticker") or "") != ticker:
                continue
            if str(t.get("date") or "")[:10] != d:
                continue
            if money(t.get("quantity")) != qty and money(t.get("price")) != price:
                continue
            if t.get("totalAmount") is not None:
                amt = money(t.get("totalAmount"))
            break
        emit_stock_as_dividend(
            date,
            ticker,
            price,
            qty,
            amt,
            clean_note(r.get("Note") or ""),
        )

    # API-only «Выплата в виде акций» (no CSV row): still accruals, never Buy.
    for t in api_stock_div_buys:
        if not is_stock_as_dividend_buy(t):
            # Already covered via CSV STOCK_AS_DIVIDEND keys / emit above.
            d = str(t.get("date") or "")[:10]
            ticker = t.get("ticker") or ""
            qty = money(t.get("quantity"))
            if (d, ticker, qty) in stock_div_emitted:
                continue
            # CSV-keyed skip without CSV event row — still need accrual line.
            if not (
                (d, ticker, qty) in stock_div_keys
                or (d, ticker, money(t.get("price"))) in stock_div_keys
                or (d, ticker, money(t.get("totalAmount"))) in stock_div_keys
            ):
                continue
        date = parse_api_date(t["date"])
        ticker = t.get("ticker") or ""
        price = money(t.get("price"))
        qty = money(t.get("quantity"))
        amt = money(t.get("totalAmount") or price * qty)
        emit_stock_as_dividend(date, ticker, price, qty, amt)

    # --- CSV OTHER_INCOME (РЕПО) not already covered by API РЕПО handling ---
    for r in csv_idx["by_event"].get("OTHER_INCOME", []):
        date = parse_csv_date(r["Date"])
        d = date.date().isoformat()
        ticker = r.get("Symbol") or ""
        if (d, ticker) in api_repo_emitted:
            continue
        price = money(r.get("Price"))
        qty = money(r.get("Quantity"))
        amt = money(price * qty) if price and qty else qty
        if amt <= 0:
            continue
        note = clean_note(r.get("Note") or "") or "РЕПО"
        who = who_for(ticker)
        add_group(
            date,
            0,
            ticker,
            [
                {
                    "date": date,
                    "type": "Доход",
                    "cat": CAT_ASSET,
                    "debit": None,
                    "credit": ACCOUNT,
                    "amount": amt,
                    "amount_in": None,
                    "payee": who,
                    "comment": "РЕПО" if "РЕПО" in note.upper() or note == "" else note,
                }
            ],
        )

    groups.sort(key=lambda g: (-g[0].toordinal(), g[1], g[2]))
    rows = [row for g in groups for row in g[3]]
    apply_invest_comment_tags(
        rows, asset=asset, hname=hname, tag_by_payee=tag_by_payee
    )
    return rows, new_payees


def write_workbook(
    template: Path,
    out: Path,
    rows: list[dict],
    new_payees: set[str] | None = None,
) -> None:
    shutil.copy(template, out)
    wb = openpyxl.load_workbook(out)
    ws = wb["Операции"]
    # Col 12 = Snowball «Начисляется на другой счет» (prepare flag for bank Перевод).
    if not ws.cell(1, COL_EXTERNAL_ACCRUAL).value:
        ws.cell(1, COL_EXTERNAL_ACCRUAL, HEADER_EXTERNAL_ACCRUAL)
    for row in ws.iter_rows(
        min_row=2, max_row=max(ws.max_row, 2), max_col=COL_EXTERNAL_ACCRUAL
    ):
        for c in row:
            c.value = None
    date_fmt = r"dd\.mm\.yyyy"
    amt_fmt = "#,##0.00"
    fresh = new_payees or set()
    for i, r in enumerate(rows, start=2):
        ws.cell(i, 1, r["date"]).number_format = date_fmt
        ws.cell(i, 3, r["type"])
        if r.get("cat"):
            ws.cell(i, 4, r["cat"])
        if r.get("debit"):
            ws.cell(i, 5, r["debit"])
        if r.get("credit"):
            ws.cell(i, 6, r["credit"])
        ws.cell(i, 7, r["amount"]).number_format = amt_fmt
        if r.get("amount_in") is not None:
            ws.cell(i, 8, r["amount_in"]).number_format = amt_fmt
        if r.get("payee"):
            cell = ws.cell(i, 9, r["payee"])
            if r["payee"] in fresh:
                cell.fill = YELLOW_FILL
        if r.get("comment"):
            ws.cell(i, 10, r["comment"])
        check = r.get("check")
        if check:
            cell = ws.cell(i, 11, check)
            if str(check).startswith("DO_NOT_LOAD"):
                for col in range(1, COL_EXTERNAL_ACCRUAL + 1):
                    ws.cell(i, col).fill = ORANGE_FILL
                cell.value = check
        if r.get("external_accrual"):
            ws.cell(i, COL_EXTERNAL_ACCRUAL, "Да")
    wb.save(out)
    restore_dropdowns(template, out)


def emit_missing_counterparties(out: Path, new_payees: set[str]) -> Path | None:
    """Print and write sibling list of counterparties not found in Справочники."""
    missing = sorted(new_payees)
    print(f"new_counterparties={len(missing)}")
    for name in missing:
        print(f"  NEW\t{name}")
    path = out.with_name(f"{out.stem}.missing-counterparties.txt")
    if not missing:
        if path.exists():
            path.unlink()
        return None
    path.write_text("\n".join(missing) + "\n", encoding="utf-8")
    print(f"wrote {path}")
    return path


def _parse_dividend_external(values: list[str] | None) -> dict[str, str]:
    """Parse repeated ``TICKER=Account`` specs into a ticker→account map."""
    out: dict[str, str] = {}
    for raw in values or []:
        if "=" not in raw:
            raise SystemExit(
                f"--dividend-external expects TICKER=Account, got {raw!r}"
            )
        ticker, dest = raw.split("=", 1)
        ticker, dest = ticker.strip(), dest.strip()
        if not ticker or not dest:
            raise SystemExit(
                f"--dividend-external expects TICKER=Account, got {raw!r}"
            )
        out[ticker] = dest
    return out


def load_cash_balance(api_cache: Path) -> float | None:
    """Read cashBalance from a GetPortfolioSummary dump in api-cache, if present."""
    for path in sorted(api_cache.glob("*.txt")):
        try:
            data = json.load(open(path, encoding="utf-8"))
        except Exception:
            continue
        if isinstance(data, dict) and "cashBalance" in data:
            return money(data.get("cashBalance"))
    return None


def detect_external_payout_tickers(
    by_type: dict[str, list[dict]],
    cash_balance: float,
) -> set[str]:
    """Infer tickers with Snowball «Начисляется на другой счёт» via cash recon.

    If treating every Dividend as portfolio cash (net ``profit``) overshoots
    ``cashBalance``, find a minimal set of tickers whose profits explain the
    excess (those payouts never stay in the portfolio).
    """
    cash = 0.0
    for t in by_type.get("Cash_In", []):
        cash = money(cash + money(t.get("totalAmount") or t.get("quantity")))
    for t in by_type.get("Cash_Out", []):
        cash = money(cash - money(t.get("totalAmount") or t.get("quantity")))
    for t in by_type.get("Buy", []):
        cash = money(cash - money(t.get("totalAmount")))
    for t in by_type.get("Sell", []):
        cash = money(cash + money(t.get("totalAmount")))

    by_ticker: dict[str, float] = defaultdict(float)
    for t in by_type.get("Dividend", []):
        ticker = t.get("ticker") or ""
        if not ticker:
            continue
        profit = money(t.get("profit"))
        qty = money(t.get("quantity"))
        by_ticker[ticker] = money(by_ticker[ticker] + (profit if profit > 0 else qty))

    all_internal = money(cash + sum(by_ticker.values()))
    excess = money(all_internal - cash_balance)
    if excess < 0.02:
        return set()

    tickers = sorted(by_ticker)
    # Prefer whole-ticker solutions (UI checkbox is per instrument series).
    from itertools import combinations

    for r in range(1, len(tickers) + 1):
        for combo in combinations(tickers, r):
            if abs(money(sum(by_ticker[t] for t in combo)) - excess) < 0.02:
                return set(combo)
    return set()


def run(args: argparse.Namespace) -> int:
    global ACCOUNT, EXTERNAL_CASH, CASH_PAYEE, DIVIDEND_EXTERNAL
    ACCOUNT = args.account
    EXTERNAL_CASH = args.external_cash
    CASH_PAYEE = args.cash_payee
    DIVIDEND_EXTERNAL = _parse_dividend_external(args.dividend_external)

    by_type = load_api_transactions(args.api_cache)
    if args.auto_dividend_external:
        cash_bal = args.snowball_cash
        if cash_bal is None:
            cash_bal = load_cash_balance(args.api_cache)
        if cash_bal is None:
            raise SystemExit(
                "--auto-dividend-external needs --snowball-cash or a "
                "GetPortfolioSummary dump with cashBalance in --api-cache"
            )
        detected = detect_external_payout_tickers(by_type, money(cash_bal))
        for ticker in sorted(detected):
            DIVIDEND_EXTERNAL.setdefault(ticker, args.auto_dividend_external)
        print(
            f"auto_dividend_external dest={args.auto_dividend_external!r} "
            f"detected={sorted(detected) or '[]'}"
        )
    csv_rows = load_csv_rows(args.csv)
    csv_idx = index_csv(csv_rows)
    asset, hname, maturity = load_holdings(args.holdings)
    dzen_payee = load_dzen_payee_hints(args.dzen_backup, ACCOUNT)
    tag_by_payee = load_counterparty_tags(args.tags_map)

    wb_src = openpyxl.load_workbook(args.template)
    ref = wb_src["Справочники"]
    spr_names = [str(ref[f"E{r}"].value) for r in range(2, ref.max_row + 1) if ref[f"E{r}"].value]
    cats = {ref[f"D{r}"].value for r in range(2, ref.max_row + 1)}
    for needed in (CAT_COUPON, CAT_DIV, CAT_REDEEM, CAT_ASSET, CAT_FEE, CAT_TAX):
        if needed not in cats:
            raise SystemExit(f"template missing category {needed!r}")

    rows, new_payees = build_rows(
        by_type=by_type,
        csv_idx=csv_idx,
        asset=asset,
        hname=hname,
        spr_names=spr_names,
        dzen_payee=dzen_payee,
        maturity=maturity,
        tag_by_payee=tag_by_payee,
    )
    # DO_NOT_LOAD rows: keep Snowball instrument/payee text when present for
    # human review, but never treat them as merchants to create (not loaded).
    # Only drop a new payee when it appears on DNL rows and on no loadable row
    # (shared names like UNAC buy+transfer must still block --forbid-new-payees).
    loadable_payees = {
        r.get("payee")
        for r in rows
        if r.get("payee")
        and not str(r.get("check") or "").startswith("DO_NOT_LOAD")
    }
    for r in rows:
        payee = r.get("payee")
        if (
            str(r.get("check") or "").startswith("DO_NOT_LOAD")
            and payee in new_payees
            and payee not in loadable_payees
        ):
            new_payees.discard(payee)

    write_workbook(args.template, args.out, rows, new_payees=new_payees)

    print(f"wrote {args.out} rows={len(rows)} account={ACCOUNT!r}")
    emit_missing_counterparties(args.out, new_payees)
    redeem_n = sum(1 for r in rows if r.get("cat") == CAT_REDEEM)
    skip_n = sum(1 for r in rows if str(r.get("check") or "").startswith("DO_NOT_LOAD"))
    print(f"redeem_rows={redeem_n}")
    print(f"do_not_load_rows={skip_n}")
    loadable_new = {
        r.get("payee")
        for r in rows
        if r.get("payee") in new_payees
        and not str(r.get("check") or "").startswith("DO_NOT_LOAD")
    }
    if args.forbid_new_payees and loadable_new:
        missing = ", ".join(sorted(x for x in loadable_new if x))
        raise SystemExit(
            f"forbid-new-payees: missing Dzen merchants (create in Dzen, then retry): {missing}"
        )

    if args.skip_amort_check:
        return 0

    # Spot-check the ЦИFРА amortisation case (RU000A10C3F4).
    hits = [
        r
        for r in rows
        if r["date"].date().isoformat() == "2026-11-30"
        and abs(r["amount"] - 1354.72) < 0.001
        and r["type"] == "Доход"
    ]
    coupon = [
        r
        for r in rows
        if r["date"].date().isoformat() == "2026-11-30"
        and abs(r["amount"] - 171.84) < 0.001
        and r["type"] == "Доход"
    ]
    print(
        "check 1354.72",
        [(r["cat"], (r.get("comment") or "")[:80]) for r in hits],
    )
    print(
        "check 171.84",
        [(r["cat"], (r.get("comment") or "")[:80]) for r in coupon],
    )
    if not hits or hits[0]["cat"] != CAT_REDEEM:
        raise SystemExit("RU000A10C3F4 1354.72 was not classified as Погашение")
    if not coupon or coupon[0]["cat"] != CAT_COUPON:
        raise SystemExit("RU000A10C3F4 171.84 was not classified as Купоны")
    return 0


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--template",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07.xlsx"),
    )
    p.add_argument(
        "--out",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-import-2026-12-07-cifra.xlsx"),
    )
    p.add_argument(
        "--csv",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Snowball/Snowball_Export_ЦИFРА_23.10.2026.csv"),
    )
    p.add_argument(
        "--api-cache",
        type=Path,
        default=Path(
            "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/agent-tools"
        ),
    )
    p.add_argument(
        "--holdings",
        type=Path,
        default=Path(
            "/Users/martay/.grok/agent-host-daemon/projects/Users-martay-Development-Snowball/"
            "agent-tools/94b26157-40e2-40f5-99ab-a3a39ae2a480.txt"
        ),
    )
    p.add_argument(
        "--dzen-backup",
        type=Path,
        default=Path("/Volumes/nas_amilena2/Активы/Дзен/dzenanalytics-backup-2026-08-21_01-56-01.json"),
    )
    p.add_argument(
        "--account",
        default="И_Цифра",
        help="Dzen account title written into Операции debit/credit",
    )
    p.add_argument(
        "--external-cash",
        default="Tinkoff",
        help="Bank/cash account for Cash_In / Cash_Out transfers",
    )
    p.add_argument(
        "--cash-payee",
        default="FFR",
        help="Ops payee for cash rows (empty string to omit; Cifra uses FFR)",
    )
    p.add_argument(
        "--skip-amort-check",
        action="store_true",
        help="Skip ЦИFРА-only RU000A10C3F4 amortisation spot-check",
    )
    p.add_argument(
        "--forbid-new-payees",
        action="store_true",
        help="Exit non-zero if any Контрагент is missing from Dzen Справочники (never create)",
    )
    p.add_argument(
        "--dividend-external",
        action="append",
        default=[],
        metavar="TICKER=Account",
        help=(
            "Snowball «Начисляется на другой счёт» for a dividend or coupon ticker: "
            "book gross quantity (UI «Всего получено») as Дивиденды/Купоны, keep НДФЛ "
            "from quantity−profit, transfer net profit to Account. Repeatable, e.g. "
            "--dividend-external VTBR=VTB_2987 --dividend-external SU26229RMFS3=VTB_2987"
        ),
    )
    p.add_argument(
        "--auto-dividend-external",
        metavar="Account",
        default=None,
        help=(
            "Infer «на другой счёт» tickers by reconciling API cash vs portfolio "
            "cashBalance (from --snowball-cash or summary dump in --api-cache); "
            "map each detected ticker to this Dzen cash account"
        ),
    )
    p.add_argument(
        "--snowball-cash",
        type=float,
        default=None,
        help="Snowball cashBalance for --auto-dividend-external (optional if summary in cache)",
    )
    p.add_argument(
        "--tags-map",
        type=Path,
        default=Path(__file__).resolve().parents[1]
        / "docs"
        / "snowball-dzen-counterparty-tags.md",
        help="Counterparty→#Assets tags markdown; prefixed on invest op comments",
    )
    return run(p.parse_args(argv))


if __name__ == "__main__":
    raise SystemExit(main())
