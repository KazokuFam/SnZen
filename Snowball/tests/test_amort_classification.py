import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from cifra_to_dzen import (  # noqa: E402
    CAT_COUPON,
    CAT_FEE,
    CAT_REDEEM,
    CAT_TAX,
    classify_bond_income,
    classify_payout_gap,
    detect_external_payout_tickers,
    dividend_income_amount,
    index_csv,
    is_bond_maturity_sell,
    is_face_maturity,
    is_repo_other_accrual,
    is_stock_as_dividend_buy,
    trade_body,
)


def test_draw_note_wins():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    cat = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=84.67,
        qty=1354.72,
        note='ООО "СФО Сплит Финанс", Тип КД: DRAW Частичное досрочное погашение основного долга',
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert cat == CAT_REDEEM


def test_intr_note_is_coupon():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    cat = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=10.74,
        qty=171.84,
        note="Тип КД: INTR Выплата купонного дохода",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert cat == CAT_COUPON


def test_same_day_dual_without_notes():
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    amort = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=84.67,
        qty=1354.72,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    coupon = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=10.74,
        qty=171.84,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[10.74, 84.67],
    )
    assert amort == CAT_REDEEM
    assert coupon == CAT_COUPON


def test_csv_amort_key():
    csv_idx = {
        "amort_keys": {("2023-02-22", "RU000A1006B5", 28.5)},
        "repay_keys": set(),
        "notes": {},
    }
    cat = classify_bond_income(
        date="2023-02-22",
        ticker="RU000A1006B5",
        price=28.5,
        qty=142.5,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[4.14, 28.5],
    )
    assert cat == CAT_REDEEM


def test_payout_gap_whole_ruble_is_ndfl():
    cat, amt = classify_payout_gap(qty=920.0, profit=800.0, commission=0.0)
    assert cat == CAT_TAX
    assert amt == 120.0


def test_dividend_income_default_is_gross_quantity():
    """Snowball UI Начисления = gross quantity; NDFL is a separate expense."""
    amt, dest = dividend_income_amount(
        ticker="VTBR", qty=485.5, profit=423.5, external={}
    )
    assert amt == 485.5
    assert dest is None


def test_dividend_income_external_uses_gross_quantity():
    amt, dest = dividend_income_amount(
        ticker="VTBR",
        qty=485.5,
        profit=423.5,
        external={"VTBR": "VTB_2987"},
    )
    assert amt == 485.5
    assert dest == "VTB_2987"


def test_coupon_income_external_uses_gross_quantity():
    amt, dest = dividend_income_amount(
        ticker="SU26229RMFS3",
        qty=71.3,
        profit=62.3,
        external={"SU26229RMFS3": "VTB_2987"},
    )
    assert amt == 71.3
    assert dest == "VTB_2987"


def test_detect_external_none_when_cash_matches():
    by_type = {
        "Cash_In": [{"totalAmount": 1000, "quantity": 1000}],
        "Buy": [{"totalAmount": 500}],
        "Sell": [],
        "Dividend": [
            {"ticker": "AAA", "profit": 40, "quantity": 40},
            {"ticker": "BBB", "profit": 10, "quantity": 10},
        ],
    }
    # 1000 - 500 + 50 = 550
    assert detect_external_payout_tickers(by_type, 550.0) == set()


def test_detect_external_ticker_when_cash_excludes_profit():
    by_type = {
        "Cash_In": [{"totalAmount": 1000, "quantity": 1000}],
        "Buy": [{"totalAmount": 500}],
        "Sell": [],
        "Dividend": [
            {"ticker": "AAA", "profit": 40, "quantity": 46},
            {"ticker": "BBB", "profit": 10, "quantity": 10},
        ],
    }
    # UI cash 510 = 1000-500+10 → AAA external (40)
    assert detect_external_payout_tickers(by_type, 510.0) == {"AAA"}


def test_payout_gap_kopeck_is_commission():
    cat, amt = classify_payout_gap(qty=0.06, profit=0.05, commission=0.01)
    assert cat == CAT_FEE
    assert amt == 0.01


def test_payout_gap_kopeck_without_commission_field():
    cat, amt = classify_payout_gap(qty=0.30, profit=0.29, commission=0.0)
    assert cat == CAT_FEE
    assert amt == 0.01


