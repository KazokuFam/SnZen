import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cifra_to_dzen import (  # noqa: E402
    COUNTERPARTY_MAP,
    bind_payee,
    do_not_load_kind,
    match_directory,
    payee_for,
    resolve_counterparty,
)


def test_map_tickers_and_bond_titles():
    assert COUNTERPARTY_MAP["ALRS"] == "АЛРОСА ALRS"
    assert COUNTERPARTY_MAP["Gazprom GAZP"] == "Газпром GAZP"
    assert COUNTERPARTY_MAP["SBMX ETF MOEX Total Return"] == "SBMX"
    assert COUNTERPARTY_MAP["ЯНДЕКС YDEX"] == "Яндекс YDEX"
    assert COUNTERPARTY_MAP["RU000A109098"].startswith("RU000A109098 Позитив")
    assert COUNTERPARTY_MAP["ОФЗ-ПД 26233 18/07/2035 SU26233RMFS5"].startswith("ОФЗ 26233")
    assert COUNTERPARTY_MAP["SU26229RMFS3"] == "ОФЗ 26229"
    assert COUNTERPARTY_MAP["SU26238RMFS4"].startswith("ОФЗ 26238")
    assert COUNTERPARTY_MAP["RU000A10BK17"].startswith("RU000A10BK17 SIBN")
    assert COUNTERPARTY_MAP["RU000A10E6D0"] == (
        "RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год"
    )
    assert COUNTERPARTY_MAP["ВУШ БО 001P-05 RU000A10E6D0"] == (
        "RU000A10E6D0 WUSH купон 18,08 до 19.01.2028 12 в год"
    )
    assert COUNTERPARTY_MAP["RU000A106AT1"] == (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    )
    assert COUNTERPARTY_MAP["Газпром капитал БО-001Р-06 RU000A106AT1"] == (
        "RU000A106AT1 ГазпромКапитал купон 24,93 до 23.05.2028 4 в год"
    )
    assert "GMKN" not in COUNTERPARTY_MAP
    assert COUNTERPARTY_MAP["GLRX"] == "GLRX Глоракс"
    assert COUNTERPARTY_MAP["SBRB"] == "SBRB"
    assert COUNTERPARTY_MAP["SBLB"] == "SBLB"
    assert COUNTERPARTY_MAP["RU000A10ATR2"].startswith("RU000A10ATR2 GLRX купон")
    assert COUNTERPARTY_MAP["SAFE"] == "SAFE Фонд Консервативный смарт"
    assert COUNTERPARTY_MAP["БПИФ Первая Консерватив SAFE"] == (
        "SAFE Фонд Консервативный смарт"
    )
    assert COUNTERPARTY_MAP["TRUR"] == "TRUR Вечный портфель"
    assert COUNTERPARTY_MAP["TRUR ETF ALL-WEATHER RUB"] == "TRUR Вечный портфель"
    assert COUNTERPARTY_MAP["MSNG"] == "MSNG Мосэнерго"
    assert COUNTERPARTY_MAP["RU000A10CZB9"] == (
        "RU000A10CZB9 EUTR купон 17,26 до 07.09.2030 12 в год"
    )
    assert COUNTERPARTY_MAP["RU000A10EA08"] == (
        "RU000A10EA08 SOFL купон 16,03 до 20.12.2028 12 в год"
    )
    assert COUNTERPARTY_MAP["RU000A10C6W2"] == "RU000A10C6W2 Абрау"
    assert COUNTERPARTY_MAP["RU000A10CCG7"] == "RU000A10CCG7 Каршеринг Руссия"
    assert COUNTERPARTY_MAP["RU000A10CJ92"] == (
        "RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год"
    )
    assert COUNTERPARTY_MAP["RU000A10DZK8"] == (
        "RU000A10DZK8 Полипласт купон 15,99 до 16.12.2027 12 в год"
    )
    assert COUNTERPARTY_MAP["RU000A10FWA1"] == (
        "RU000A10FWA1 Брусника купон 17,88 до 03.08.2029 12 в год"
    )
    assert COUNTERPARTY_MAP["ПР-Лизинг ООО БО 002Р-03"] == (
        "RU000A10CJ92 ПР-Лизинг купон 16,44 до 05.07.2035 12 в год"
    )