def test_repo_keys_from_other_income_note():
    idx = index_csv(
        [
            {
                "Event": "OTHER_INCOME",
                "Date": "2025-09-26",
                "Symbol": "SU26244RMFS8",
                "Price": "0",
                "Quantity": "0.29",
                "Note": "РЕПО",
                "NKD": "",
            }
        ]
    )
    assert ("2025-09-26", "SU26244RMFS8") in idx["repo_keys"]


def test_repo_other_accrual_via_csv_key():
    assert is_repo_other_accrual(
        date="2025-09-26",
        ticker="SU26244RMFS8",
        price=0.0,
        qty=0.30,
        total=0.06,
        profit=0.29,
        commission=0.01,
        note="",
        repo_keys={("2025-09-26", "SU26244RMFS8")},
    )


def test_repo_other_accrual_via_commission_crumb():
    assert is_repo_other_accrual(
        date="2025-09-26",
        ticker="SBERP",
        price=0.01,
        qty=2.67,
        total=0.03,
        profit=2.66,
        commission=0.01,
        note="",
        repo_keys=set(),
    )


def test_normal_dividend_not_repo():
    assert not is_repo_other_accrual(
        date="2025-07-01",
        ticker="SBER",
        price=18.7,
        qty=1870.0,
        total=1626.9,
        profit=1626.9,
        commission=0.0,
        note="Дивиденды",
        repo_keys=set(),
    )


def test_bond_coupon_blank_price_total_not_repo():
    """Alfa CZB9 coupons: qty==profit with blank price/total — still coupons."""
    assert not is_repo_other_accrual(
        date="2025-12-02",
        ticker="RU000A10CZB9",
        price=0.0,
        qty=17.26,
        total=0.0,
        profit=17.26,
        commission=0.0,
        note="",
        repo_keys=set(),
    )


def test_taxed_stock_dividend_blank_price_not_repo():
    """Т_Акции stock dividends: price=total=0, qty>profit (NDFL) — not РЕПО."""
    assert not is_repo_other_accrual(
        date="2025-07-22",
        ticker="MTSS",
        price=0.0,
        qty=700.0,
        total=0.0,
        profit=616.0,
        commission=0.0,
        note="",
        repo_keys=set(),
    )
    cat, amt = classify_payout_gap(700.0, 616.0, 0.0)
    assert cat == "Госуслуги  / НДФЛ"
    assert amt == 84.0


def test_stock_as_dividend_buy_c6ye_signature():
    """API Buy with profit==totalAmount is UI «Выплата в виде акций»."""
    assert is_stock_as_dividend_buy(
        {"commission": 0, "totalAmount": 49.28, "profit": 49.28, "price": 6.16, "quantity": 8}
    )
    assert not is_stock_as_dividend_buy(
        {"commission": 0.77, "totalAmount": 256.77, "profit": -23.62}
    )
    # Alfa gift buys lack profit==total; classified via CSV STOCK_AS_DIVIDEND.
    assert not is_stock_as_dividend_buy(
        {"commission": 0, "totalAmount": 22.83, "price": 1.52, "quantity": 15}
    )


def test_trade_body_keeps_price_precision():
    # SGZH 28.12.2024: 1.236 × 900 = 1112.40 (not money(1.236)×900 = 1116)
    assert trade_body("1,236", 900) == 1112.40
    # MRKP 05.07.2024: 0.2852 × 10000 = 2852 (not 2900)
    assert trade_body("0,2852", 10000) == 2852.0


def test_api_buy_prefers_total_amount_not_price_qty():
    """LQDT-style fill: price×qty=1003.30 but cash debit totalAmount=1000.25."""
    from cifra_to_dzen import money

    total, fee = 1000.25, 0.0
    assert money(money(total) - fee) == 1000.25
    assert money(1.58 * 635) == 1003.3
    gold_total, gold_fee = 106.43, 0.0
    assert money(money(gold_total) - gold_fee) == 106.43
    assert money(2.13 * 50) == 106.5
    assert money(1003.3 - 1000.25 + 106.5 - 106.43) == 3.12


def test_sell_lots_store_precise_gross():
    idx = index_csv(
        [
            {
                "Event": "SELL",
                "Date": "2024-12-28",
                "Symbol": "SGZH",
                "Price": "1,236",
                "Quantity": "900",
                "Note": "",
                "NKD": "0",
            }
        ]
    )
    lots = idx["sell_lots"][("2024-12-28", "SGZH", 1.24, 900.0)]
    assert lots == [(1112.40, 0.0)]


def test_api_sell_body_is_total_amount_plus_commission():
    """Sell.totalAmount is net cash; Актив must be gross (= price×qty+NKD), fee separate.

    IIS RU000A10BK17 2025-09-04: 602×3 + 0.05×3 = 1806.15; totalAmount 1805.10; fee 1.05.
    """
    from cifra_to_dzen import money

    total, fee = 1805.10, 1.05
    assert money(money(total) + fee) == 1806.15
    assert money(602 * 3 + 0.05 * 3) == 1806.15
    # Wrong path: using net total (or CSV NKD reverse-fit to net) understates body by fee.
    assert money(total) == 1805.10
    assert money(602 * 3 + (-0.3) * 3) == 1805.10


def test_stock_as_dividend_keys_indexed():
    idx = index_csv(
        [
            {
                "Event": "STOCK_AS_DIVIDEND",
                "Date": "2026-02-08 00:00:00",
                "Symbol": "RU000A1099U0",
                "Price": "6,16",
                "Quantity": "8",
                "Note": "",
                "NKD": "0",
            }
        ]
    )
    assert ("2026-02-08", "RU000A1099U0", 8.0) in idx["stock_div_keys"]
    assert ("2026-02-08", "RU000A1099U0", 49.28) in idx["stock_div_keys"]


def test_repayment_keys_include_non_par_price():
    idx = index_csv(
        [
            {
                "Event": "REPAYMENT",
                "Date": "2026-04-27 00:00:00",
                "Symbol": "RU000A10BJ02",
                "Price": "7499,95",
                "Quantity": "3",
                "Note": "",
                "NKD": "",
            }
        ]
    )
    assert ("2026-04-27", "RU000A10BJ02", 7499.95) in idx["repay_keys"]
    assert ("2026-04-27", "RU000A10BJ02", 22499.85) in idx["repay_keys"]


def test_bond_maturity_sell_via_holdings_date():
    asset = {"RU000A10BJ02": "Bond"}
    assert is_face_maturity("RU000A10BJ02", 7499.95, 0.0, asset) is False
    assert is_bond_maturity_sell(
        "RU000A10BJ02",
        7499.95,
        0.0,
        asset,
        "2026-04-27",
        {"RU000A10BJ02": "2026-04-24"},
    )
    # Ordinary bond sell with commission stays a sell.
    assert not is_bond_maturity_sell(
        "RU000A10AHU1",
        1020.0,
        10.71,
        {"RU000A10AHU1": "Bond"},
        "2026-06-04",
        {"RU000A10AHU1": "2029-12-02"},
    )


def test_etf_isin_not_treated_as_bond():
    from cifra_to_dzen import is_bond

    assert is_bond("RU000A1099U0", {"RU000A1099U0": "ETF"}) is False
    assert is_bond("RU000A10BJ02", {"RU000A10BJ02": "Bond"}) is True


def test_load_api_transactions_splits_mixed_pages(tmp_path):
    from cifra_to_dzen import load_api_transactions

    page = {
        "page": 8,
        "transactions": [
            {
                "type": "Dividend",
                "date": "2026-01-01T00:00:00+03:00",
                "ticker": "SBER",
                "price": 1,
                "quantity": 10,
                "profit": 10,
            },
            {
                "type": "Buy",
                "date": "2026-02-08T00:00:00+03:00",
                "ticker": "RU000A1099U0",
                "price": 6.16,
                "quantity": 8,
                "totalAmount": 49.28,
                "profit": 49.28,
                "commission": 0,
            },
        ],
    }
    (tmp_path / "Dividend-p8.txt").write_text(
        __import__("json").dumps(page), encoding="utf-8"
    )
    by_type = load_api_transactions(tmp_path)
    assert len(by_type["Dividend"]) == 1
    assert len(by_type["Buy"]) == 1
    assert by_type["Buy"][0]["ticker"] == "RU000A1099U0"