def test_glrx_stock_not_coupon_merchant():
    """Stocks → GLRX Глоракс; bond ISIN → coupon merchant (Margo)."""
    spr = [
        "GLRX Глоракс",
        "GLRX БО-01",
        "RU000A10ATR2 GLRX купон 23,01 до 27.01.2027 12 в год",
        "SBRB",
        "SBLB",
    ]
    name, is_new = resolve_counterparty("ГЛОРАКС GLRX", spr, ticker="GLRX")
    assert name == "GLRX Глоракс"
    assert is_new is False

    name, is_new = resolve_counterparty("RU000A10ATR2", spr, ticker="RU000A10ATR2")
    assert name.startswith("RU000A10ATR2 GLRX купон")
    assert is_new is False

    name, is_new = resolve_counterparty(
        "SBRB ETF RUB Corporate Bond", spr, ticker="SBRB"
    )
    assert name == "SBRB"
    assert is_new is False

    name, is_new = resolve_counterparty(
        "БПИФ Первая Долгосроч. гособлиг.", spr, ticker="SBLB"
    )
    assert name == "SBLB"
    assert is_new is False


def test_resolve_uses_directory_when_present():
    spr = ["АЛРОСА ALRS", "МТС MTSS", "ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год"]
    name, is_new = resolve_counterparty("ALRS", spr, ticker="ALRS")
    assert name == "АЛРОСА ALRS"
    assert is_new is False

    name, is_new = resolve_counterparty(
        "ОФЗ-ПД 26233 18/07/2035 SU26233RMFS5",
        spr,
        ticker="SU26233RMFS5",
    )
    assert name == "ОФЗ 26233 купон 30,42 до 18.07.2035 2 в год"
    assert is_new is False


def test_resolve_marks_missing_mapped_name_as_new():
    spr = ["АЛРОСА ALRS"]
    name, is_new = resolve_counterparty("ETLN", spr, ticker="ETLN")
    assert name == "ETLN Эталон"
    assert is_new is True

    name, is_new = resolve_counterparty("FFR", spr)
    assert name == "Freedom Finance Cifra"
    assert is_new is True


def test_bare_isin_maps_like_long_bond_name():
    spr: list[str] = []
    long_name, long_new = resolve_counterparty(
        "Группа Позитив 001Р-01 RU000A109098",
        spr,
        ticker="RU000A109098",
    )
    bare_name, bare_new = resolve_counterparty("RU000A109098", spr, ticker="RU000A109098")
    assert long_name == bare_name
    assert long_new and bare_new
    assert "Позитив" in long_name


def test_match_directory_prefers_strong_token_not_yandex_go():
    spr = ["Яндекс Go", "Яндекс Лавка", "Яндекс YDEX"]
    assert match_directory("Яндекс YDEX", spr) == "Яндекс YDEX"
    # No YDEX entry → do not steal «Яндекс Go» via weak «Яндекс» token.
    assert match_directory("Яндекс YDEX", ["Яндекс Go", "Яндекс Лавка"]) is None


def test_payee_for_holdings_english_then_map():
    spr: list[str] = []
    new: set[str] = set()
    hname = {"GAZP": "Gazprom", "SGZH": "Segezha Group", "SBMX": "SBMX ETF MOEX Total Return"}
    assert payee_for("GAZP", spr, {}, hname, new) == "Газпром GAZP"
    assert payee_for("SGZH", spr, {}, hname, new) == "Сегежа SGZH"
    assert payee_for("SBMX", spr, {}, hname, new) == "SBMX"
    assert new == {"Газпром GAZP", "Сегежа SGZH", "SBMX"}


def test_bind_payee_ffr_and_gmkn_unchanged():
    spr = ["Норильский никель GMKN"]
    new: set[str] = set()
    assert bind_payee("FFR", spr, new) == "Freedom Finance Cifra"
    assert "Freedom Finance Cifra" in new

    # GMKN: no map entry; prefer existing directory hit.
    name, is_new = resolve_counterparty(
        "Mining and Metallurgical Company Norilsk Nickel GMKN",
        spr,
        ticker="GMKN",
    )
    assert name == "Норильский никель GMKN"
    assert is_new is False


def test_mrkp_long_english_name():
    ops = "Interregional Distribution Grid Company of Center and Volga Region, MRKP"
    name, is_new = resolve_counterparty(ops, [], ticker="MRKP")
    assert name == "Россети Центр и Приволжье MRKP"
    assert is_new is True