def test_apply_invest_comment_tags_fee_and_redeem():
    from cifra_to_dzen import (
        CAT_FEE,
        CAT_REDEEM,
        apply_invest_comment_tags,
        load_counterparty_tags,
    )
    from pathlib import Path

    tags = {
        "RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026": "#Assets #Bonds #ALRS #RU000A10BJ02",
    }
    rows = [
        {"cat": CAT_FEE, "payee": "RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026", "comment": None},
        {
            "cat": CAT_REDEEM,
            "payee": "RU000A10BJ02 ALRS купон 0,55$ до 24.04.2026",
            "comment": "Погашение 3 шт. × 7499.95",
        },
    ]
    apply_invest_comment_tags(rows, asset={"RU000A10BJ02": "Bond"}, hname={}, tag_by_payee=tags)
    assert rows[0]["comment"] == "#Assets #Bonds #ALRS #RU000A10BJ02"
    assert rows[1]["comment"] == "#Assets #Bonds #ALRS #RU000A10BJ02 Погашение 3 шт. × 7499.95"


def test_trade_comment_prefers_snowball_note():
    from cifra_to_dzen import (
        CAT_ASSET,
        apply_invest_comment_tags,
        prefix_comment_tags,
        trade_comment,
    )

    assert trade_comment("Перевод в Сбер", "SBERP") == "Перевод в Сбер"
    assert trade_comment("", "SBERP") is None
    assert trade_comment(None, "IRAO") is None
    # Tags first; Snowball note stays after tags (not replaced by ticker).
    body = trade_comment("Перевод активов", "IRAO")
    tagged = prefix_comment_tags("#Assets #Stocks #IRAO", body)
    assert tagged == "#Assets #Stocks #IRAO Перевод активов"
    rows = [
        {
            "cat": CAT_ASSET,
            "payee": "Интер РАО IRAO",
            "comment": trade_comment("Перевод активов", "IRAO"),
        }
    ]
    apply_invest_comment_tags(
        rows,
        asset={"IRAO": "Stock"},
        hname={},
        tag_by_payee={"Интер РАО IRAO": "#Assets #Stocks #IRAO"},
    )
    assert rows[0]["comment"] == "#Assets #Stocks #IRAO Перевод активов"


def test_dividend_comment_note_only_no_invented_payout():
    from cifra_to_dzen import (
        CAT_COUPON,
        CAT_REDEEM,
        apply_invest_comment_tags,
        dividend_comment,
        index_csv,
        note_for,
        prefix_comment_tags,
    )

    # No Snowball Note → no invented «Выплата на 1 цб…».
    assert (
        dividend_comment(
            "RU000A10CR50", 0.0, 202.5, 176.5, "", CAT_COUPON, "RU000A10CR50 ГТЛК купон"
        )
        is None
    )
    tagged = prefix_comment_tags("#Assets #Bonds #ГТЛК #RU000A10CR50", None)
    assert tagged == "#Assets #Bonds #ГТЛК #RU000A10CR50"

    # Real Snowball Note kept as-is — even when it itself mentions «на 1 цб».
    note = (
        "09.12.26 выплачены купоны по облигациям ГТЛК 2P-10 "
        "(ISIN RU000A10CR50) 176,50р (13,5р на 1 цб) на банковский счёт"
    )
    body = dividend_comment(
        "RU000A10CR50", 0.0, 202.5, 176.5, note, CAT_COUPON, "payee"
    )
    assert body == note
    assert "К зачислению" not in body  # our synthetic marker, not Snowball
    tagged = prefix_comment_tags("#Assets #Bonds #ГТЛК #RU000A10CR50", body)
    assert tagged == f"#Assets #Bonds #ГТЛК #RU000A10CR50 {note}"

    rows = [
        {
            "cat": CAT_COUPON,
            "payee": "RU000A10CR50 ГТЛК купон",
            "comment": body,
        }
    ]
    apply_invest_comment_tags(
        rows,
        asset={"RU000A10CR50": "Bond"},
        hname={},
        tag_by_payee={"RU000A10CR50 ГТЛК купон": "#Assets #Bonds #ГТЛК #RU000A10CR50"},
    )
    assert rows[0]["comment"] == f"#Assets #Bonds #ГТЛК #RU000A10CR50 {note}"

    # note_for: CSV Note survives API price=0 vs CSV per-share mismatch via dt fallback.
    csv_idx = index_csv(
        [
            {
                "Event": "DIVIDEND",
                "Date": "2026-12-09",
                "Symbol": "RU000A10CR50",
                "Price": "13.5",
                "Quantity": "202.5",
                "Note": note,
            }
        ]
    )
    assert note_for(csv_idx, "2026-12-09", "RU000A10CR50", 0.0, 202.5) == note
    assert note_for(csv_idx, "2026-12-09", "RU000A10CR50", 99.0, 1.0) == note

    # Amort without Note: still no invented DRAW / per-share text.
    assert (
        dividend_comment(
            "RU000A10C3F4",
            0.0,
            508.02,
            508.02,
            "",
            CAT_REDEEM,
            "RU000A10C3F4 СплитФинанс купон",
        )
        is None
    )


def test_normalize_tag_prefix_strips_duplicate_assets():
    from cifra_to_dzen import normalize_tag_prefix

    assert (
        normalize_tag_prefix(
            "#Assets #Bonds #AQUA #RU000A107W48 #Assets #Stocks #AQUA"
        )
        == "#Assets #Bonds #AQUA #RU000A107W48"
    )


def test_same_day_dual_cash_qty_without_prices():
    """API cash-denominated duals (price=0): larger qty = Амортизация → Погашение."""
    csv_idx = {"amort_keys": set(), "repay_keys": set(), "notes": {}}
    amort = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=0.0,
        qty=508.02,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[0.0, 0.0],
        sibling_qtys=[508.02, 64.44],
    )
    coupon = classify_bond_income(
        date="2026-11-30",
        ticker="RU000A10C3F4",
        price=0.0,
        qty=64.44,
        note="",
        csv_idx=csv_idx,
        sibling_prices=[0.0, 0.0],
        sibling_qtys=[508.02, 64.44],
    )
    assert amort == CAT_REDEEM
    assert coupon == CAT_COUPON


if __name__ == "__main__":
    test_draw_note_wins()
    test_intr_note_is_coupon()
    test_same_day_dual_without_notes()
    test_csv_amort_key()
    test_payout_gap_whole_ruble_is_ndfl()
    test_dividend_income_default_is_gross_quantity()
    test_dividend_income_external_uses_gross_quantity()
    test_coupon_income_external_uses_gross_quantity()
    test_detect_external_none_when_cash_matches()
    test_detect_external_ticker_when_cash_excludes_profit()
    test_payout_gap_kopeck_is_commission()
    test_payout_gap_kopeck_without_commission_field()
    test_repo_keys_from_other_income_note()
    test_repo_other_accrual_via_csv_key()
    test_repo_other_accrual_via_commission_crumb()
    test_normal_dividend_not_repo()
    test_bond_coupon_blank_price_total_not_repo()
    test_taxed_stock_dividend_blank_price_not_repo()
    test_stock_as_dividend_buy_c6ye_signature()
    test_trade_body_keeps_price_precision()
    test_api_buy_prefers_total_amount_not_price_qty()
    test_sell_lots_store_precise_gross()
    test_api_sell_body_is_total_amount_plus_commission()
    test_stock_as_dividend_keys_indexed()
    test_repayment_keys_include_non_par_price()
    test_bond_maturity_sell_via_holdings_date()
    test_etf_isin_not_treated_as_bond()
    test_apply_invest_comment_tags_fee_and_redeem()
    test_trade_comment_prefers_snowball_note()
    test_dividend_comment_note_only_no_invented_payout()
    test_normalize_tag_prefix_strips_duplicate_assets()
    test_same_day_dual_cash_qty_without_prices()
    _p = __import__("pathlib").Path("/tmp/test-cifra-mixed-api-page")
    _p.mkdir(parents=True, exist_ok=True)
    test_load_api_transactions_splits_mixed_pages(_p)
    print("ok")