def test_map_not_undone_by_short_directory_label():
    """«должна быть как» / map must win over short Справочники names."""
    spr = ["Мясничий", "РЕСО-Лизинг", "ИНАРКТИКА AQUA", "МВ ФИНАНС", "RU000A1006B5"]
    name, is_new = resolve_counterparty("Мясничий", spr, ticker="RU000A1006B5")
    assert name == "RU000A1006B5"
    assert is_new is False

    name, is_new = resolve_counterparty("РЕСО-Лизинг", spr, ticker="RU000A103F68")
    assert name == "RU000A103F68"
    assert is_new is True  # bare ISIN not in this spr fixture

    name, is_new = resolve_counterparty("ИНАРКТИКА AQUA", spr, ticker="RU000A107W48")
    assert name.startswith("RU000A107W48")
    assert "AQUA" in name

    name, is_new = resolve_counterparty(
        "Мясничий БО-П03 RU000A1006B5",
        ["Мясничий"],
        ticker="RU000A1006B5",
    )
    assert name == "RU000A1006B5"

    name, is_new = resolve_counterparty(
        "ГруппаЧеркизово БО-001Р-07 RU000A1094F2",
        ["Черкизово"],
        ticker="RU000A1094F2",
    )
    assert name == "RU000A1094F2"

    # «SBMX ETF MOEX Total Return» must not become Московская биржа MOEX.
    name, is_new = resolve_counterparty(
        "SBMX ETF MOEX Total Return",
        ["Московская биржа MOEX", "SBMX"],
        ticker="SBMX",
    )
    assert name == "SBMX"
    assert is_new is False

    name, is_new = resolve_counterparty(
        "SBMX ETF MOEX Total Return",
        ["Московская биржа MOEX"],
        ticker="SBMX",
    )
    assert name == "SBMX"
    assert is_new is True


if __name__ == "__main__":
    test_map_tickers_and_bond_titles()
    test_resolve_uses_directory_when_present()
    test_resolve_marks_missing_mapped_name_as_new()
    test_bare_isin_maps_like_long_bond_name()
    test_match_directory_prefers_strong_token_not_yandex_go()
    test_payee_for_holdings_english_then_map()
    test_bind_payee_ffr_and_gmkn_unchanged()
    test_mrkp_long_english_name()
    test_map_not_undone_by_short_directory_label()
    print("ok")



def test_do_not_load_note_kinds():
    assert do_not_load_kind("Перевод активов") == "ASSET_XFER"
    assert do_not_load_kind("Перевод в Сбер") == "ASSET_XFER"
    assert do_not_load_kind("Перевод в Альфа") == "ASSET_XFER"
    assert do_not_load_kind("Перевод денег между счетами") == "CASH_XFER"
    assert do_not_load_kind("корректировки баланса по этому активу") == "BALANCE_ADJ"
    assert do_not_load_kind("Пополнение счета") is None


def test_ticker_required_in_stock_merchant():
    spr = ["Татнефть", "MAGNIT GM PENZA 1", "Интер РАО IRAO"]
    name, is_new = resolve_counterparty("Татнефть ап 3 вып. TATNP", spr, ticker="TATNP")
    assert is_new
    assert "TATNP" in name
    name2, is_new2 = resolve_counterparty("Интер РАО", spr, ticker="IRAO")
    assert not is_new2
    assert name2 == "Интер РАО IRAO"


def test_t_bonds_merchants_and_force_bond():
    from cifra_to_dzen import COUNTERPARTY_MAP, is_bond, FORCE_BOND_TICKERS

    assert COUNTERPARTY_MAP["RU000A10BVW6"] == "RU000A10BVW6"
    assert COUNTERPARTY_MAP["SIBN6P2"] == (
        "SIBN6P2 Газпром Нефть купон 6,16¥ до 16.01.2027"
    )
    assert COUNTERPARTY_MAP["UNAC"] == (
        "UNAC Объединенная авиастроительная корпорация"
    )
    assert "SIBN6P2" in FORCE_BOND_TICKERS
    # Holdings may label SIBN6P2 as Custom — still a bond (coupons).
    assert is_bond("SIBN6P2", {"SIBN6P2": "Custom"}) is True
    assert is_bond("UNAC", {"UNAC": "Stock"}) is False
